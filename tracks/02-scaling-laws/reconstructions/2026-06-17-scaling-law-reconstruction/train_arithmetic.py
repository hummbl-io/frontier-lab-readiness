"""
JAX/Flax Transformer for Arithmetic — Scaling Law Reconstruction

Trains a small transformer on up-to-3-digit addition, then derives
Chinchilla-style scaling laws by sweeping model size and training tokens.

Usage:
    python train_arithmetic.py --model-size 10M --train-tokens 1M --output-dir run_10M

Environment: JAX 0.4.21 (CPU), Flax 0.8.4, Optax 0.2.2
"""

import argparse
import json
import os
import random
import time
from pathlib import Path

import jax
import jax.numpy as jnp
import numpy as np
from flax import linen as nn
from flax.training import train_state
import optax

# Vocabulary: digits 0-9, +, =, space, padding
VOCAB = list("0123456789+= ")
PAD_TOKEN = " "
VOCAB_SIZE = len(VOCAB)
TOKEN_TO_ID = {c: i for i, c in enumerate(VOCAB)}
ID_TO_TOKEN = {i: c for i, c in enumerate(VOCAB)}
MAX_SEQ_LEN = 16  # e.g., "123+456=579\0" padded


# --- Dataset ---

def generate_addition_example():
    """Generate a single addition example like '12+34=46'."""
    a = random.randint(0, 999)
    b = random.randint(0, 999)
    c = a + b
    text = f"{a}+{b}={c}"
    return text


def tokenize(text):
    """Convert text to integer token IDs, pad to MAX_SEQ_LEN."""
    ids = [TOKEN_TO_ID.get(c, TOKEN_TO_ID[PAD_TOKEN]) for c in text[:MAX_SEQ_LEN]]
    ids += [TOKEN_TO_ID[PAD_TOKEN]] * (MAX_SEQ_LEN - len(ids))
    return np.array(ids, dtype=np.int32)


def detokenize(ids):
    """Convert token IDs back to text."""
    return "".join(ID_TO_TOKEN.get(int(i), PAD_TOKEN) for i in ids)


def generate_dataset(n_examples):
    """Generate n training examples."""
    texts = [generate_addition_example() for _ in range(n_examples)]
    tokens = np.stack([tokenize(t) for t in texts])
    return tokens


# --- Model ---

class TransformerBlock(nn.Module):
    embed_dim: int
    num_heads: int
    mlp_dim: int
    dropout_rate: float = 0.0

    @nn.compact
    def __call__(self, x, train=True):
        # Self-attention
        attn = nn.MultiHeadDotProductAttention(
            num_heads=self.num_heads,
            qkv_features=self.embed_dim,
            out_features=self.embed_dim,
            dropout_rate=self.dropout_rate,
        )(x, deterministic=not train)
        x = nn.LayerNorm()(x + attn)

        # MLP
        mlp = nn.Dense(self.mlp_dim)(x)
        mlp = nn.gelu(mlp)
        mlp = nn.Dense(self.embed_dim)(mlp)
        x = nn.LayerNorm()(x + mlp)
        return x


class ArithmeticTransformer(nn.Module):
    vocab_size: int
    embed_dim: int
    num_layers: int
    num_heads: int
    mlp_dim: int
    max_len: int
    dropout_rate: float = 0.0

    @nn.compact
    def __call__(self, x, train=True):
        # Token embedding + learned positional embedding
        tok_emb = nn.Embed(num_embeddings=self.vocab_size, features=self.embed_dim)(x)
        pos_emb = self.param(
            "pos_emb",
            nn.initializers.normal(stddev=0.02),
            (self.max_len, self.embed_dim),
        )
        x = tok_emb + pos_emb

        # Transformer blocks
        for _ in range(self.num_layers):
            x = TransformerBlock(
                embed_dim=self.embed_dim,
                num_heads=self.num_heads,
                mlp_dim=self.mlp_dim,
                dropout_rate=self.dropout_rate,
            )(x, train=train)

        # Output projection
        logits = nn.Dense(self.vocab_size)(x)
        return logits


def count_params(state):
    """Count trainable parameters."""
    return sum(p.size for p in jax.tree_util.tree_leaves(state.params))


# --- Training ---

def create_train_state(rng, model, learning_rate, batch_size):
    """Initialize training state."""
    dummy_input = jnp.ones((batch_size, MAX_SEQ_LEN), dtype=jnp.int32)
    params = model.init(rng, dummy_input, train=False)["params"]
    tx = optax.adamw(learning_rate, b1=0.9, b2=0.95, weight_decay=0.01)
    return train_state.TrainState.create(apply_fn=model.apply, params=params, tx=tx)


@jax.jit
def train_step(state, batch):
    """Single training step: predict next token."""
    def loss_fn(params):
        logits = state.apply_fn({"params": params}, batch, train=True)
        # Shift: predict next token
        logits_shifted = logits[:, :-1, :]
        targets = batch[:, 1:]
        loss = optax.softmax_cross_entropy_with_integer_labels(logits_shifted, targets)
        # Mask padding tokens
        mask = targets != TOKEN_TO_ID[PAD_TOKEN]
        loss = jnp.where(mask, loss, 0.0)
        return loss.sum() / mask.sum()

    loss, grads = jax.value_and_grad(loss_fn)(state.params)
    state = state.apply_gradients(grads=grads)
    return state, loss


@jax.jit
def eval_step(state, batch):
    """Compute loss on a batch without training."""
    logits = state.apply_fn({"params": state.params}, batch, train=False)
    logits_shifted = logits[:, :-1, :]
    targets = batch[:, 1:]
    loss = optax.softmax_cross_entropy_with_integer_labels(logits_shifted, targets)
    mask = targets != TOKEN_TO_ID[PAD_TOKEN]
    loss = jnp.where(mask, loss, 0.0)
    return loss.sum() / mask.sum()


def compute_accuracy(state, batch):
    """Compute next-token accuracy (excluding padding)."""
    logits = state.apply_fn({"params": state.params}, batch, train=False)
    preds = jnp.argmax(logits[:, :-1, :], axis=-1)
    targets = batch[:, 1:]
    mask = targets != TOKEN_TO_ID[PAD_TOKEN]
    correct = jnp.sum((preds == targets) * mask)
    total = jnp.sum(mask)
    return float(correct / total) if total > 0 else 0.0


def train_model(
    model_config,
    train_tokens,
    batch_size=128,
    learning_rate=3e-4,
    eval_every=1000,
    seed=42,
):
    """Train a model and return metrics."""
    rng = jax.random.PRNGKey(seed)
    np.random.seed(seed)
    random.seed(seed)

    model = ArithmeticTransformer(**model_config)
    rng, init_rng = jax.random.split(rng)
    state = create_train_state(init_rng, model, learning_rate, batch_size)
    n_params = count_params(state)

    # Generate dataset
    n_examples = train_tokens // MAX_SEQ_LEN
    train_data = generate_dataset(n_examples)
    val_data = generate_dataset(n_examples // 10)

    # Training loop
    steps = 0
    history = []
    best_val_loss = float("inf")
    start_time = time.time()

    while steps * batch_size * MAX_SEQ_LEN < train_tokens:
        # Sample batch
        idx = np.random.randint(0, len(train_data), size=batch_size)
        batch = jnp.array(train_data[idx])

        state, loss = train_step(state, batch)
        steps += 1

        if steps % eval_every == 0:
            val_losses = []
            for i in range(0, min(len(val_data), 1024), batch_size):
                val_batch = jnp.array(val_data[i : i + batch_size])
                if val_batch.shape[0] > 0:
                    val_losses.append(float(eval_step(state, val_batch)))
            val_loss = np.mean(val_losses)
            train_acc = compute_accuracy(state, batch)
            best_val_loss = min(best_val_loss, val_loss)
            history.append(
                {
                    "step": steps,
                    "tokens": steps * batch_size * MAX_SEQ_LEN,
                    "train_loss": float(loss),
                    "val_loss": float(val_loss),
                    "train_acc": float(train_acc),
                }
            )
            print(
                f"  Step {steps:6d} | Tokens {steps * batch_size * MAX_SEQ_LEN:9d} | "
                f"Train loss {loss:.4f} | Val loss {val_loss:.4f} | Train acc {train_acc:.3f}"
            )

    elapsed = time.time() - start_time
    final_val_acc = compute_accuracy(state, jnp.array(val_data[:batch_size]))

    return {
        "n_params": int(n_params),
        "train_tokens": int(steps * batch_size * MAX_SEQ_LEN),
        "best_val_loss": float(best_val_loss),
        "final_val_acc": float(final_val_acc),
        "elapsed_sec": elapsed,
        "history": history,
        "config": model_config,
    }


# --- Scaling sweep ---

MODEL_CONFIGS = {
    "1M": {
        "vocab_size": VOCAB_SIZE,
        "embed_dim": 64,
        "num_layers": 2,
        "num_heads": 4,
        "mlp_dim": 256,
        "max_len": MAX_SEQ_LEN,
    },
    "3M": {
        "vocab_size": VOCAB_SIZE,
        "embed_dim": 128,
        "num_layers": 3,
        "num_heads": 4,
        "mlp_dim": 512,
        "max_len": MAX_SEQ_LEN,
    },
    "6M": {
        "vocab_size": VOCAB_SIZE,
        "embed_dim": 192,
        "num_layers": 4,
        "num_heads": 6,
        "mlp_dim": 768,
        "max_len": MAX_SEQ_LEN,
    },
    "10M": {
        "vocab_size": VOCAB_SIZE,
        "embed_dim": 256,
        "num_layers": 4,
        "num_heads": 8,
        "mlp_dim": 1024,
        "max_len": MAX_SEQ_LEN,
    },
    "20M": {
        "vocab_size": VOCAB_SIZE,
        "embed_dim": 384,
        "num_layers": 4,
        "num_heads": 6,
        "mlp_dim": 1536,
        "max_len": MAX_SEQ_LEN,
    },
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-size", default="10M", choices=list(MODEL_CONFIGS.keys()))
    parser.add_argument("--train-tokens", type=int, default=1_000_000)
    parser.add_argument("--batch-size", type=int, default=128)
    parser.add_argument("--lr", type=float, default=3e-4)
    parser.add_argument("--eval-every", type=int, default=1000)
    parser.add_argument("--output-dir", default="run_default")
    parser.add_argument("--sweep", action="store_true", help="Run full scaling sweep")
    args = parser.parse_args()

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.sweep:
        sizes = ["1M", "3M", "6M", "10M"]
        token_counts = [250_000, 500_000, 1_000_000, 2_000_000]
        results = []
        for size in sizes:
            for tokens in token_counts:
                print(f"\n=== Sweep: {size} model, {tokens} tokens ===")
                result = train_model(
                    MODEL_CONFIGS[size],
                    train_tokens=tokens,
                    batch_size=args.batch_size,
                    learning_rate=args.lr,
                    eval_every=args.eval_every,
                )
                results.append(result)
                print(f"Params: {result['n_params']:,} | Best val loss: {result['best_val_loss']:.4f} | Time: {result['elapsed_sec']:.1f}s")
                # Save intermediate
                with open(out_dir / f"sweep_{size}_{tokens}.json", "w") as f:
                    json.dump(result, f, indent=2)

        with open(out_dir / "sweep_summary.json", "w") as f:
            json.dump(results, f, indent=2)
        print(f"\nSweep complete. Summary saved to {out_dir / 'sweep_summary.json'}")
    else:
        print(f"\n=== Training {args.model_size} model on {args.train_tokens} tokens ===")
        result = train_model(
            MODEL_CONFIGS[args.model_size],
            train_tokens=args.train_tokens,
            batch_size=args.batch_size,
            learning_rate=args.lr,
            eval_every=args.eval_every,
        )
        print(f"Params: {result['n_params']:,} | Best val loss: {result['best_val_loss']:.4f} | Time: {result['elapsed_sec']:.1f}s")
        with open(out_dir / "result.json", "w") as f:
            json.dump(result, f, indent=2)
        print(f"Result saved to {out_dir / 'result.json'}")


if __name__ == "__main__":
    main()
