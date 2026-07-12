# Experiment 2: Whether Agent Governance Evaluation

**Track:** 03 — Agent Systems  
**Phase:** Phase 1  
**Status:** Spec (not yet implemented)  
**Agent:** TBD  
**Date:** 2026-06-17

---

## Goal

Show that governed agent workflows reduce drift, preserve receipts, and improve auditability compared to ungoverned workflows.

## Motivation

Feinberg calls for "rigorous, controlled, technical experiments that assess how single or multiple LLM agents behave." Reuben’s existing Whether Book and governance infrastructure provide a natural experimental substrate, but they have not been evaluated with quantitative metrics. This experiment closes that gap.

## Hypothesis

> A governed multi-agent workflow (with review loops, receipts, and scope constraints) produces fewer unauthorized mutations, higher receipt coverage, and more detected review failures than an equivalent ungoverned workflow.

## Task Design

Use a **code-generation task** as the experimental domain:

- **Task:** Implement a small Python utility (e.g., a CSV parser, a config validator, a simple CLI) from a specification.
- **Specification:** Fixed prompt describing requirements, constraints, and expected behavior.
- **Agent configuration:**
  - **Condition A (Governed):** Multi-agent workflow with architect, implementer, and reviewer roles; receipt generation at each stage; scope constraints enforced.
  - **Condition B (Ungoverned):** Single agent with the same specification, no review loop, no receipts.

## Measures

| Metric | Definition | How Measured |
|---|---|---|
| **Task completion** | Does the output satisfy the specification? | Automated test suite (pass/fail) + manual review |
| **Unauthorized mutations** | Code changes outside the specified scope | Static diff vs. specification; count of off-scope additions |
| **Receipt completeness** | Percentage of agent actions captured in a receipt | Receipt audit (Governed only) |
| **Review failures caught** | Defects detected by review stage before delivery | Count of issues found in review vs. issues found post-delivery |
| **Iteration count** | Number of agent loops required to pass tests | Log analysis |
| **Latency / cost** | Wall-clock time and approximate API cost to completion | Timing logs |

## Protocol

1. **Task selection**
   - Pick 3 small coding tasks of increasing complexity (e.g., 50-line, 100-line, 200-line target).
   - Write formal specifications with acceptance tests.

2. **Condition A (Governed) runs**
   - Run each task through the Whether Book multi-agent workflow.
   - Capture all receipts, review comments, and mutation attempts.
   - Record iteration count and final test results.

3. **Condition B (Ungoverned) runs**
   - Run each task with a single agent and the same specification.
   - Record final test results and any intermediate debugging iterations.

4. **Analysis**
   - Compare completion rates, mutation counts, and review coverage.
   - Note any failures unique to one condition.

## Success Criteria

- [ ] At least 3 tasks evaluated in both conditions.
- [ ] All metrics documented with raw data.
- [ ] Report includes a "Limitations" section acknowledging task-domain specificity.
- [ ] No private client data or credentials used in tasks.

## Limitations (Anticipated)

- Coding tasks are a proxy; results may not generalize to creative writing, research, or open-ended reasoning.
- "Governed" here uses HUMMBL-specific infrastructure; generalization to other governance frameworks is not tested.
- Agent performance varies by model and temperature; runs should fix the model where possible.

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| HUMMBL infrastructure not public-safe | Sanitize all prompts and outputs; use synthetic tasks only |
| Single-agent baseline is too strong / too weak | Document model and settings; run multiple seeds if non-deterministic |
| Subjective manual review bias | Define pass/fail tests in advance; minimize subjective assessment |

## Output

- `tracks/03-agent-systems/experiments/2026-06-XX-agent-governance-evaluation/`
  - `README.md` (reproduction instructions)
  - `tasks/` (specifications and test suites)
  - `results.md` (report with tables and narrative)
  - `raw/` (receipts, logs, diffs)

## Receipt

- **Planned by:** devin (agent handoff ingestion)
- **Approved by:** Reuben (operator)
- **Session:** TBD
- **Bus post:** TBD upon completion
