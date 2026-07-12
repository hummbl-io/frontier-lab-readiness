# Repo Architecture — Public Proof-of-Work Infrastructure

**Status:** Design  
**Date:** 2026-06-17  
**Goal:** Transform experiments into externally legible, maintainable open-source repos.

---

## Principles

1. **One repo, one purpose.** No monorepo bloat. Each repo solves one problem well.
2. **Reproduction is the README.** `git clone && pip install && python run.py` must work.
3. **CI or it doesn't exist.** GitHub Actions runs tests on every push.
4. **No overclaiming.** Every repo states its limitations prominently.
5. **Hardware-agnostic where possible.** Code should run on CPU, GPU, or Mac Metal with minimal changes.

---

## Repo 1: `local-inference-bench`

**Purpose:** Reproducible local LLM benchmarking across inference stacks.

### Directory Structure

```
local-inference-bench/
├── .github/
│   └── workflows/
│       └── ci.yml          # Lint + type-check + smoke test
├── local_inference_bench/
│   ├── __init__.py
│   ├── benchmark.py        # Core benchmark engine
│   ├── backends/
│   │   ├── __init__.py
│   │   ├── ollama.py       # Ollama backend
│   │   ├── vllm.py         # vLLM backend (planned)
│   │   └── llama_cpp.py    # llama.cpp backend (planned)
│   ├── metrics.py          # TTFT, throughput, memory, accuracy
│   └── reporters.py        # JSON, Markdown, HTML output
├── configs/
│   ├── models.yaml         # Model registry (name, quant, url)
│   └── prompts/
│       └── default.txt     # Default benchmark prompt
├── results/
│   └── README.md           # Links to published results
├── tests/
│   ├── test_benchmark.py
│   └── test_backends.py
├── README.md
├── CONTRIBUTING.md
├── LICENSE (MIT)
├── pyproject.toml
└── Makefile
```

### Key Design Decisions

- **Backend abstraction:** Each inference stack implements `Backend.run(prompt, max_tokens, temperature)`
- **Pluggable models:** `models.yaml` registry; community can add new models via PR
- **Deterministic:** Fixed seeds, fixed prompts, temperature=0.0
- **Metrics:** tokens/sec, TTFT, memory (peak/average), GPU utilization

### Showcase Value

> "This is how I benchmarked 5 local LLMs and discovered LFM2.5 is 2.2x faster."

- Directly answers: "Can you measure systems performance?"
- Maps to job postings: OpenAI "TL, Research Inference"; Anthropic "Performance Engineer"

---

## Repo 2: `agent-governance-harness`

**Purpose:** Controlled evaluation of governed (multi-role) vs. ungoverned (single-shot) agent workflows.

### Directory Structure

```
agent-governance-harness/
├── .github/
│   └── workflows/
│       └── ci.yml
├── agent_governance_harness/
│   ├── __init__.py
│   ├── harness.py            # Main experiment orchestrator
│   ├── workflows/
│   │   ├── __init__.py
│   │   ├── ungoverned.py     # Single-shot generation
│   │   ├── governed.py       # Architect → Implementer → Reviewer
│   │   └── variants.py       # Ablations (no reviewer, no architect, etc.)
│   ├── tasks/
│   │   ├── __init__.py
│   │   ├── task.py           # Task base class
│   │   ├── email_validator/  # Task 1
│   │   ├── config_parser/    # Task 2
│   │   └── word_counter/     # Task 3
│   ├── evaluators/
│   │   ├── __init__.py
│   │   ├── pytest_eval.py    # Run pytest, parse results
│   │   └── diff_eval.py      # Code diff metrics
│   ├── models/
│   │   ├── __init__.py
│   │   └── ollama.py         # Ollama chat API wrapper
│   └── reporters.py
├── tasks/
│   ├── task_01_email_validator/
│   │   ├── spec.md
│   │   ├── tests.py
│   │   └── reference.py
│   └── ... (more tasks)
├── configs/
│   └── experiments.yaml      # Experiment definitions
├── results/
│   └── README.md
├── tests/
├── README.md
├── CONTRIBUTING.md
├── LICENSE (MIT)
├── pyproject.toml
└── Makefile
```

### Key Design Decisions

- **Task interface:** Each task = `spec.md` + `tests.py` + optional `reference.py`
- **Workflow interface:** Each workflow = `run(task, model, n_runs)` → `Result`
- **Evaluator interface:** Each evaluator = `score(solution, task)` → `Score`
- **Deterministic:** Fixed seeds, fixed prompts, temperature sweeps optional
- **Reproducible receipts:** Every run produces a JSON receipt with full trace

### Showcase Value

> "This is how I proved that governance catches edge cases but can introduce regressions."

- Directly answers: "Can you design controlled experiments?"
- Maps to job postings: Google DeepMind "Research Engineer"; Anthropic "Science of Scaling"

---

## Repo 3: `tiny-jax-transformer`

**Purpose:** Educational transformer from scratch + scaling law reconstruction.

### Directory Structure

```
tiny-jax-transformer/
├── .github/
│   └── workflows/
│       └── ci.yml
├── tiny_jax_transformer/
│   ├── __init__.py
│   ├── model.py              # Transformer LM in Flax
│   ├── data.py               # Dataset loaders (TinyShakespeare, etc.)
│   ├── train.py              # Training loop
│   ├── scaling.py            # Scaling sweep + power-law fitting
│   └── viz.py                # Plotting utilities
├── configs/
│   ├── model_200K.yaml
│   ├── model_1M.yaml
│   ├── model_3M.yaml
│   ├── model_6M.yaml
│   └── model_10M.yaml
├── notebooks/
│   ├── 01_train_single.ipynb
│   ├── 02_scaling_sweep.ipynb
│   └── 03_chinchilla_comparison.ipynb
├── data/
│   └── .gitignore            # Datasets downloaded at runtime
├── results/
│   └── README.md
├── tests/
│   ├── test_model.py
│   └── test_scaling.py
├── README.md
├── CONTRIBUTING.md
├── LICENSE (MIT)
├── pyproject.toml
└── Makefile
```

### Key Design Decisions

- **JAX/Flax/Optax only:** No PyTorch (signals JAX fluency, which frontier labs prefer)
- **Notebook-first:** Educational; every experiment has a corresponding notebook
- **Configs as YAML:** Easy to add new model sizes
- **Scaling module:** Standalone power-law fitting with scipy

### Showcase Value

> "This is how I trained 25 tiny transformers and reconstructed Chinchilla scaling laws."

- Directly answers: "Can you implement transformers from scratch?"
- Maps to job postings: Google DeepMind "Pretraining"; OpenAI "Research Engineer"

---

## Repo 4: `kernel-harness` (Phase 2B)

**Purpose:** Agentic kernel generation + benchmarking loop.

### Directory Structure

```
kernel-harness/
├── .github/
│   └── workflows/
│       └── ci.yml
├── kernel_harness/
│   ├── __init__.py
│   ├── agent_loop.py         # LLM agent → kernel generation
│   ├── compilers/
│   │   ├── __init__.py
│   │   ├── cuda.py           # NVCC compilation
│   │   ├── triton.py         # Triton JIT
│   │   └── metal.py          # Metal compilation (planned)
│   ├── benchmarks/
│   │   ├── __init__.py
│   │   ├── matmul.py         # Matrix multiplication baseline
│   │   ├── attention.py      # Attention kernel baseline (planned)
│   │   └── custom.py         # User-defined benchmark
│   ├── validators/
│   │   ├── __init__.py
│   │   ├── numerical.py      # Correctness checks
│   │   └── performance.py    # Speedup vs. baseline
│   ├── governance.py         # Receipt generation, bus logging
│   └── reporters.py
├── benchmarks/
│   └── kernelbench/            # KernelBench problem imports
├── configs/
│   └── agent.yaml            # LLM agent config (model, temperature, max iterations)
├── results/
│   └── README.md
├── tests/
├── README.md
├── CONTRIBUTING.md
├── LICENSE (MIT)
├── pyproject.toml
└── Makefile
```

### Key Design Decisions

- **Agent loop:** `generate(kernel_spec) → compile() → benchmark() → validate() → receipt`
- **Governance:** Every generated kernel is logged with full trace (prompt, code, benchmark result)
- **Backend abstraction:** CUDA, Triton, Metal via common interface
- **Competition-ready:** Output format matches KernelBench, FlashInfer contest requirements

### Showcase Value

> "This is how I used an LLM agent to generate, compile, benchmark, and validate GPU kernels."

- Directly answers: "Can you work at the intersection of AI and systems?"
- Maps to job postings: xAI "Inference"; Meta "KernelEvolve"; OpenAI "AMD GPU Enablement"

---

## Repo 5: `post-training-toolkit` (Phase 3)

**Purpose:** Fine-tuning + distillation + quantization experiments on local hardware.

### Directory Structure

```
post-training-toolkit/
├── .github/
│   └── workflows/
│       └── ci.yml
├── post_training/
│   ├── __init__.py
│   ├── fine_tune.py          # LoRA / QLoRA fine-tuning
│   ├── distill.py            # Knowledge distillation
│   ├── quantize.py           # GPTQ / AWQ / GGUF quantization
│   ├── evaluate.py           # Perplexity + downstream task eval
│   └── reporters.py
├── configs/
│   ├── lora_qlora.yaml
│   ├── distillation.yaml
│   └── quantization.yaml
├── examples/
│   ├── fine_tune_tinyshakespeare.py
│   ├── distill_student.py
│   └── quantize_to_gguf.py
├── tests/
├── README.md
├── CONTRIBUTING.md
├── LICENSE (MIT)
├── pyproject.toml
└── Makefile
```

### Key Design Decisions

- **PEFT-focused:** LoRA/QLoRA for consumer GPU (12GB VRAM)
- **Distillation:** Teacher → student with softened labels (Feinberg's variance-reduction thesis)
- **Quantization:** GPTQ, AWQ, GGUF with quality/perf tradeoff analysis
- **Evaluation:** Perplexity + downstream tasks (arithmetic, summarization)

### Showcase Value

> "This is how I fine-tuned, distilled, and quantized models on consumer hardware."

- Directly answers: "Can you do post-training optimization?"
- Maps to job postings: Google DeepMind "Model Efficiency"; Cohere "Staff RE, Model Efficiency"

---

## Cross-Cutting Concerns

### Python Packaging

```toml
# pyproject.toml template
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "local-inference-bench"
dynamic = ["version"]
description = "Reproducible local LLM benchmarking"
readme = "README.md"
license = {text = "MIT"}
requires-python = ">=3.10"
dependencies = [
    "requests>=2.31",
    "pyyaml>=6.0",
]

[project.optional-dependencies]
dev = ["pytest>=8.0", "ruff>=0.4", "mypy>=1.8"]

[project.urls]
Homepage = "https://github.com/hummbl-dev/local-inference-bench"
Issues = "https://github.com/hummbl-dev/local-inference-bench/issues"
```

### CI Template

```yaml
# .github/workflows/ci.yml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ['3.10', '3.11', '3.12']
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - run: pip install -e ".[dev]"
      - run: ruff check .
      - run: ruff format --check .
      - run: mypy src/
      - run: pytest -v
```

### Makefile Template

```makefile
.PHONY: install test lint format clean

install:
	pip install -e ".[dev]"

test:
	pytest -v

lint:
	ruff check .
	mypy src/

format:
	ruff format .

clean:
	rm -rf build/ dist/ *.egg-info .pytest_cache .mypy_cache
```

---

## Migration Plan (from current repo)

| Current Path | Target Repo | Action |
|---|---|---|
| `tracks/01-inference-kernels/experiments/benchmark.py` | `local-inference-bench/` | Extract + generalize |
| `tracks/01-inference-kernels/experiments/2026-06-17-local-inference-baseline/` | `local-inference-bench/results/` | Copy as example output |
| `tracks/03-agent-systems/experiments/2026-06-17-agent-governance-evaluation/harness.py` | `agent-governance-harness/` | Extract + generalize |
| `tracks/03-agent-systems/experiments/2026-06-17-agent-governance-evaluation/tasks/` | `agent-governance-harness/tasks/` | Copy |
| `tracks/02-scaling-laws/reconstructions/2026-06-17-scaling-law-reconstruction/train_lm.py` | `tiny-jax-transformer/` | Extract + modularize |
| `tracks/02-scaling-laws/reconstructions/2026-06-17-scaling-law-reconstruction/analyze_scaling.py` | `tiny-jax-transformer/` | Extract |
| `decisions/ADR-0001-frontier-readiness-scope.md` | `frontier-lab-readiness/decisions/` | Keep in meta-repo |
| `sources/` | `frontier-lab-readiness/sources/` | Keep in meta-repo |
| `ROADMAP.md` | `frontier-lab-readiness/` | Keep in meta-repo |

---

## Showcase Narrative

When a hiring manager visits your GitHub, they should see:

1. **`local-inference-bench`** — "This person can measure systems performance."
2. **`agent-governance-harness`** — "This person can design controlled experiments."
3. **`tiny-jax-transformer`** — "This person can implement models from scratch in JAX."
4. **`kernel-harness`** — "This person works at the AI/systems boundary."
5. **`post-training-toolkit`** — "This person can optimize models for deployment."

Together: **"This person has research taste and systems depth."**

---

## Receipt

- **Planned by:** devin
- **Approved by:** Reuben (operator)
- **Session:** 2026-06-17
