# Experiment 1: Local Inference Baseline

**Track:** 01 — Inference Kernels  
**Phase:** Phase 1  
**Status:** Partially complete (3 of 5 models benchmarked on Anvil; qwen3:8b and llama3.1:8b pending download)  
**Agent:** TBD  
**Date:** 2026-06-17

---

## Goal

Benchmark small/medium local models across Windows RTX 3080 Ti and Mac mini M4 Pro to establish a reproducible performance baseline.

## Motivation

Feinberg identifies kernel and inference work as "the most direct path into the labs." Before attempting kernel optimization, we must understand the baseline: what performance does existing local hardware deliver with standard inference stacks?

## Hardware Targets

| Machine | GPU/Accelerator | VRAM | OS | Inference Stack |
|---|---|---|---|---|
| Anvil | RTX 3080 Ti | 12 GB | Windows 11 | Ollama, llama.cpp, vLLM (if feasible) |
| Nodezero | M4 Pro (Apple Silicon) | 36 GB unified | macOS 15 | Ollama, mlx (if feasible) |

## Models

| Model | Size | Quantization | Rationale |
|---|---|---|---|
| Qwen3 8B | ~8B | q4_0, q8_0 | Default general chat model on Anvil |
| Llama 3.1 8B | ~8B | q4_0, q8_0 | Widely used baseline |
| Gemma 3 4B | ~4B | q4_0 | Smaller model for CPU/GPU edge cases |
| Phi-4 | ~4B | q4_0 | Microsoft small model, good efficiency benchmark |

*(Model list may be adjusted based on availability at run time.)*

## Measures

| Metric | Definition | Tooling |
|---|---|---|
| **Throughput** | tokens/sec (generation) | Ollama `/api/generate` timing, or custom script |
| **Time-to-first-token (TTFT)** | ms from prompt submission to first token | Same as above |
| **Memory usage** | Peak VRAM / unified memory during inference | `nvidia-smi` (Anvil); `top` / Activity Monitor (Nodezero) |
| **Setup complexity** | Steps required to get model running from scratch | Manual log + script automation |
| **Failure modes** | Crashes, OOM, incorrect output, thermal throttling | Observation log |

## Protocol

1. **Environment setup**
   - Document Ollama version, GPU driver version, OS version.
   - Pull each model via Ollama; record download time and disk usage.

2. **Warm-up run**
   - Single generation to warm up GPU / cache.

3. **Benchmark runs**
   - For each model × quantization:
     - Prompt: fixed-length prompt (~500 tokens, same text).
     - Generation: max 256 tokens, temperature 0.0 (deterministic).
     - Run 5 times; discard fastest and slowest; average remaining 3.

4. **Data collection**
   - Record throughput, TTFT, memory, and any anomalies per run.

5. **Report generation**
   - Table: model × hardware × metric.
   - Narrative: what worked, what failed, surprises, limitations.

## Success Criteria

- [x] At least 3 models benchmarked on Anvil.
- [ ] At least 2 models benchmarked on Nodezero (or documented reason if not feasible).
- [x] All metrics documented in a markdown report.
- [x] Reproduction instructions are sufficient for a third party to replicate on similar hardware.
- [ ] qwen3:8b and llama3.1:8b benchmarked (pending download).
- [ ] Nodezero cross-hardware benchmark completed.

## Limitations (Anticipated)

- Windows + Ollama is not the stack frontier labs use (Linux + custom inference is standard). This is a local baseline, not a frontier-lab reproduction.
- M4 Pro unified memory behaves differently from discrete GPU VRAM; comparisons are approximate.
- Small models (4B–8B) are not "frontier scale"; the proof is methodology and systems thinking, not scale.

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| OOM on RTX 3080 Ti 12 GB | Start with 4B models; increase gradually; document failure |
| Ollama on Windows has different performance characteristics than Linux | Acknowledge in report; consider WSL2 run as follow-up |
| Nodezero not reachable | Queue locally; document alternative path |

## Output

- `tracks/01-inference-kernels/experiments/2026-06-XX-local-inference-baseline/`
  - `README.md` (reproduction instructions)
  - `benchmark.py` (script)
  - `results.md` (report)
  - `raw/` (raw timing logs)

## Receipt

- **Planned by:** devin (agent handoff ingestion)
- **Approved by:** Reuben (operator)
- **Executed by:** devin
- **Session:** 2026-06-17
- **Commit:** `ddda092` (partial results)
- **Bus post:** TBD upon full completion
