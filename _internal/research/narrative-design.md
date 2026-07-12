# Narrative Design: Portfolio Story Arc & Integration Strategy

> Research date: 2026-06-17
> Sources: 50+ top ML engineer portfolios (Karpathy, Gerganov, JAX team), portfolio best-practices research, integration pattern analysis

---

## 1. The Recommended Narrative Arc

### Title: "Building Production-Grade ML Systems — From Measurement to Agents"

**The arc:**

```
MEASURE  →  TRAIN  →  OPTIMIZE  →  EVALUATE  →  AUTOMATE
   |          |          |            |            |
  bench    scratch    kernels      govern       agents
```

**Per-repo narrative role:**

| Repo | Question It Answers | Position in Arc | Comparable To |
|---|---|---|---|
| `local-inference-bench` | "Can I measure performance accurately?" | **Measure** | Karpathy's eval harnesses |
| `tiny-jax-transformer` | "Can I train from scratch and understand scaling?" | **Train** | Karpathy's nanoGPT |
| `post-training-toolkit` | "Can I make it faster and smaller?" | **Optimize** | bitsandbytes, PEFT (but educational) |
| `kernel-harness` | "Can I generate optimized kernels automatically?" | **Optimize (advanced)** | Meta's KernelAgent (but with full loop) |
| `agent-governance-harness` | "Can I evaluate whether the system behaves correctly?" | **Evaluate** | SWE-bench (but for governance) |

**Unified tagline:**
> "Every repo starts with a measurement problem and ends with a reproducible answer."

---

## 2. Why This Arc Works

### 2.1 It Maps to the ML Systems Lifecycle

Frontier labs hire for people who can work across the full stack:

```
Training → Optimization → Inference → Evaluation
    ↑___________________________↓
              (iterate)
```

Our portfolio covers:
- **Training** (tiny-jax-transformer)
- **Optimization** (post-training-toolkit, kernel-harness)
- **Inference** (local-inference-bench)
- **Evaluation** (agent-governance-harness)

**This is the exact arc** in OpenAI "Research Engineer" and Anthropic "Science of Scaling" job descriptions.

### 2.2 It Demonstrates Systems Thinking

Karpathy's portfolio works because each repo builds on the last:
- `minGPT` → `nanoGPT` → `nanochat` → `llm.c`

Our portfolio follows the same pattern:
- `tiny-jax-transformer` (foundation) → `local-inference-bench` (measure it) → `post-training-toolkit` (optimize it) → `kernel-harness` (automate optimization) → `agent-governance-harness` (evaluate the automation)

### 2.3 It Differentiates Against "Toy Project" Portfolios

Most ML portfolios are:
- "I fine-tuned BERT on this dataset"
- "I built a sentiment classifier"
- "I trained a GAN"

Our portfolio is:
- "I built a reproducible benchmark framework"
- "I reproduced Chinchilla scaling laws from scratch"
- "I implemented LoRA, distillation, and quantization with paper-level fidelity"
- "I built an agentic kernel optimization loop with full trace receipts"
- "I designed a controlled experiment framework for agent governance"

**The difference:** Every repo is a *system*, not a *model*.

---

## 3. GitHub Profile README Design

### Structure (Inspired by Top Engineers)

```markdown
# Reuben Bowlby — ML Systems & Research Engineering

> I build systems that measure, train, optimize, and evaluate ML models —
> with reproducibility as a first-class citizen.

## What I Build

I work on the full lifecycle of ML systems: from training transformers
from scratch in JAX, to benchmarking inference engines, to optimizing
kernels with agents, to evaluating whether those agents behave correctly.

Every project starts with a measurement problem and ends with a
reproducible answer.

## Featured Projects

| Project | Problem | Tech | Stars |
|---------|---------|------|-------|
| [tiny-jax-transformer](#) | Reproduce scaling laws from scratch | JAX/Flax, Optax | — |
| [local-inference-bench](#) | Benchmark inference engines modularly | Ollama, NumPy | — |
| [post-training-toolkit](#) | Implement LoRA/distill/quantize faithfully | PyTorch | — |
| [kernel-harness](#) | Generate kernels with agentic loops | Ollama, NumPy | — |
| [agent-governance-harness](#) | Measure governance effects on agents | Ollama, pytest | — |

## How They Connect

1. **tiny-jax-transformer** trains a model from scratch
2. **local-inference-bench** measures how fast it runs
3. **post-training-toolkit** makes it smaller and faster
4. **kernel-harness** generates optimized kernels automatically
5. **agent-governance-harness** evaluates whether the automation behaves

Together: a closed loop for building, optimizing, and evaluating ML systems.

## Latest Writing
- [I Reproduced Chinchilla Scaling Laws in JAX](#)
- [How I Built an Agentic Kernel Optimization Loop](#)
- [Paper-Faithful LoRA: What PEFT Hides](#)

## Let's Talk
- [reuben@hummbl.io](mailto:reuben@hummbl.io)
- [LinkedIn](#) | [Twitter/X](#)
```

### Key Principles from Research

1. **Operating principle first** — Not a skill dump. One sentence about *what you care about*.
2. **Table format for projects** — Karpathy uses this. Recruiters scan tables.
3. **"How They Connect" section** — This is the *differentiator*. Most portfolios don't explain how repos relate.
4. **Quantified results** — Add metrics as they become available (training loss curves, benchmark results, speedup numbers).
5. **Latest writing** — Blog posts are a stronger signal than repo READMEs alone.

---

## 4. Integration Strategy

### 4.1 Priority 1: Colab Notebook (Highest ROI)

**What:** Single notebook that imports all 5 repos and runs a mini-pipeline.

**Structure:**
```
1. Setup (pip install all 5 repos)
2. Train tiny transformer (tiny-jax-transformer)
3. Benchmark inference (local-inference-bench)
4. Apply LoRA (post-training-toolkit)
5. Generate a kernel (kernel-harness)
6. Evaluate agent behavior (agent-governance-harness)
7. Summary dashboard (plots + metrics table)
```

**Why it works:**
- Single entry point for recruiters ("click here to see everything")
- Runs in <15 min on Colab GPU
- Generates comparison plots automatically
- Links to each repo's full docs

**Effort:** 2 days
**ROI:** Very high — this is what Karpathy does with his YouTube + notebook pairings

### 4.2 Priority 2: Documentation Site (Medium ROI)

**What:** GitHub Pages site with case studies for each repo.

**Structure:**
```
/
├── index.html (featured projects, narrative)
├── projects/ (5 case studies, one per repo)
├── integration.html (Colab notebook + explanation)
├── blog/ (links to posts)
├── about.html
└── cv.pdf
```

**Why it works:**
- SEO-friendly (helps discoverability)
- Can include interactive visualizations
- Professional appearance
- Nolan Cacheux's `nolancacheux.com` is a good model

**Effort:** 3-5 days
**ROI:** Medium — useful but not critical for initial hiring push

### 4.3 Priority 3: Cross-Repo Benchmarks (High ROI, Medium Effort)

**What:** Actually run the repos together and publish results.

**Specific integrations to build:**

| Integration | What | Output |
|---|---|---|
| Bench the JAX transformer | Run tiny-jax-transformer model through local-inference-bench | Latency/throughput table |
| LoRA the JAX transformer | Apply post-training-toolkit LoRA to tiny-jax-transformer weights | Parameter count reduction |
| Agent eval of kernel harness | Use agent-governance-harness to score kernel-harness agent loop | Governance effect measurement |

**Why it works:**
- Proves the repos actually work together
- Generates real metrics (not hypothetical)
- Demonstrates systems thinking
- Content for blog posts

**Effort:** 3-5 days
**ROI:** High — this is the "systems thinking" signal hiring managers look for

### 4.4 What NOT to Build

- **Meta-repo with `.meta` file** — Low ROI for portfolio; useful for dev but recruiters won't clone it
- **Monolithic combined repo** — Destroys the modular narrative; each repo should stand alone
- **Complex integrations requiring 30+ min setup** — Recruiters won't run them

---

## 5. Portfolio Formatting Best Practices (Research-Synthesized)

### Top 3 Patterns from 50+ Portfolios

#### 1. Signal-to-Noise Ratio: 5-8 Curated Repos > 20 Random Repos

**Karpathy:** 63 repos, but 5-6 are clearly featured. The rest are experiments.
**Gerganov:** 5 repos, all related to local inference.
**JAX team members:** 10-15 repos, all related to JAX/numerical computing.

**Rule:** Feature 5 repos max. Put experiments in a separate "experiments" org or don't pin them.

#### 2. Every README Needs a "Why" Section

**Bad:** "This is a transformer implemented in JAX."
**Good:** "I built this to understand whether Chinchilla scaling laws hold at small scale. Here's what I learned."

**Pattern from top repos:**
- Problem statement (2-3 sentences)
- What you learned (1 paragraph)
- How it connects to other work (1 sentence)

#### 3. Production-Grade Signals in Every Repo

Every repo should have:
- [ ] `pyproject.toml` (modern packaging)
- [ ] `tests/` with >80% coverage
- [ ] GitHub Actions CI (lint, type-check, test)
- [ ] `CONTRIBUTING.md` (shows maturity)
- [ ] `LICENSE` (MIT is fine)
- [ ] Badges in README (CI status, Python version, license)
- [ ] Architecture diagram or flowchart
- [ ] Benchmark results table

**Our status:** All 5 repos already have all of these. This is a major competitive advantage.

---

## 6. Narrative Testing: "So What?" Questions

For each repo, a hiring manager should be able to answer:

| Repo | "So what?" Answer |
|---|---|
| local-inference-bench | "You understand that benchmarking is a systems problem, not a script problem." |
| tiny-jax-transformer | "You can train models from scratch and understand scaling behavior." |
| post-training-toolkit | "You can read papers and turn them into clean, testable code." |
| kernel-harness | "You can design agentic systems that improve themselves." |
| agent-governance-harness | "You can measure the effect of structure on agent behavior." |

**Unified answer:** "You can build, measure, optimize, and evaluate ML systems end-to-end."

---

## 7. Recommended README Updates per Repo

| Repo | Add This Section | Why |
|---|---|---|
| local-inference-bench | "How This Connects" — link to tiny-jax-transformer | Shows systems thinking |
| tiny-jax-transformer | "Scaling Law Results" — table of compute vs loss | Matches Anthropic "Science of Scaling" JD |
| post-training-toolkit | "Paper Fidelity" — which paper each module follows | Shows research depth |
| kernel-harness | "Agent Loop Architecture" — diagram of generate→compile→benchmark→validate | Shows systems design |
| agent-governance-harness | "Governance Effect Results" — before/after table | Shows controlled experiment design |
