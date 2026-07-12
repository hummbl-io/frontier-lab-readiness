# ROADMAP — Frontier Lab Readiness

**Last updated:** 2026-06-17
**Status:** Phase 0 (Capture and Orientation)

---

## Phase 0 — Capture and Orientation

**Goal:** Establish the repo skeleton, ingest source material, and map the gap between current assets and frontier-lab proof standards.

**Target completion:** 2026-06-24

### Deliverables

- [x] Source notes for Vlad Feinberg written post and Peterman Pod episode
- [x] Repo structure (tracks, sources, decisions, receipts, agent handoffs)
- [x] Strategic README
- [x] Scope ADR (ADR-0001)
- [x] Portfolio map — current assets mapped to frontier-lab-readable categories
- [x] Skill gap map — what exists vs. what is missing
- [ ] First agent handoff with execution queue

### Phase 0 Verification

- [ ] No private credentials or data in any file
- [ ] Source notes separate claims from interpretation
- [ ] README is understandable to a hiring manager skimming in 60 seconds

---

## Phase 1 — Baseline Proof

**Goal:** Produce three externally visible artifacts that demonstrate the repo is active and standards are real.

**Target completion:** 2026-07-15

### Deliverables

1. **Local Inference Baseline Report** `[COMPLETE]`
   - Benchmark small/medium local models across Windows RTX 3080 Ti
   - Measures: tokens/sec, latency, memory utilization, setup complexity, failure modes
   - Output: reproducible benchmark report in `tracks/01-inference-kernels/experiments/`
   - **Status:** 5 of 5 target models benchmarked on Anvil RTX 3080 Ti. Key finding: Liquid LFM2.5 8B is 2.2x faster than mainstream 8B models. Nodezero cross-hardware benchmark pending.

2. **Agent Governance Experiment (Whether Book Public Demo)** `[PILOT COMPLETE]`
   - Controlled experiment showing that governed agent workflows reduce drift and improve auditability
   - Measures: task completion rate, unauthorized mutation attempts caught, receipt completeness, review failures detected
   - Output: experiment writeup in `tracks/03-agent-systems/experiments/`
   - **Status:** 3 synthetic coding tasks designed with test suites and reference implementations. Pilot run on Task 3 (word frequency) with llama3.1:8b. Key finding: governance catches edge cases but can introduce regressions. Full multi-run execution pending.

3. **Scaling-Law Reconstruction (Educational)** `[PLANNED]`
   - Reconstruct a small scaling-law exercise from public educational materials (JAX scaling book)
   - Measures: implementation correctness, plot reproduction, explanation quality, limitations acknowledged
   - Output: notebook + writeup in `tracks/02-scaling-laws/reconstructions/`

4. **[NEW] Source Ingestion — ChatGPT Deep-Research Report** `[COMPLETE]`
   - Ingested high-signal research report with frontier-lab job postings, technical primary sources, and agentic kernel evidence
   - Output: `sources/chatgpt-deep-research-2026-06-17.md`
   - Key findings: agentic kernel optimization is a new convergent lane; job postings corroborate inference/kernel focus; 12 structured claim candidates identified

### Phase 1 Verification

- [ ] Each artifact includes reproduction instructions
- [ ] Each artifact includes at least one quantitative metric
- [ ] Each artifact cites sources
- [ ] No overclaiming (e.g., "beats Flash Attention" without evidence)

---

## Phase 2 — Measurable Technical Depth

**Goal:** Move from baseline to depth. Show competence in at least one below-the-stack and one above-the-stack area.

**Target completion:** 2026-08-31

### Deliverables

1. **[NEW] Agentic Kernel Benchmark Loop** `[HIGH PRIORITY]`
   - Combine Track 01 (inference benchmarking) + Track 03 (governed agent workflows)
   - Use an LLM agent to generate a small kernel or inference optimization
   - Evaluate against baseline using the existing benchmark harness
   - Document governance loop: generation → benchmarking → validation → receipt
   - Rationale: Deep-research report identifies agentic kernel optimization as a convergent production trend (Meta KernelEvolve, MLSys FlashInfer contest, Humanity's Last Hackathon)
   - Output: code + benchmark report + governance receipt in `tracks/01-inference-kernels/experiments/`

2. **Kernel or Low-Level Inference Optimization Experiment**
   - Either: a Pallas/Triton kernel, a quantization experiment, or an inference-stack optimization
   - Measures: speedup vs. baseline, memory reduction, correctness verification
   - Output: code + benchmark report in `tracks/01-inference-kernels/experiments/`

3. **Scaling-Law Original Contribution**
   - Extend the Phase 1 reconstruction with a novel comparison (e.g., dense vs. MoE on local hardware, or a new efficiency metric)
   - Measures: statistical rigor, hardware constraints documented, limitations stated
   - Output: notebook + writeup in `tracks/02-scaling-laws/reconstructions/`

4. **Controlled Multi-Agent Experiment**
   - Rigorous evaluation of multi-agent vs. single-agent performance on a defined task
   - Measures: task accuracy, cost/latency, drift rate, receipt coverage, failure mode taxonomy
   - Output: experiment writeup in `tracks/03-agent-systems/experiments/`

5. **Benchmarking and Receipts Infrastructure**
   - Automate or template the receipt-generation process for experiments
   - Output: tooling in `receipts/` or `tracks/01-inference-kernels/`

### Phase 2 Verification

- [ ] At least one artifact demonstrates below-the-stack competence
- [ ] At least one artifact demonstrates above-the-stack competence
- [ ] All artifacts include explicit limitations sections
- [ ] Code is runnable by a third party with documented environment

---

## Phase 3 — Career Packaging

**Goal:** Convert technical proof into career-facing artifacts.

**Target completion:** 2026-09-30

### Deliverables

1. **Resume Bullets**
   - 3–5 bullets per track, written in standard research-engineering language
   - Stored in `tracks/04-proof-of-work/writeups/resume-bullets.md`

2. **GitHub Pinned Repo Strategy**
   - Decide which repos to pin and how this repo should be positioned
   - Document in `tracks/04-proof-of-work/writeups/github-strategy.md`

3. **Writing Portfolio**
   - 2–3 blog-post-length writeups suitable for public publication
   - Topics: benchmark findings, agent governance lessons, scaling-law reconstruction
   - Stored in `tracks/04-proof-of-work/writeups/`

4. **Role Targeting and Outreach Packet**
   - Target list: frontier labs, AI infra companies, agentic startups, research engineering teams
   - Outreach template: concise email + link to repo + one-line proof summary
   - Stored in `tracks/04-proof-of-work/writeups/outreach-packet.md`

### Phase 3 Verification

- [ ] Resume bullets are quantified where possible
- [ ] GitHub strategy is realistic given current repo state
- [ ] Writeups are understandable to a non-HUMMBL audience
- [ ] Outreach packet is concise and not self-aggrandizing

---

## Phase 2B — Publishing + Infrastructure (NEW)

**Goal:** Maximize external legibility of proof-of-work across all appropriate surfaces.

**Target completion:** Rolling (8-week sprint starting 2026-06-17)

### Deliverables

1. **Extract `local-inference-bench` repo** `[Week 0]`
   - Clean up benchmark.py into installable package
   - Add CI, README, CONTRIBUTING, LICENSE
   - Publish benchmark data as HF dataset

2. **Extract `agent-governance-harness` repo** `[Week 0]`
   - Modularize harness.py into proper package structure
   - Add CI, task registry, workflow abstractions
   - Publish pilot results

3. **Extract `tiny-jax-transformer` repo** `[Week 0]`
   - Modularize train_lm.py into proper package
   - Add notebooks, configs, scaling analysis module
   - Publish sweep data

4. **Blog Series Launch** `[Weeks 1–3]`
   - Post 1: Inference benchmark (Week 1)
   - Post 2: Scaling laws (Week 2)
   - Post 3: Agent governance (Week 3)
   - Cross-post to HN, Reddit, Twitter, LinkedIn

5. **arXiv Preprints** `[Week 4]`
   - Paper 1: Local inference benchmarking
   - Paper 2: Scaling law reconstruction

6. **Competition Entry Planning** `[Weeks 6–7]`
   - FlashInfer contest entry (Exp-004)
   - KernelBench evaluation

### Phase 2B Verification

- [ ] Each sub-repo has working CI and reproduction instructions
- [ ] Each blog post includes runnable code or data
- [ ] No overclaiming in any public material
- [ ] All repos have MIT license

---

## Decision Log

| Date | Decision | ADR | Status |
|---|---|---|---|
| 2026-06-17 | Scope and privacy constraints for this repo | ADR-0001 | Adopted |

---

## Risk Register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Overcommit to Phase 2 kernel work without CUDA/TPU background | Medium | High | Start with inference-stack and quantization, not raw CUDA kernels |
| Phase 1 experiments fail to produce measurable results | Medium | Medium | Choose conservative baselines; document failure modes as learning |
| Repo drifts into internal HUMMBL marketing | Low | Medium | ADR-0001 guardrail; periodic self-audit |
| Operator time constraints stall progress | High | Medium | Small weekly milestones; agent handoffs for parallel work |
| Publishing fatigue from too many surfaces | Medium | Medium | Space posts 1 week apart; reuse content across surfaces |
| Negative community reception on HN/Reddit | Medium | Medium | Lead with limitations; respond constructively to critiques |
| Repo maintenance burden after extraction | Medium | Medium | Set up CI auto-checks; document contribution guidelines |

---

## Next Actions (Immediate)

### This Session
- [x] Map all publishing surfaces
- [x] Design repo architecture for 5 public repos
- [x] Update portfolio map with Phase 2B strategy
- [x] Update ROADMAP with Phase 2B deliverables

### Next Session
- [ ] Extract `local-inference-bench` into standalone repo
- [ ] Write README with reproduction one-liner
- [ ] Set up GitHub Actions CI (lint, type-check, smoke test)
- [ ] Open GitHub repo (public) and push initial commit

### Week 0 (This Week)
- [ ] Extract all 3 Phase 1 repos (`local-inference-bench`, `agent-governance-harness`, `tiny-jax-transformer`)
- [ ] Register Hugging Face account
- [ ] Set up Substack or Ghost blog
- [ ] Draft Blog Post 1 (inference benchmark)

### Week 1
- [ ] Publish Blog Post 1
- [ ] Submit Show HN
- [ ] Cross-post to Reddit r/LocalLLaMA
- [ ] Twitter thread with results table

1. Complete Phase 0 handoff and self-audit.
2. Open PR for Phase 0 initialization.
3. Begin Phase 1 Experiment 1 (Local Inference Baseline) — hardware already available.
