# Experiment 3: Scaling-Law Reconstruction

**Track:** 02 — Scaling Laws  
**Phase:** Phase 1  
**Status:** Spec (not yet implemented)  
**Agent:** TBD  
**Date:** 2026-06-17

---

## Goal

Reconstruct a small scaling-law exercise from public educational materials, demonstrating implementation correctness, plot reproduction, and explanatory clarity.

## Motivation

Feinberg explicitly recommends reading and doing **every exercise** in the JAX scaling book. This experiment operationalizes that recommendation at a scope feasible on local/Colab hardware. It signals mathematical maturity and empirical rigor—two traits Feinberg identifies as predictive of frontier-lab success.

## Target Exercise (adapted from Feinberg)

1. **Code a ~10M parameter transformer from scratch** using JAX, Flax, and Optax.
2. **Hard-code the vocabulary** to digits 0-9, space, `+`, `=`.
3. **Generate a dataset** of simple up-to-3-digit addition problems.
4. **Train the model** on T4 GPU or local RTX 3080 Ti (pad examples to fixed length).
5. **Derive Chinchilla laws** for this model: find the optimal model size vs. training tokens tradeoff.
6. **Compare dense vs. MoE** architectures at the same parameter budget.

*(Note: The Pallas kernel exercise—writing a kernel that beats `jax.lax.ragged_dot`—is deferred to Phase 2 due to toolchain complexity.)*

## Measures

| Metric | Definition | How Measured |
|---|---|---|
| **Implementation correctness** | Model trains and achieves near-perfect accuracy on the arithmetic task | Test accuracy > 95% |
| **Plot reproduction** | Training curves, loss vs. parameters, loss vs. tokens are reproducible | Visual comparison across runs |
| **Chinchilla derivation quality** | Clear derivation of optimal compute allocation | Written explanation + code |
| **Dense vs. MoE comparison** | Correctness of MoE implementation; performance/efficiency tradeoff | Accuracy, training time, parameter count |
| **Explanation quality** | A reader can follow the notebook without prior knowledge | Peer review or self-assessment against rubric |
| **Limitations acknowledgment** | Explicit list of what this exercise does NOT prove | Written section |

## Protocol

1. **Setup**
   - Document JAX version, CUDA version, hardware used.
   - Verify TPU/GPU access (Colab T4 or local RTX).

2. **Model implementation**
   - Implement transformer from scratch (no high-level model library like Hugging Face Transformers).
   - Use only JAX, Flax, Optax.

3. **Dataset generation**
   - Generate 100K–1M addition examples (up to 3 digits).
   - Split train/val/test.

4. **Training**
   - Train multiple model sizes (e.g., 1M, 5M, 10M parameters) for multiple token counts.
   - Record loss curves.

5. **Scaling-law derivation**
   - Fit power-law relationships between loss, parameters, and tokens.
   - Derive optimal allocation for a fixed compute budget.

6. **MoE extension**
   - Implement a minimal MoE layer.
   - Train a MoE model with comparable total parameters.
   - Compare to dense baseline.

7. **Writeup**
   - Jupyter notebook with inline explanation.
   - Standalone markdown report for readers who do not run the notebook.

## Success Criteria

- [ ] Transformer trains from scratch in JAX to > 95% accuracy on arithmetic.
- [ ] Scaling-law plots are reproducible and match theoretical expectations.
- [ ] Chinchilla-style derivation is present and correct.
- [ ] Dense vs. MoE comparison includes at least one quantitative metric.
- [ ] Writeup is understandable to a reader with basic ML background.

## Limitations (Anticipated)

- 10M parameters is tiny by frontier standards; the proof is methodology, not scale.
- Arithmetic is a toy domain; scaling laws here may not transfer to natural language.
- Colab T4 is slow; local RTX may require careful batch sizing.
- MoE implementation is minimal; does not include load balancing penalties or expert routing optimizations used in production.

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| JAX on Windows is painful | Use Colab for implementation; document local reproduction attempts |
| Training unstable at small scale | Use learning-rate warmup, weight decay, and small learning rates |
| MoE layer is buggy | Start with dense-only; add MoE only after dense baseline works |
| Time overrun | Scope to dense + simple MoE; defer Pallas kernel to Phase 2 |

## Output

- `tracks/02-scaling-laws/reconstructions/2026-06-XX-scaling-law-reconstruction/`
  - `README.md` (reproduction instructions)
  - `transformer.ipynb` (training notebook)
  - `report.md` (standalone writeup)
  - `figures/` (exported plots)

## Receipt

- **Planned by:** devin (agent handoff ingestion)
- **Approved by:** Reuben (operator)
- **Session:** TBD
- **Bus post:** TBD upon completion
