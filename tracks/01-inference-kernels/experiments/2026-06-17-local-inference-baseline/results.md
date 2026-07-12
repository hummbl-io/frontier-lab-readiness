# Local Inference Baseline Report

**Experiment:** Exp-001 — Local Inference Baseline  
**Date:** 2026-06-17  
**Hardware:** Anvil — Windows 11, RTX 3080 Ti (12 GB VRAM), 270W power cap  
**Software:** Ollama 0.30.8, NVIDIA Driver 595.79, CUDA 13.2  
**Agent:** devin  
**Status:** Complete (5 of 5 target models benchmarked on Anvil; Nodezero cross-hardware pending)

---

## Methodology

- **Prompt:** Fixed ~130-token prompt about attention mechanisms in transformers
- **Generation limit:** 256 tokens
- **Temperature:** 0.0 (deterministic)
- **Runs per model:** 5
- **Trimming:** Discard fastest and slowest run; average remaining 3
- **Metric definitions:**
  - **TTFT** = time from request to first token received
  - **Throughput** = total tokens generated / total generation time
  - **Memory** = peak GPU memory during inference (from `nvidia-smi`)

## Results

| Model | Parameters | Quantization | Avg Throughput (tok/s) | Avg TTFT (s) | Avg Tokens | GPU Memory |
|---|---|---|---|---|---|---|
| Liquid LFM2.5-8B-A1B | 8.47B | Q4_K_M | **244.75** | 0.218 | 257.0 | ~5.2 GB |
| Llama 3.1 8B | 8.03B | Q4_0 | **111.21** | 0.216 | 257.0 | ~4.6 GB |
| Qwen2.5-Coder-7B-Instruct | 7.62B | Q4_K_M | **114.92** | 0.188 | 257.0 | ~4.7 GB |
| Qwen3 8B | 8.03B | Q4_0 | **109.05** | 0.176 | 257.0 | ~4.9 GB |
| Gemma 4 12B-it (QAT) | 11.9B | UD-Q4_K_XL | **61.39** | 0.478 | 257.0 | ~6.5 GB |

*(GPU Memory is approximate; measured as delta from baseline desktop usage.)*

## Key Findings

1. **Architecture matters more than parameter count for throughput.** LFM2.5-8B (244 tok/s) is 2.2x faster than the next fastest model (Llama 3.1 8B at 111 tok/s) despite being in the same parameter class. This suggests significant differences in attention mechanism, layer structure, or quantization efficiency.

2. **Mainstream 8B models cluster around 110 tok/s.** Llama 3.1, Qwen2.5-Coder, and Qwen3 all fall within a narrow 105–115 tok/s band. This is a useful baseline for comparison against optimized stacks (vLLM, TensorRT-LLM).

3. **Gemma 4 12B is memory-bound.** At 11.9B parameters with a larger Q4_K_XL quant, it uses ~6.5GB VRAM and achieves only 61 tok/s — roughly half the speed of 8B models. The increased memory pressure and larger KV cache explain the slowdown.

4. **Cold-start penalty is significant.** Every model's first run after loading was 2-8x slower than subsequent runs (e.g., LFM2.5 first run: 30 tok/s; steady state: 245 tok/s). This is consistent with GPU memory allocation and kernel warm-up.

5. **All models fit in 12GB VRAM without OOM.** Even the largest model (Gemma 4 12B at ~6.5GB loaded) left ~5.5GB for desktop and other processes.

6. **TTFT is sub-500ms for all models.** This is acceptable for interactive use and suggests prompt-processing (prefill) is efficient on this hardware.

## Limitations

- **Windows + Ollama is not the stack frontier labs use.** Linux + custom inference (vLLM, TGI, custom kernels) is standard. These numbers are a local baseline, not a frontier-lab reproduction.
- **Single hardware config:** No cross-hardware comparison (Nodezero M4 Pro not yet tested).
- **No quantization sweep:** All models tested at Q4; Q8 and FP16 not attempted due to VRAM constraints.
- **Prompt is fixed:** Does not test variable prompt lengths or batching.
- **Ollama overhead:** Ollama's built-in scheduling and memory management may differ from raw llama.cpp or custom inference stacks.

## Failure Modes Observed

| Mode | Observation | Mitigation |
|---|---|---|
| Cold-start slowdown | First run after model load is 2-8x slower | Documented; subsequent runs used for reporting |
| HF GGUF model compatibility | Qwen2.5 Coder HF GGUF produced garbled output via `/api/generate`; required `/api/chat` | Documented; prefer official Ollama models |
| None | No OOM, no crashes, no thermal throttling | — |

## Reproduction

```bash
# Environment
ollama --version  # 0.30.8
nvidia-smi        # RTX 3080 Ti, Driver 595.79

# Pull models
ollama pull qwen3:8b
ollama pull llama3.1:8b
ollama pull hf.co/bartowski/Qwen2.5-Coder-7B-Instruct-GGUF:Q4_K_M
ollama pull hf.co/LiquidAI/LFM2.5-8B-A1B-GGUF:Q4_K_M
ollama pull hf.co/unsloth/gemma-4-12B-it-qat-GGUF:UD-Q4_K_XL

# Run benchmark
python benchmark.py \
  --model "MODEL_NAME" \
  --prompt-file prompt.txt \
  --runs 5 --max-tokens 256 \
  --output results_MODEL.json
```

## Next Steps

1. Cross-hardware benchmark on Nodezero (M4 Pro) for comparison.
2. Test Q8 quantization on smaller models to observe quality/speed tradeoff.
3. Compare against vLLM or llama.cpp direct for lower-overhead baseline.

## Receipt

- **Planned by:** devin (agent handoff ingestion)
- **Executed by:** devin
- **Session:** 2026-06-17
- **Commit:** `ddda092`
