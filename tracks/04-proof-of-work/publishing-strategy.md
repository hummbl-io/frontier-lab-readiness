# Publishing Strategy — Frontier Lab Readiness

**Status:** Draft  
**Date:** 2026-06-17  
**Goal:** Maximize external legibility of proof-of-work across all appropriate surfaces.

---

## Philosophy

> "Frontier-lab readiness is increasingly a hybrid of research taste and systems depth." — Feinberg

Our publishing strategy emphasizes **systems depth with reproducible artifacts**, not just prose. Every publication must include runnable code, raw data, or both.

---

## Tier 1: Code-First Surfaces (Highest Signal)

### 1. GitHub Organization: `hummbl-dev` → `frontier-lab-readiness`

**Current state:** Private repo on Gitea (Anvil).  
**Action:** Mirror to GitHub public repo.

| Sub-repo | Contents | Status |
|---|---|---|
| `local-inference-bench` | Ollama benchmarking harness + 5-model results | Ready to extract |
| `agent-governance-harness` | Synthetic coding tasks + governed/ungoverned experiment framework | Ready to extract |
| `tiny-jax-transformer` | JAX transformer from scratch + scaling law reconstruction | Ready to extract |
| `frontier-lab-readiness` (meta) | Monorepo with ADRs, sources, portfolio map, ROADMAP | Ready |

**GitHub-specific tactics:**
- GitHub Actions CI for each sub-repo (lint, type-check, test)
- `README.md` with badge wall (CI status, Python version, license)
- `CONTRIBUTING.md` (lowers barrier to entry, signals maturity)
- GitHub Releases with semantic versioning for harness tools
- Topics: `#llm-inference`, `#scaling-laws`, `#agent-governance`, `#jax`, `#flax`

### 2. Hugging Face

| Asset | Type | Contents |
|---|---|---|
| `hummbl/local-inference-baseline` | Dataset | Benchmark results as structured dataset |
| `hummbl/scaling-law-sweep` | Dataset | 25-run scaling sweep data |
| `hummbl/tiny-shakespeare-jax` | Space | Interactive training demo |

**Why HF:** Directly legible to frontier labs (Meta, Google, Mistral all monitor HF). Dataset cards signal scientific rigor.

### 3. Papers with Code

- Link each experiment to its implementation
- Create "paper" pages for: Exp-001 (inference baseline), Exp-003 (scaling laws)
- Add to trending lists for `#scaling-laws`, `#inference-optimization`

---

## Tier 2: Community Surfaces (High Reach)

### 4. Hacker News — "Show HN"

**Post 1:** "Show HN: I benchmarked 5 local LLMs on RTX 3080 Ti and found one is 2.2x faster"
- Angle: surprising performance disparity, open data, reproducible
- Timing: After GitHub repo is public and polished
- Follow-up: Answer questions, update repo with community feedback

**Post 2:** "Show HN: Governed vs. ungoverned AI coding agents — a controlled experiment"
- Angle: agent governance is timely (AI safety discourse)
- Include: pass rates, failure mode taxonomy, code diffs

**Post 3:** "Show HN: Reconstructing Chinchilla scaling laws on a CPU"
- Angle: educational, accessible, surprising result (alpha=0.37)
- Include: interactive plots, reproduction one-liner

### 5. Reddit

| Subreddit | Post Type | Timing |
|---|---|---|
| r/LocalLLaMA | Inference benchmark results | Week 1 |
| r/MachineLearning | Scaling law reconstruction | Week 2 |
| r/MLScaling | Chinchilla reproduction | Week 2 |
| r/AutoGPT | Agent governance experiment | Week 3 |
| r/Programming | "I trained an AI to write Python with a reviewer loop" | Week 3 |

**Tactic:** Post the HN Show HN links to Reddit for cross-pollination.

### 6. Twitter/X Threads

**Thread 1 — Inference Benchmark:**
- Hook: "One of these 5 local LLMs is 2.2x faster than the others. I benchmarked them all."
- Body: Results table, methodology, surprising finding
- CTA: "Full data + reproduction code: [GitHub link]"

**Thread 2 — Agent Governance:**
- Hook: "I ran a controlled experiment: does adding a reviewer agent improve code quality?"
- Body: 9/11 vs 9/11, but different failures. Governance shifts failure modes.
- CTA: Code + tasks are open source

**Thread 3 — Scaling Laws:**
- Hook: "I trained 25 tiny transformers on my CPU and reconstructed Chinchilla scaling laws."
- Body: alpha=0.37 plot, comparison to Kaplan/Chinchilla
- CTA: Notebook + data

### 7. LinkedIn

- Professional framing: "What I learned benchmarking local LLMs for frontier-lab readiness"
- Tag hiring managers at frontier labs (OpenAI, Anthropic, DeepMind recruiters)
- Cross-post from Twitter threads

---

## Tier 3: Deep Content (Highest Longevity)

### 8. Technical Blog — Substack or Ghost

**Series: "Frontier Lab Readiness"**

| Post | Title | Status | ETA |
|---|---|---|---|
| 1 | Benchmarking Local LLMs: A Reproducible Methodology | Draft from Exp-001 report | Week 1 |
| 2 | Governed vs. Ungoverned AI Agents: A Controlled Experiment | Draft from Exp-002 report | Week 2 |
| 3 | Reconstructing Chinchilla Scaling Laws on a Laptop | Draft from Exp-003 report | Week 3 |
| 4 | What Frontier Labs Actually Hire For (Evidence from Job Postings) | Based on deep-research report | Week 4 |
| 5 | Building an Agentic Kernel Optimization Loop | Exp-004 preview | Week 6 |

**Tactic:** Each blog post links to GitHub repo, includes runnable Colab/Kaggle notebook embed.

### 9. Kaggle Notebooks

- "Scaling Law Reconstruction in JAX" — interactive notebook with plots
- "Local LLM Benchmarking with Ollama" — notebook + dataset
- "Agent Governance Evaluation" — synthetic task + harness demo

**Why Kaggle:** Signals data science rigor, SEO-friendly, downloadable notebooks.

### 10. arXiv Preprint

**Paper 1:** "A Reproducible Local Inference Benchmark for Consumer GPUs"
- Sections: Methodology, Results, Failure Modes, Limitations
- Length: 4-6 pages
- Co-authors: None (solo work is fine)

**Paper 2:** "Governed vs. Ungoverned Agent Workflows: A Controlled Coding Study"
- Sections: Task Design, Protocol, Results, Implications
- Length: 4-6 pages

**Paper 3:** "Reconstructing Neural Language Model Scaling Laws at Small Scale"
- Sections: Background, Methodology, Results, Comparison to Literature
- Length: 6-8 pages

**Tactic:** arXiv + Papers with Code + GitHub = maximum academic signal.

---

## Tier 4: Competition & Event Surfaces (Highest Risk/Reward)

### 11. Competitions

| Competition | Deadline | Fit | Action |
|---|---|---|---|
| MLSys 2026 FlashInfer AI Kernel Generation Contest | TBD | **Perfect fit** — kernel optimization on Blackwell GPUs | Submit agentic kernel loop |
| Humanity's Last Hackathon (HF + OpenAI Codex) | Check dates | **Perfect fit** — Metal kernel optimization | Submit Mac Metal benchmark entry |
| KernelBench (Meta) | Ongoing | Strong fit — agentic kernel generation | Benchmark harness on KernelBench problems |
| ICLR/NeurIPS Workshop on Efficient ML | Check CFP | Strong fit — inference benchmarking paper | Submit workshop paper |

### 12. Conference Posters / Talks

| Venue | Topic | Status |
|---|---|---|
| Local ML meetup (Atlanta) | "Benchmarking Local LLMs" | Outreach needed |
| PyData / JupyterCon | "Scaling Laws in JAX" | CFP tracking |
| Papers we Love | "Chinchilla and Beyond" | Outreach needed |

---

## Content Calendar (8-Week Sprint)

| Week | Action | Primary Surface | Secondary |
|---|---|---|---|
| 0 | Polish repos, write READMEs, set up CI | GitHub | — |
| 1 | Publish inference benchmark blog + HN + Reddit + Twitter | Blog | HN, Reddit, Twitter |
| 2 | Publish scaling law blog + HN + Reddit + Twitter | Blog | HN, Reddit, Twitter |
| 3 | Publish agent governance blog + HN + Reddit + Twitter | Blog | HN, Reddit, Twitter |
| 4 | Submit arXiv preprint (inference + scaling laws) | arXiv | Papers with Code |
| 5 | Kaggle notebooks + HF datasets live | Kaggle, HF | Twitter |
| 6 | Exp-004 agentic kernel loop: blog + code | Blog | GitHub |
| 7 | Submit competition entries (FlashInfer, KernelBench) | Competitions | Twitter |
| 8 | Retrospective: "What worked, what didn't" | Blog | All surfaces |

---

## Metrics & Tracking

| Metric | Tool | Target |
|---|---|---|
| GitHub stars | GitHub API | 100 (month 1), 500 (month 3) |
| Blog subscribers | Substack analytics | 50 (month 1), 300 (month 3) |
| HN front page | Manual | 1 post |
| Twitter impressions | Twitter Analytics | 10K per thread |
| arXiv downloads | arXiv stats | 50 (month 1) |
| Competition placement | Manual | Top 50% |

---

## Risks & Mitigations

| Risk | Mitigation |
|---|---|
| "Too many repos, not enough depth" | Keep sub-repos focused; link from monorepo |
| "Self-promotion fatigue" | Space posts 1 week apart; lead with value, not credentials |
| "Negative HN reception" | Acknowledge limitations upfront; respond to critiques constructively |
| "No time to maintain" | Set up CI auto-checks; pin issues for community contributions |
| "Overclaiming" | Every post includes "Limitations" section; never claim frontier-scale results |

---

## Next Actions

1. [ ] Create public GitHub repo for `frontier-lab-readiness`
2. [ ] Extract sub-repos: `local-inference-bench`, `agent-governance-harness`, `tiny-jax-transformer`
3. [ ] Set up GitHub Actions CI for each sub-repo
4. [ ] Write `README.md` for each sub-repo with reproduction one-liner
5. [ ] Register HF account and upload datasets
6. [ ] Draft Blog Post 1 (inference benchmark)
7. [ ] Schedule HN Show HN for Week 1

## Receipt

- **Planned by:** devin
- **Approved by:** Reuben (operator)
- **Session:** 2026-06-17
