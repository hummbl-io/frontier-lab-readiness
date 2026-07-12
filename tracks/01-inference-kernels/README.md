# Track 01 — Inference Kernels

**Goal:** Build externally legible proof of competence in LLM inference, runtime performance, and kernel-level systems thinking.

**Alignment with Feinberg advice:** "Below the LLM stack" — the most direct path into frontier labs.

---

## What This Track Produces

- Reproducible benchmark reports for local inference
- Evidence of systems thinking (roofline analysis, bottleneck identification)
- Experimental code for quantization, kernel fusion, or inference-stack optimization

## What This Track Does Not Produce

- Production training infrastructure
- Proprietary CUDA kernels competitive with Flash Attention
- Unreproducible "vibe" benchmarks

## Current Hardware

| Machine | GPU | VRAM | OS | Role |
|---|---|---|---|---|
| Anvil | RTX 3080 Ti | 12 GB | Windows 11 | Primary local inference host |
| Nodezero | M4 Pro (Apple Silicon) | 36 GB unified | macOS 15 | Secondary inference host |

## Directory Layout

```
tracks/01-inference-kernels/
  README.md           # This file
  benchmark-plan.md   # Detailed benchmark protocol
  experiments/
    # Experiment subdirectories (dated)
```

## Experiment Log

| Date | Experiment | Status | Link |
|---|---|---|---|
| TBD | Local Inference Baseline | Planned | — |
| TBD | Kernel / Quantization Experiment | Planned | — |

## Key References

- Feinberg post: kernel work section
- Flash Attention series (see `sources/vlad-feinberg-frontier-lab.md`)
- JAX scaling book (see `sources/vlad-feinberg-frontier-lab.md`)
