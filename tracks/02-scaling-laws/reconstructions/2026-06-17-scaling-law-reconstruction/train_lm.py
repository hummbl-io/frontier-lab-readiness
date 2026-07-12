"""
JAX/Flax Transformer Language Model — Scaling Law Reconstruction

Trains small transformers on TinyShakespeare, then derives
Kaplan/Chinchilla-style scaling laws by sweeping model size
and training tokens.

Usage:
    python train_lm.py --model-size 6M --train-tokens 2M --output-dir run_6M
    python train_lm.py --sweep --output-dir sweep

Environment: JAX 0.4.21 (CPU), Flax 0.8.4, Optax 0.2.2
"""

import argparse
import json
import time
from pathlib import Path
from urllib.request import urlopen

import jax
import jax.numpy as jnp
import numpy as np
from flax import linen as nn
from flax.training import train_state
import optax

# TinyShakespeare URL
DATA_URL = "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt"
MAX_SEQ_LEN = 128


def download_data():
    """Download TinyShakespeare."""
    cache_path = Path("tinyshakespeare.txt")
    if cache_path.exists():
        return cache_path.read_text(encoding="utf-8")
    print("Downloading TinyShakespeare...")
    text = urlopen(DATA_URL).read().decode("utf-8")
    cache_path.write_text(text, encoding="utf-8")
    return text


def encode_dataset(text):
    """Character-level tokenization."""
    chars = sorted(set(text))
    vocab_size = len(chars)
    stoi = {ch: i for i, ch in enumerate(chars)}
    itos = {i: ch for i, ch in enumerate(chars)}
    data = np.array([stoi[c] for c in text], dtype=np.int32)
    return data, chars, stoi, itos, vocab_size


def get_batch(data, batch_size, seq_len, rng):
    """Sample a random batch of contiguous sequences."""
    ix = rng.integers(0, len(data) - seq_len, size=batch_size)
    x = np.stack([data[i : i + seq_len] for i in ix])
    y = np.stack([data[i + 1 : i + 1 + seq_len] for i in ix])
    return jnp.array(x), jnp.array(y)


class TransformerLM(nn.Module):
    vocab_size: int
    embed_dim: int
    num_layers: int
    num_heads: int
    mlp_dim: int
    max_len: int
    dropout_rate: float = 0.0

    @nn.compact
    def __call__(self, x, train=True):
        tok_emb = nn.Embed(num_embeddings=self.vocab_size, features=self.embed_dim)(x)
        pos_emb = self.param(
            "pos_emb",
            nn.initializers.normal(stddev=0.02),
            (self.max_len, self.embed_dim),
        )
        x = tok_emb + pos_emb

        for _ in range(self.num_layers):
            attn = nn.MultiHeadDotProductAttention(
                num_heads=self.num_heads,
                qkv_features=self.embed_dim,
                out_features=self.embed_dim,
                dropout_rate=self.dropout_rate,
            )(x, deterministic=not train)
            x = nn.LayerNorm()(x + attn)
            mlp = nn.Dense(self.mlp_dim)(x)
            mlp = nn.gelu(mlp)
            mlp = nn.Dense(self.embed_dim)(mlp)
            x = nn.LayerNorm()(x + mlp)

        logits = nn.Dense(self.vocab_size)(x)
        return logits


def count_params(state):
    return sum(p.size for p in jax.tree_util.tree_leaves(state.params))


def create_train_state(rng, model, lr, batch_size, seq_len):
    dummy = jnp.ones((batch_size, seq_len), dtype=jnp.int32)
    params = model.init(rng, dummy, train=False)["params"]
    tx = optax.adamw(lr, b1=0.9, b2=0.95, weight_decay=0.01)
    return train_state.TrainState.create(apply_fn=model.apply, params=params, tx=tx)


@jax.jit
def train_step(state, x, y):
    def loss_fn(params):
        logits = state.apply_fn({"params": params}, x, train=True)
        loss = optax.softmax_cross_entropy_with_integer_labels(logits, y)
        return loss.mean()
    loss, grads = jax.value_and_grad(loss_fn)(state.params)
    state = state.apply_gradients(grads=grads)
    return state, loss


@jax.jit
def eval_step(state, x, y):
    logits = state.apply_fn({"params": state.params}, x, train=False)
    loss = optax.softmax_cross_entropy_with_integer_labels(logits, y)
    return loss.mean()


def train_lm(model_config, train_tokens, batch_size=64, lr=3e-4, eval_every=500, seed=42):
    rng = jax.random.PRNGKey(seed)
    np_rng = np.random.default_rng(seed)

    text = download_data()
    data, chars, stoi, itos, vocab_size = encode_dataset(text)

    # Train/val split (90/10)
    split = int(0.9 * len(data))
    train_data, val_data = data[:split], data[split:]

    config = {**model_config, "vocab_size": vocab_size, "max_len": MAX_SEQ_LEN}
    model = TransformerLM(**config)
    rng, init_rng = jax.random.split(rng)
    state = create_train_state(init_rng, model, lr, batch_size, MAX_SEQ_LEN)
    n_params = count_params(state)

    steps = 0
    history = []
    best_val_loss = float("inf")
    start_time = time.time()

    while steps * batch_size * MAX_SEQ_LEN < train_tokens:
        x, y = get_batch(train_data, batch_size, MAX_SEQ_LEN, np_rng)
        state, loss = train_step(state, x, y)
        steps += 1

        if steps % eval_every == 0:
            val_losses = []
            for _ in range(20):
                x_val, y_val = get_batch(val_data, batch_size, MAX_SEQ_LEN, np_rng)
                val_losses.append(float(eval_step(state, x_val, y_val)))
            val_loss = np.mean(val_losses)
            best_val_loss = min(best_val_loss, val_loss)
            history.append({
                "step": steps,
                "tokens": steps * batch_size * MAX_SEQ_LEN,
                "train_loss": float(loss),
                "val_loss": float(val_loss),
            })
            print(f"  Step {steps:6d} | Tokens {steps*batch_size*MAX_SEQ_LEN:9d} | Train {loss:.4f} | Val {val_loss:.4f}")

    elapsed = time.time() - start_time
    return {
        "n_params": int(n_params),
        "train_tokens": int(steps * batch_size * MAX_SEQ_LEN),
        "best_val_loss": float(best_val_loss),
        "elapsed_sec": elapsed,
        "history": history,
        "config": config,
        "vocab_size": vocab_size,
    }


MODEL_CONFIGS = {
    "200K": {"embed_dim": 32, "num_layers": 2, "num_heads": 2, "mlp_dim": 128},
    "1M": {"embed_dim": 64, "num_layers": 3, "num_heads": 4, "mlp_dim": 256},
    "3M": {"embed_dim": 128, "num_layers": 3, "num_heads": 4, "mlp_dim": 512},
    "6M": {"embed_dim": 192, "num_layers": 4, "num_heads": 6, "mlp_dim": 768},
    "10M": {"embed_dim": 256, "num_layers": 4, "num_heads": 8, "mlp_dim": 1024},
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-size", default="6M", choices=list(MODEL_CONFIGS.keys()))
    parser.add_argument("--train-tokens", type=int, default=2_000_000)
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--lr", type=float, default=3e-4)
    parser.add_argument("--eval-every", type=int, default=500)
    parser.add_argument("--output-dir", default="run_default")
    parser.add_argument("--sweep", action="store_true")
    args = parser.parse_args()

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.sweep:
        sizes = ["200K", "1M", "3M", "6M", "10M"]
        token_counts = [250_000, 500_000, 1_000_000, 2_000_000, 4_000_000]
        results = []
        for size in sizes:
            for tokens in token_counts:
                print(f"\n=== Sweep: {size} model, {tokens} tokens ===")
                result = train_lm(
                    MODEL_CONFIGS[size],
                    train_tokens=tokens,
                    batch_size=args.batch_size,
                    lr=args.lr,
                    eval_every=args.eval_every,
                )
                results.append(result)
                print(f"Params: {result['n_params']:,} | Best val loss: {result['best_val_loss']:.4f} | Time: {result['elapsed_sec']:.1f}s")
                with open(out_dir / f"sweep_{size}_{tokens}.json", "w") as f:
                    json.dump(result, f, indent=2)

        with open(out_dir / "sweep_summary.json", "w") as f:
            json.dump(results, f, indent=2)
        print(f"\nSweep saved to {out_dir / 'sweep_summary.json'}")
    else:
        print(f"\n=== Training {args.model_size} model on {args.train_tokens} tokens ===")
        result = train_lm(
            MODEL_CONFIGS[args.model_size],
            train_tokens=args.train_tokens,
            batch_size=args.batch_size,
            lr=args.lr,
            eval_every=args.eval_every,
        )
        print(f"Params: {result['n_params']:,} | Best val loss: {result['best_val_loss']:.4f} | Time: {result['elapsed_sec']:.1f}s")
        with open(out_dir / "result.json", "w") as f:
            json.dump(result, f, indent=2)
        print(f"Result saved to {out_dir / 'result.json'}")


if __name__ == "__main__":
    main()
