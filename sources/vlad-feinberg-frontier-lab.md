# Source Note: How to Land a Frontier Lab Job

**Title:** How to Land a Frontier Lab Job
**Author / speaker:** Vladimir Feinberg (Google DeepMind pre-training lead / distinguished engineer)
**Date:** 10 May 2026
**URL:** https://vladfeinberg.com/2026/05/10/how-to-land-a-job-at-a-frontier-lab.html

---

## Primary Claims

1. **Frontier lab hiring is competitive.** The successful cohort combines intent, mathematical maturity, and grit. Many come from top-tier conference research, math/programming competitions, and existing lab connections.
2. **The most direct path in is demonstrating a specific skill the lab requires.** This does not require already being inside the lab; it requires working at the edges of where frontier labs operate.
3. **Two high-leverage edges exist:**
   - **Below the LLM stack:** kernel, inference, and runtime performance work.
   - **Above the LLM stack:** rigorous, controlled agentic-system experiments.
4. **Kernel work is the most direct path.** Every LLM project needs people who can make model changes practical to run. This includes device kernel development, inference-stack innovations, CPU optimizations, and R&D tooling.
5. **Agent work is newer and less mapped.** It requires rigorous controlled experiments assessing how single or multiple LLM agents behave—not simply using agents or writing prompts.
6. **Mathematical maturity is essential.** Difficult, proof-based coursework and sustained technical effort are the foundation.
7. **Reading and reconstructing highly cited LM papers is necessary.** Understanding the empirical theory of LLMs (scaling laws, pretraining, architecture) internalizes the concepts frontier researchers use daily.

---

## Technical Skill Recommendations

### Kernel / Below-the-Stack
- Actual device kernel development (CUDA/TPU)
- Inference stack innovations and CPU optimizations
- Tooling that facilitates R&D around the inference ecosystem
- Study: Flash Attention series (especially Flash Attention 4 for B200, CuTe DSL)
- Study: Quantization (LLM.int8(), QuiP/QuiP#/QTIP, AQLM)
- Study: SnapKV (KV cache bandwidth reduction)
- Study: ThunderKittens, DSL design for kernel correctness

### Agent / Above-the-Stack
- Rigorous controlled experiments on single or multi-agent LLM behavior
- Examples: autoresearch (Karpathy), AlphaEvolve, FunSearch
- Integration of LLM search in inner loops for algorithm development

### Foundational / Subject Matter
- JAX tutorials and idioms
- *Scaling Book* (jax-ml.github.io/scaling-book/) — read and do **every exercise**
- Pretraining lecture materials (Feinberg’s own Princeton lecture)
- Reiner-style roofline analysis (Dwarkesh Podcast with Reiner Pope)
- General LM history: highly cited papers through careful literature review

### Suggested Exercise
- Code a ~10M parameter transformer from scratch in JAX/Flax/Optax.
- Hard-code it to accept digits 0-9, space, +, =.
- Generate a dataset of simple up-to-3-digit addition; train on T4.
- Derive Chinchilla laws for this model; compare dense vs. MoE.
- Write a Pallas kernel that beats `jax.lax.ragged_dot` for `F > D` by fusing up/down projections.
- Find a setting with measurable forward-pass speedup and explain why.

---

## Career Strategy Recommendations

- **Do not try to “learn AI” generically.** Pick a high-value problem space and focus.
- **Work at the edges** (kernel or agent) because these expand the lab’s scope without requiring frontier compute for training.
- **Build a public GitHub repo** demonstrating something useful and widely adoptable.
- **Locally optimize every 6 months** by reflecting on what you want to accomplish and where you want to be.
- **Never turn up your nose at “menial” work.** If you found the right place to dig, keep digging.
- **College path is not the only path, but mathematical maturity is non-negotiable.** Proof-based classes, coding, and aggressive use of AI for what you already know how to do.

---

## Direct Relevance to Reuben

| Feinberg Recommendation | Reuben Asset / Gap |
|---|---|
| Kernel / inference work | RTX 3080 Ti + M4 Pro mesh available; no published benchmark suite yet |
| Agent systems research | Whether Book, multi-agent review loops, governance receipts; not yet framed as rigorous controlled experiments |
| Scaling-law literacy | HUMMBL/BaseN systems thinking; no formal scaling-law reconstruction yet |
| Public GitHub proof | Strong internal governance; needs public-safe, reproducible artifacts |
| Mathematical maturity | Philosophy/ops background; needs formal proof-based ML exercise completion |

---

## Open Questions

1. How much of the JAX/scaling-book exercise set is feasible on local RTX 3080 Ti vs. requiring Colab TPU/GPU?
2. Does Feinberg’s “agent work” category include governance/observability/reliability, or is it strictly algorithmic search (AlphaEvolve/FunSearch)?
3. What is the minimum viable benchmark suite that signals kernel/inference competence without requiring months of CUDA expertise?
4. Are there published agent-evaluation protocols that Reuben’s governance system could be mapped to for legitimacy?
5. Feinberg offers a direct hiring channel (email + video proof of exercises). Should Reuben pursue this as a Phase 3 milestone?

---

## Source Links

- Primary post: https://vladfeinberg.com/2026/05/10/how-to-land-a-job-at-a-frontier-lab.html
- Pretraining lecture (2025): https://vladfeinberg.com/2025/04/24/gemini-flash-pretraining.html
- **Princeton slide deck (Apr 2025):** High-value structured source; confirms kernels, quantization, distillation, serving-friendly design as frontier directions
- **Distillation Walkthrough (Feb 2024):** https://vladfeinberg.com/2024/02/04/distillation-walkthrough.html
- JAX tutorials: https://docs.jax.dev/en/latest/notebooks/thinking_in_jax.html
- Scaling Book: https://jax-ml.github.io/scaling-book/
- Dwarkesh / Reiner Pope: https://www.dwarkesh.com/p/reiner-pope
- ThunderKittens: https://arxiv.org/abs/2410.20399
- Flash Attention 4: https://arxiv.org/abs/2603.05451
- CuTe DSL: https://docs.nvidia.com/cutlass/latest/media/docs/pythonDSL/cute_dsl.html
- LLM.int8(): https://arxiv.org/abs/2208.07339
- QuiP: https://arxiv.org/abs/2307.13304
- QuiP#: https://arxiv.org/abs/2402.04396
- QTIP: https://arxiv.org/abs/2406.11235
- AQLM: https://arxiv.org/abs/2401.06118
- SnapKV: https://arxiv.org/abs/2404.14469
- Barbarians at the Gate: https://arxiv.org/abs/2510.06189
- autoresearch: https://github.com/karpathy/autoresearch
- AlphaEvolve: https://arxiv.org/abs/2506.13131
- FunSearch: https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/

## Additional Sources (from ChatGPT deep-research report, 2026-06-17)

**Agentic kernel / proof-of-work:**
- Meta KernelEvolve: Agentic kernel optimization in production (60% GPU improvement)
- Humanity's Last Hackathon: OpenAI Codex optimizing Metal kernels for local inference
- KForge: LLM-driven cross-platform kernel generation (2.12% over TensorRT-LLM on B200)
- MLSys 2026 FlashInfer contest: CUDA kernel generation contest (hand or AI agent)
- Metal-Sci: Apple Silicon Metal benchmark for evolutionary LLM kernel search

**Technical primary sources:**
- vLLM / PagedAttention: https://arxiv.org/abs/2309.06180
- SGLang: https://arxiv.org/abs/2312.07104
- TensorRT-LLM docs: https://github.com/NVIDIA/TensorRT-LLM
- Pallas (JAX kernel language): https://docs.jax.dev/en/latest/pallas/index.html
- GPTQ: https://arxiv.org/abs/2210.17323
- SmoothQuant: https://arxiv.org/abs/2211.10438
- AWQ: https://arxiv.org/abs/2306.00978
- Beyond Chinchilla-Optimal (Sardana et al. 2024): Inference-aware scaling laws
- MegaBlocks / MegaScale-Infer: MoE training and serving
- Unified Scaling Laws for Routed Models (Clark et al. 2022): MoE scaling

**Job-market corroboration (2026-06-17):**
- OpenAI TL Research Inference, AMD GPU Enablement, Model Inference
- Anthropic Performance Engineer (Inference Systems, GPU)
- Google DeepMind Research Engineer (Pretraining)
- xAI MTS – Inference, MTS – Reasoning
- Mistral Research Engineer, OSS ML Engineer
- Cohere Lead MTS Inference Infrastructure, Staff RE Model Efficiency
- NVIDIA Principal SE TensorRT-LLM, SE LLM Performance (new grad)
