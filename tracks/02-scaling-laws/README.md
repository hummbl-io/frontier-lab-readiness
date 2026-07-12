# Track 02 — Scaling Laws

**Goal:** Demonstrate literacy in the empirical theory of LLMs through reconstruction, derivation, and controlled comparison.

**Alignment with Feinberg advice:** "Subject matter" — understanding the history and theory surrounding LLMs is necessary for efficient collaboration with frontier researchers.

---

## What This Track Produces

- Reconstructed scaling-law experiments (Chinchilla, dense vs. MoE)
- Educational notebooks with plots and explanations
- Evidence of mathematical maturity and empirical rigor

## What This Track Does Not Produce

- Novel scaling laws on frontier-scale models (compute-limited)
- Unreproducible claims about optimal model sizing

## Target Exercises (from Feinberg)

1. Code a ~10M parameter transformer from scratch in JAX/Flax/Optax.
2. Train on a simple arithmetic task (up-to-3-digit addition).
3. Derive Chinchilla laws for this model.
4. Compare dense vs. MoE architectures.
5. (Advanced) Write a Pallas kernel that beats `jax.lax.ragged_dot`.

## Feasibility Notes

- The base exercise (10M transformer, arithmetic) is feasible on a T4 GPU via Colab or on local RTX 3080 Ti.
- The Pallas kernel exercise requires TPU access or JAX on GPU with Pallas support; may be deferred to Phase 2.

## Directory Layout

```
tracks/02-scaling-laws/
  README.md              # This file
  reading-map.md         # Curated paper list with read/reconstruct status
  reconstructions/
    # Notebook + writeup subdirectories (dated)
```

## Experiment Log

| Date | Experiment | Status | Link |
|---|---|---|---|
| TBD | Chinchilla Reconstruction (Dense) | Planned | — |
| TBD | Dense vs. MoE Comparison | Planned | — |
| TBD | Pallas Kernel Optimization | Deferred | — |

## Key References

- JAX scaling book: https://jax-ml.github.io/scaling-book/
- Feinberg pretraining lecture: https://vladfeinberg.com/2025/04/24/gemini-flash-pretraining.html
- Chinchilla paper (Hoffmann et al., 2022)
