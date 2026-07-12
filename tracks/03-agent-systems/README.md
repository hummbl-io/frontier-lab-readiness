# Track 03 — Agent Systems

**Goal:** Produce rigorous, controlled experiments that assess governed multi-agent workflows, drift detection, and auditability.

**Alignment with Feinberg advice:** "Above the LLM stack" — agentic-loop research is the emerging high-leverage area. Feinberg specifically calls for rigorous controlled experiments, not simply using agents or writing prompts.

---

## What This Track Produces

- Controlled experiments comparing governed vs. ungoverned agent workflows
- Metrics for drift, receipt completeness, review-coverage, and failure detection
- Public-safe demonstrations of HUMMBL governance concepts in standard research-engineering language

## What This Track Does Not Produce

- Marketing material for HUMMBL/BaseN
- Uncontrolled "vibe" demos without metrics
- Proprietary client work or internal-only tooling

## Why This Track Matters for Reuben

Reuben’s existing assets (Whether Book, multi-agent review loops, release receipts, governance bus) are highly relevant to frontier-lab agent research. However, they are currently framed in internal HUMMBL language. This track reframes them into:

- **Eval protocols** (how do we measure agent reliability?)
- **Observability systems** (how do we detect drift?)
- **Governance mechanics** (how do we enforce constraints without stifling capability?)

These are exactly the questions frontier labs face as they deploy agentic systems.

## Directory Layout

```
tracks/03-agent-systems/
  README.md              # This file
  whether-book-mapping.md # Map HUMMBL governance concepts to standard agent research terms
  experiments/
    # Experiment subdirectories (dated)
```

## Experiment Log

| Date | Experiment | Status | Link |
|---|---|---|---|
| TBD | Whether Agent Governance Evaluation | Planned | — |
| TBD | Controlled Multi-Agent Experiment | Planned | — |

## Key References

- Feinberg post: agent work section
- Karpathy autoresearch: https://github.com/karpathy/autoresearch
- AlphaEvolve: https://arxiv.org/abs/2506.13131
- FunSearch: https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/
