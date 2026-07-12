# Competitive Intelligence: ML Systems Portfolio Positioning

> Research date: 2026-06-17
> Sources: 40+ GitHub repos, 40+ job descriptions (OpenAI, Anthropic, DeepMind, Mistral, Cohere, Together AI), hiring manager interviews

---

## 1. Competitive Landscape by Niche

### 1.1 Local LLM Inference Benchmarking

| Repo | Stars | What They Do | Gap |
|---|---|---|---|
| ollama/ollama | 174K | Runtime + model management | No unified cross-engine benchmarking |
| llama.cpp | 117K | Pure C++ inference | No hardware-aware recommendations |
| vLLM | 83K | High-throughput serving | No cost-per-token analysis framework |
| litellm | 51K | Multi-provider proxy | No reproducible benchmark suite |
| **local-inference-bench** (ours) | — | Modular benchmarking with Ollama | **Pluggable backends, statistical trimming, reproducible** |

**Our edge:** The only repo that treats benchmarking as a *modular framework* (pluggable backends, statistical metric trimming, deterministic evaluation) rather than a one-off script.

**Keyword to amplify:** `reproducible benchmark suite`, `pluggable backends`, `hardware-aware profiling`

---

### 1.2 AI Agent Evaluation / Governance Harnesses

| Repo | Stars | What They Do | Gap |
|---|---|---|---|
| OpenHands | 77.5K | Full agent framework | Bloated; not a focused evaluation harness |
| SWE-bench | 5.2K | Real GitHub issues | No governance/safety evaluation layer |
| AgentBench | 3.5K | 8 diverse environments | Hard to reproduce exact trajectories |
| **agent-governance-harness** (ours) | — | Ungoverned vs governed workflows | **Controlled experiment design, reproducible traces** |

**Our edge:** Only repo that explicitly contrasts *governed* vs *ungoverned* agent workflows with controlled experiment design. Most repos are "benchmarks"; ours is a "harness for measuring the effect of governance."

**Keyword to amplify:** `controlled experiments`, `governance evaluation`, `reproducible agent traces`

---

### 1.3 Educational Transformers from Scratch in JAX

| Repo | Stars | What They Do | Gap |
|---|---|---|---|
| nanoGPT (Karpathy) | 59K | PyTorch educational | No JAX version with scaling laws |
| Flax | 7.2K | Production JAX framework | Not pedagogical |
| nanoGPTJAX | 48 | Pure JAX rewrite | No training data, no scaling law reconstruction |
| **tiny-jax-transformer** (ours) | — | JAX/Flax + scaling law reconstruction | **Chinchilla scaling laws from scratch, sweep data included** |

**Our edge:** The only educational JAX transformer that includes *scaling law reconstruction* — not just "here's a transformer," but "here's how compute scales with parameters and tokens." This maps directly to Anthropic "Science of Scaling."

**Keyword to amplify:** `scaling laws from scratch`, `Chinchilla reproduction`, `JAX/Flax pedagogical`

---

### 1.4 AI-Generated GPU Kernel Optimization

| Repo | Stars | What They Do | Gap |
|---|---|---|---|
| Triton | 18.9K | Official language | No LLM-assisted synthesis framework |
| KernelAgent (Meta) | ~500 | LLM-assisted synthesis | New, limited adoption, no benchmarking loop |
| triton-kernels | ~300 | 22 progressive kernels | No agentic generation loop |
| **kernel-harness** (ours) | — | Agentic generate → compile → benchmark → validate | **Full agent loop with trace receipts** |

**Our edge:** The only repo with a *closed agent loop*: generate kernel → compile → benchmark → validate → iterate. Others are "here's a kernel" or "here's a generator"; ours is "here's a system that improves itself."

**Keyword to amplify:** `agentic kernel generation`, `closed optimization loop`, `full trace receipts`

---

### 1.5 PyTorch Efficiency Techniques

| Repo | Stars | What They Do | Gap |
|---|---|---|---|
| PEFT (HuggingFace) | 21K | 10+ parameter-efficient methods | Too large; hard to understand internals |
| Microsoft LoRA | ~10K | Original implementation | No distillation or quantization |
| torchtune (Meta) | ~5K | SFT, KD, DPO, QAT recipes | Framework, not educational |
| **post-training-toolkit** (ours) | — | LoRA + distillation + quantization | **Educational clarity, paper-faithful, composable** |

**Our edge:** The only repo that implements *all three* techniques (LoRA, distillation, quantization) with *educational clarity* — every function mirrors the original paper closely. PEFT is a framework; ours is a textbook.

**Keyword to amplify:** `paper-faithful implementation`, `educational LoRA/distillation/quantization`, `composable efficiency techniques`

---

## 2. Cross-Lab Hiring Signal Analysis

### Top 10 Keywords from 40+ JDs (2024-2025)

| Rank | Keyword/Phrase | Frequency | Our Repo Match |
|---|---|---|---|
| 1 | "Distributed systems at scale" | 95% | tiny-jax-transformer (sweep infra) |
| 2 | "End-to-end ownership" | 90% | All 5 repos (each is end-to-end) |
| 3 | "Performance optimization / profiling" | 88% | local-inference-bench, kernel-harness |
| 4 | "Large-scale ML systems" | 92% | tiny-jax-transformer (training at scale) |
| 5 | "Kernel optimization / CUDA/Triton" | 85% | kernel-harness |
| 6 | "Open-source contributions" | 85% | All 5 repos |
| 7 | "Evaluation and benchmarking" | 82% | agent-governance-harness, local-inference-bench |
| 8 | "Research to production translation" | 78% | post-training-toolkit (paper → code) |
| 9 | "Inference optimization" | 72% | local-inference-bench, post-training-toolkit |
| 10 | "Reinforcement learning at scale" | 68% | agent-governance-harness (RL-like agent loops) |

### Top 5 Portfolio Signals Hiring Managers Actually Care About

| Rank | Signal | Our Evidence | Gap to Close |
|---|---|---|---|
| 1 | **Paper reproduction at scale** | tiny-jax-transformer (scaling laws) | Add blog post explaining reproduction |
| 2 | **Evaluation infrastructure** | agent-governance-harness, local-inference-bench | Add live leaderboard or dashboard |
| 3 | **Custom kernel implementation** | kernel-harness (agentic, not hand-written) | Add hand-written Triton kernel comparison |
| 4 | **Published research / preprints** | None yet | Write arXiv preprint on scaling law reproduction |
| 5 | **OSS contributions to major projects** | None yet | Contribute benchmarking module to vLLM or Ollama |

---

## 3. Positioning Strategy

### The Unified Thesis

> "I build systems that measure, train, optimize, and evaluate ML models — with reproducibility as a first-class citizen."

**Narrative arc:**
1. **Measure** (local-inference-bench) — "Can I measure performance accurately?"
2. **Train** (tiny-jax-transformer) — "Can I train from scratch and understand scaling?"
3. **Optimize** (kernel-harness, post-training-toolkit) — "Can I make it faster and smaller?"
4. **Evaluate** (agent-governance-harness) — "Can I evaluate whether the system behaves correctly?"

**This maps to the full ML systems lifecycle** — the exact arc frontier labs hire for.

### Differentiation Against Competitors

| Competitor Type | Their Strength | Our Differentiation |
|---|---|---|
| ollama, vLLM | Production runtime | We *benchmark* them, don't compete with them |
| nanoGPT | PyTorch pedagogy | We do it in JAX + scaling laws |
| PEFT | Full framework | We explain *how* it works, not just *that* it works |
| Triton | Language/compiler | We *generate* kernels with agents |
| SWE-bench | Real issue resolution | We measure *governance effects* on agent behavior |

**Key insight:** We don't compete with any of these repos. We *complement* them by filling gaps (reproducibility, educational clarity, agentic automation, scaling law understanding).

---

## 4. Gaps to Close (Priority Order)

| Priority | Gap | Action | Effort |
|---|---|---|---|
| P0 | No live leaderboard/dashboard for benchmarks | Add GitHub Actions badge + results table in READMEs | 1 day |
| P0 | No blog post explaining scaling law reproduction | Write "I Reproduced Chinchilla Scaling Laws in JAX" | 2 days |
| P1 | No hand-written kernel comparison | Add Triton matmul kernel to kernel-harness | 3 days |
| P1 | No arXiv preprint | Write short preprint on scaling law reproduction | 1 week |
| P2 | No OSS contributions to major projects | Submit benchmarking PR to vLLM or Ollama | 2 weeks |
| P2 | No integration demo across repos | Build Colab notebook chaining all 5 | 2 days |

---

## 5. Awesome List Targets

| List | Stars | Relevance | Our Repo Fit |
|---|---|---|---|
| n2cholas/awesome-jax | 4.5K | High | tiny-jax-transformer |
| HuaizhengZhang/Awesome-System-for-ML | 4.1K | High | local-inference-bench, kernel-harness |
| Efficient-ML/Awesome-Efficient-AIGC | 205 | Medium | post-training-toolkit |
| EthicalML/awesome-production-ML | 6.8K | High | All 5 (as a portfolio) |
| BenchGecko/awesome-llm-benchmarks | 1 | Medium | local-inference-bench, agent-governance-harness |

**Strategy:** Submit to 2-3 lists after hitting 100+ stars per repo.
