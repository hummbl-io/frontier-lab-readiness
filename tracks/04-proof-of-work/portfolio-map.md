# Portfolio Map: Reuben's Assets → Frontier-Lab-Readable Categories

**Date:** 2026-06-17  
**Status:** Initial mapping; will be updated as experiments complete.

---

## Asset Table

| Asset | Category | Current Strength | Missing Proof | Priority |
|---|---|---|---|---|
| **Whether Book** | Agent systems / governance | Strong release receipts, original governance framework | External narrative; reproducible demo; standard agent-research terminology | High |
| **Local RTX 3080 Ti + M4 Pro mesh** | Inference systems | Strong hardware setup; multi-machine inference possible | Published benchmark suite; quantitative comparison | High |
| **HUMMBL / BaseN** | Systems thinking / mental models | Original framework; fleet governance | Technical examples linked to standard ML/AI concepts; model-agnostic demonstrations | Medium |
| **hummbl.io** | Product systems / deployed product | Live deployed product | Technical architecture writeup; performance and reliability metrics | Medium |
| **Agent review loops** | AI ops / governance / observability | Highly relevant to frontier-lab needs | Public-safe case study with controlled metrics | High |
| **Release receipts** | Reproducibility / auditability | Strong internal practice | Public example with full chain of custody | Medium |
| **Multi-agent review (redline)** | Agent evaluation / safety | Sophisticated multi-agent peer review | Standardized eval protocol; quantitative comparison vs. single-agent | High |
| **Coordination bus** | Fleet observability / distributed systems | Unique infrastructure | Public-safe demo; integration with standard telemetry | Low |
| **AGENTS.md / governance rules** | AI governance / policy | Comprehensive rule surface | Mapping to NIST AI RMF, ISO 42001, or similar frameworks | Medium |

---

## Category Coverage

| Frontier-Lab Category | Reuben Evidence | Gap | Planned Proof |
|---|---|---|---|
| **Kernel / inference** | Hardware available; Ollama running | No published benchmarks | Track 01 Experiment 1 |
| **Scaling-law literacy** | Systems thinking | No formal reconstruction | Track 02 Experiment 3 |
| **Agent evaluation** | Whether Book, review loops | No controlled experiment with metrics | Track 03 Experiment 2 |
| **Governance / reliability** | Receipts, rules, bus | Not framed in standard terms | Track 03 mapping + experiment |
| **Reproducibility** | Receipts, ADRs | No public example | Track 01–03 experiment writeups |

---

## Narrative Arc (Target)

By Phase 3, this portfolio should tell the story:

> "I operate across the LLM stack. Below the model, I benchmark and optimize inference on real hardware. Above the model, I design governed agent systems with measurable reliability. I think in systems, document decisions, and ship reproducible experiments."

This narrative is built from:

1. **Track 01:** "I can measure and improve inference performance."
2. **Track 02:** "I understand how models scale and can derive the laws myself."
3. **Track 03:** "I can evaluate and govern agent systems rigorously."
4. **Track 04:** "I can communicate all of this to a hiring manager."

---

## Quick Wins (Phase 1)

1. **Local Inference Baseline** — uses existing hardware; immediately measurable. `[COMPLETED: 5 models benchmarked]`
2. **Whether Governance Demo** — uses existing framework; needs public-safe framing. `[IN PROGRESS: pilot run complete, 3 tasks designed]`
3. **Scaling-Law Reconstruction** — educational; signals mathematical maturity.

---

## New High-Leverage Lanes (from deep-research findings)

The ChatGPT deep-research report (2026-06-17) surfaced a **new convergent opportunity**: **agentic kernel optimization**.

> "Agentic kernel optimization is moving from novelty to production and competition settings." — Claim C09

This combines:
- **Track 01** (inference benchmarking, kernel awareness)
- **Track 03** (governed agent workflows, evaluation harnesses)
- **Track 04** (public proof-of-work portfolio)

**Proposed new experiment (Phase 2):**
- **Exp-004: Agentic Kernel Benchmark Loop**
  - Use an LLM agent to generate a small CUDA/Metal kernel optimization
  - Evaluate it against a baseline using the local inference benchmark harness
  - Document the governance loop: generation → benchmarking → validation → receipt
  - This is externally legible (matches Meta KernelEvolve, MLSys FlashInfer contest, Humanity's Last Hackathon)

## New Phase 2B: Publishing + Infrastructure (2026-06-17 operator directive)

**Operator intent:** "Find all publishing surfaces where we can share our work. Plan fine-tuning + post-training + kernel + harness infrastructure as code repos we can show off."

This creates a new strategic axis: **external legibility at scale**.

### Publishing Surfaces (Tiered)

**Tier 1 — Code-First (highest signal):**
- GitHub public repos (`local-inference-bench`, `agent-governance-harness`, `tiny-jax-transformer`, `kernel-harness`, `post-training-toolkit`)
- Hugging Face (datasets, model cards, Spaces)
- Papers with Code (link implementations to methods)

**Tier 2 — Community (highest reach):**
- Hacker News "Show HN" (3 posts: inference, governance, scaling)
- Reddit (r/LocalLLaMA, r/MachineLearning, r/AutoGPT)
- Twitter/X threads (3 threads with data viz)
- LinkedIn (professional framing, tag recruiters)

**Tier 3 — Deep Content (highest longevity):**
- Technical blog (Substack series: 5 posts over 6 weeks)
- Kaggle Notebooks (interactive, SEO-friendly)
- arXiv preprints (2–3 short papers)

**Tier 4 — Competition (highest risk/reward):**
- MLSys 2026 FlashInfer contest
- Humanity's Last Hackathon (HF + OpenAI Codex)
- KernelBench (Meta)
- ICLR/NeurIPS workshops

### Infrastructure Repos

See `repo-architecture.md` for full design. Summary:

| Repo | Status | Purpose | Frontier-Lab Signal |
|---|---|---|---|
| `local-inference-bench` | Extract-ready | Reproducible LLM benchmarking | OpenAI TL Inference, Anthropic Performance |
| `agent-governance-harness` | Extract-ready | Controlled agent eval framework | DeepMind Research Engineer |
| `tiny-jax-transformer` | Extract-ready | JAX transformer + scaling laws | DeepMind Pretraining, OpenAI Research |
| `kernel-harness` | Phase 2B | Agentic kernel generation + benchmark | xAI Inference, Meta KernelEvolve, OpenAI AMD |
| `post-training-toolkit` | Phase 3 | LoRA, distillation, quantization | DeepMind Model Efficiency, Cohere Staff RE |

### Content Calendar (8-Week Sprint)

| Week | Action | Primary Surface |
|---|---|---|
| 0 | Polish repos, CI, READMEs | GitHub |
| 1 | Inference benchmark blog + HN | Blog, HN, Reddit, Twitter |
| 2 | Scaling law blog + HN | Blog, HN, Reddit, Twitter |
| 3 | Agent governance blog + HN | Blog, HN, Reddit, Twitter |
| 4 | arXiv preprints | arXiv, Papers with Code |
| 5 | Kaggle + HF live | Kaggle, HF, Twitter |
| 6 | Exp-004 kernel loop | Blog, GitHub |
| 7 | Competition entries | FlashInfer, KernelBench |
| 8 | Retrospective | Blog, all surfaces |

## Long Bets (Phase 2–3)

1. **Agentic kernel optimization with governed evaluation** — combines Tracks 01+03; highest strategic signal.
2. **Public repo suite with 500+ combined stars** — external validation of work quality.
3. **Pallas / Triton kernel** — requires learning new toolchain; high signal if completed.
4. **Multi-agent controlled study** — requires task design and statistical rigor; high signal.
5. **OSS contribution to vLLM / SGLang / inference stack** — directly legible to frontier labs per job postings.
6. **Competition placement** — top 50% in FlashInfer or KernelBench signals operational competence.
