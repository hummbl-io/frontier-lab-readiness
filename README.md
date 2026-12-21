# Frontier Lab Readiness

A governed proof-of-work portfolio for AI research engineering, inference systems, agent runtime governance, and scaling-law literacy.

---

## Why This Repo Exists

This repository translates career strategy from frontier-lab practitioners (notably Vlad Feinberg, Google DeepMind pre-training lead) into a concrete, measurable, and externally legible proof-of-work system. It is not a learning log. It is a production surface for artifacts that demonstrate competence across the LLM stack—from kernels to agent fleets.

The goal is to make a stranger think:

> "This person can build, measure, govern, and explain AI systems."

Not:

> "This person has a private symbolic framework I don't understand."

---

## What It Is

- **A public-safe portfolio surface.** All code, writeups, and benchmarks are designed for external review.
- **A four-track research engineering program.**
  1. Inference kernels and runtime performance
  2. Scaling laws and pretraining literacy
  3. Agent systems and governance
  4. Proof-of-work packaging and career artifacts
- **A receipt-driven project.** Every experiment includes metrics, reproduction instructions, and a decision or learning record.
- **Model-agnostic.** Where possible, artifacts avoid tying to a single model provider or API.

---

## What It Is Not

- A guarantee of frontier-lab employment.
- A place for private credentials, client data, or sensitive internal repositories.
- A generic "learn AI" curriculum.
- A marketing site for HUMMBL (the HUMMBL/BaseN framework is used as an operating system, not as the public-facing brand).

---

## Target Audiences

| Audience | What They Should Find Here |
|---|---|
| **Hiring managers at frontier labs** | Reproducible benchmarks, controlled experiments, and clear writeups |
| **AI infra companies / research engineering teams** | Evidence of systems thinking, performance work, and agent governance |
| **Agentic AI startups** | Proof of governed multi-agent workflows and observability |
| **Peer reviewers / collaborators** | Receipts, ADRs, and auditable methodology |
| **Reuben (operator)** | A structured path from current assets to externally legible proof |

---

## Tracks

| Track | Directory | Focus |
|---|---|---|
| 01 — Inference Kernels | [`tracks/01-inference-kernels/`](tracks/01-inference-kernels/) | Local benchmark suite, runtime performance, kernel awareness |
| 02 — Scaling Laws | [`tracks/02-scaling-laws/`](tracks/02-scaling-laws/) | Scaling-law reconstructions, Chinchilla derivations, dense vs. MoE |
| 03 — Agent Systems | [`tracks/03-agent-systems/`](tracks/03-agent-systems/) | Governed agent workflows, multi-agent evaluation, drift detection |
| 04 — Proof of Work | [`tracks/04-proof-of-work/`](tracks/04-proof-of-work/) | Portfolio mapping, resume bullets, writeups, outreach materials |

---

## Proof Standards

Every track artifact must satisfy:

1. **Reproducible.** Someone else can run it with documented hardware/software constraints.
2. **Measured.** It includes at least one quantitative metric (latency, accuracy, throughput, drift rate, etc.).
3. **Attributable.** External claims cite sources; internal claims cite ADRs or bus receipts.
4. **Public-safe.** No secrets, private repos, or client data.

---

## Receipt Standards

- Major experiments receive an ADR in [`decisions/`](decisions/).
- Agent-generated work is auditable (tool calls, session references, bus posts where applicable).
- Source notes separate **claim**, **interpretation**, and **action**.

---

## Non-Goals

- Do not compete with frontier labs on training cost or scale. This is an edge-work portfolio.
- Do not publish unreproducible AI demos. Every artifact must have a benchmark or evaluation protocol.
- Do not use this repo for live production secrets or operator-only infrastructure.

---

## Quick Start

1. Read [`docs/architecture/ROADMAP.md`](docs/architecture/ROADMAP.md) for the phased plan.
2. Read [`decisions/ADR-0001-frontier-readiness-scope.md`](decisions/ADR-0001-frontier-readiness-scope.md) for governance constraints.
3. Pick a track and open its `README.md`.

## Check a snapshot before sharing

Stage the files you intend to publish, then run these commands at the repository
root with Git 2.43+ and Python 3.12.

```sh
python -I scripts/check_public_tree.py
python -I -m unittest discover -s tests -v
```

The [snapshot check](scripts/check_public_tree.py) reads the full Git index.
It flags common credential patterns and merge conflict markers without logging
matches or filenames. Files over 1 MiB produce a warning. Exit code 1 means a
pattern matched and 2 means the check could not finish.

Review the staged changes locally for sensitive paths, personal information,
unpublished material and other secrets. A clean result covers only the listed
patterns. The checks do not run experiments or validate their conclusions.

---

## License

Apache-2.0. See [LICENSE](LICENSE).
