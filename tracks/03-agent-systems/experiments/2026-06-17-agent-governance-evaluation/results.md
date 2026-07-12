# Agent Governance Evaluation Report

**Experiment:** Exp-002 — Agent Governance Evaluation  
**Date:** 2026-06-17  
**Hardware:** Anvil — Windows 11, RTX 3080 Ti  
**Software:** Ollama 0.30.8, llama3.1:8b  
**Agent:** devin  
**Status:** Single-run pilot (3 tasks designed, 1 task executed as pilot)

---

## Methodology

- **Task:** Task 3 (Word Frequency Counter) — simplest of the three designed tasks.
- **Model:** llama3.1:8b via Ollama chat API.
- **Conditions:**
  - **Ungoverned:** Single-shot code generation from specification.
  - **Governed:** Architect (plan) → Implementer (code) → Reviewer (tests + feedback loop, max 4 iterations).
- **Evaluation:** pytest test suite with 11 tests.

## Results

| Condition | Tests Passed | Failures |
|---|---|---|
| Ungoverned | **9/11** | `test_top_n_negative` (didn't handle `top_n <= 0`), `test_none_input` (didn't raise `TypeError`) |
| Governed | **9/11** | `test_basic` (sorting bug), `test_numbers_counted` (regex regression) |

## Observations

1. **Governance caught explicit edge cases.** The reviewer identified and fixed:
   - `top_n <= 0` handling
   - `None` input type checking

2. **Governance introduced a subtle regression.** The feedback loop caused the implementer to change the regex from `[A-Za-z0-9]+` to `[A-Za-z]+`, breaking numeric word counting. Additionally, a sorting logic change (`most_common(top_n)` before `sorted()`) caused tie-breaking to depend on insertion order rather than alphabetical order.

3. **Both conditions achieved the same pass rate (9/11)** but failed different tests. This suggests governance shifts failure modes rather than eliminating them entirely.

4. **Task difficulty was calibrated correctly.** A simpler task (word frequency) was solvable by an 8B model, while a more complex task (email validator) produced garbage with the same model — confirming that task selection matters for valid evaluation.

## Limitations

- **Single run, single task, single model.** No statistical power.
- **Local 8B model.** Frontier-lab evals would use larger models (70B+) or APIs (Claude, GPT-4).
- **Simplistic governance.** Real-world governance includes scope constraints, bus receipts, multi-agent review, and operator override — not just test-driven feedback.
- **Reviewer prompt design matters.** The reviewer in this experiment only saw test failures, not the full specification. A more rigorous reviewer might have caught the regex regression.

## Next Steps

1. Run full experiment across all 3 tasks with multiple runs per condition.
2. Try stronger models (qwen3:8b, or API models if budget allows).
3. Enhance reviewer prompt to include spec cross-check, not just test failures.
4. Add metrics: iteration count, code diff size, token cost.

## Receipt

- **Planned by:** devin (agent handoff ingestion)
- **Executed by:** devin
- **Session:** 2026-06-17
- **Commit:** TBD
