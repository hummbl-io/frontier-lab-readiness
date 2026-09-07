# HUMMBL Disconnected / Air-Gapped Conformance Profile

**Date:** 2026-08-26
**Source:** Military Acceptance Standard §9 Air-Gap Proof Track; DoD Funding Strategy §7 Disconnected/Air-Gapped Operations
**Status:** v0.1 — provisional HUMMBL internal terminology, not government certifications

---

## Purpose

Reuben specifically wants demonstrable air-gappable capability. This is a first-class proof track and a funding differentiator for DoD/DARPA/DIU solicitations (disconnected AI, edge inference, contested connectivity are explicit solicitation themes).

This profile defines 6 conformance levels (0-5) and a repeatable test procedure for each. A repo earns a level only by producing evidence — mentions in docs are not evidence.

---

## Conformance Levels

### LEVEL 0 — CLOUD DEPENDENT
**Definition:** Fails without external connectivity. The component cannot perform its core function without internet/cloud access.
**Evidence required:** Documented failure mode when network is removed.
**Current fleet status:** UNKNOWN for most repos — not tested. `hummbl-security-auditor`, `governance-bench`, `hummbl-eval` do not mention offline (likely L0 or untested).

### LEVEL 1 — DEGRADED OFFLINE
**Definition:** Some functionality survives without internet. Core function may fail but the system degrades gracefully rather than crashing.
**Evidence required:** Documented degraded-mode behavior; list of functions that survive vs fail.
**Current fleet status:** UNKNOWN — not tested.

### LEVEL 2 — OFFLINE CAPABLE
**Definition:** Core functionality survives indefinitely without internet. The component performs its primary function using only local resources.
**Evidence required:** Test run with network disabled; core function succeeds; timestamped log; environment record.
**Current fleet status:** UNKNOWN — not tested. Candidates: `hummbl-governance-kernel`, `hummbl-bus`, `provider-governance`, `governed-counterpart` (all mention local models).

### LEVEL 3 — AIR-GAPPED
**Definition:** Can operate with intentional physical/network isolation. No network interface required. Works on a machine with no network connectivity at all.
**Evidence required:** Test run on a machine with network interface disabled/removed; core function succeeds; provenance recorded locally.
**Current fleet status:** UNKNOWN — not tested.

### LEVEL 4 — AIR-GAPPED + AUDITABLE
**Definition:** Operation remains traceable, reproducible, and reviewable while isolated. Evidence is generated and stored locally without network dependency. The audit trail survives the air-gap.
**Evidence required:** L3 test + local evidence generation (receipts, logs, provenance) that can be later exported and verified.
**Current fleet status:** UNKNOWN — not tested. This is the stretch goal.

### LEVEL 5 — DISCONNECTED SYNCHRONIZATION
**Definition:** Can later synchronize state/evidence without destroying provenance or authority boundaries. After operating air-gapped, the component reconnects and syncs its locally-generated evidence to the canonical store without overwriting or corrupting provenance.
**Evidence required:** L4 test + synchronization test (offline → online sync with provenance preservation).
**Current fleet status:** UNKNOWN — not tested. This is the hardest level.

---

## Test Procedure

### Prerequisites
- Anvil (or equivalent reference hardware) with the ability to disable network interfaces
- Local model availability (e.g., `ollama` with a local model pulled)
- Test fixtures for the component's core function
- Time-stamping mechanism (local clock, NTP-independent)

### Level 2 Test (Offline Capable) — Minimum Viable Proof

```
1. Pull/clone the repo to Anvil
2. Pull required local models (ollama pull <model>)
3. Install dependencies from lockfile (offline cache)
4. Disable network interface:
   - Windows: Disable-NetAdapter -Name 'Wi-Fi' (or Ethernet)
   - Or: netsh interface set interface "Ethernet" disable
5. Verify network is down: ping 8.8.8.8 (should fail)
6. Run the component's core function:
   - e.g., for hummbl-governance-kernel: run governance verifier on a test fixture
   - e.g., for hummbl-bus: post and read a message locally
7. Record: timestamp, environment, test output, success/failure
8. Re-enable network
9. Store evidence in air-gap/test-results/<repo>/L2-<timestamp>.md
```

**Pass criteria:** Core function succeeds with network disabled. No network calls attempted (or all fail gracefully).

### Level 3 Test (Air-Gapped)

```
1. Complete L2 test prerequisites
2. Additionally: remove/disable ALL network interfaces (not just disable — physically disconnect if possible)
3. Run for sustained period (≥30 minutes) performing core functions
4. Verify no background network calls (monitor with netstat / firewall logs)
5. Record evidence with local timestamps
```

**Pass criteria:** Sustained operation with zero network dependency.

### Level 4 Test (Air-Gapped + Auditable)

```
1. Complete L3 test
2. During air-gapped operation, generate:
   - Execution receipts (locally stored)
   - Provenance records (commit, inputs, outputs, timestamp)
   - Test results (machine-readable)
3. After test, export evidence bundle
4. Verify evidence is complete and tamper-evident
5. Verify an independent evaluator could reconstruct what happened from the evidence alone
```

**Pass criteria:** L3 + locally-generated evidence bundle that is independently verifiable.

### Level 5 Test (Disconnected Synchronization)

```
1. Complete L4 test (generate evidence while air-gapped)
2. Re-enable network
3. Synchronize locally-generated evidence to canonical store
4. Verify: provenance preserved, no overwrites, authority boundaries maintained
5. Verify: sync is idempotent (re-syncing doesn't duplicate or corrupt)
```

**Pass criteria:** L4 + clean synchronization with provenance preservation.

---

## Anvil Test Plan — First Pass

Target: prove Level 2 (Offline Capable) for 4 candidate repos. This is the minimum viable proof track.

| Repo | Core function to test | Local model needed? | Estimated effort |
|---|---|---|---|
| hummbl-governance-kernel | Run governance verifier on a test fixture | Possibly (if judge uses LLM) | ~2 hours |
| hummbl-bus | Post + read a coordination message locally | No | ~1 hour |
| provider-governance | Run a governance check on a local provider config | Possibly | ~3 hours |
| governed-counterpart | Run counterpart verification locally | Possibly | ~2 hours |

**Total first-pass effort:** ~8 hours to prove L2 for 4 repos.

### Test Evidence Format

Each test produces:

```markdown
# Air-Gap Test — <repo> — Level <N>

**Date:** <ISO timestamp>
**Tester:** devin (agent)
**Environment:** Anvil (<OS>, <CPU>, <RAM>)
**Network state:** disabled at <timestamp>

## Procedure
<steps executed>

## Result
PASS / FAIL / PARTIAL

## Core function output
<output>

## Network call log
<netstat / firewall log excerpt — should show zero successful outbound>

## Evidence generated
<list of receipts/logs/provenance files>

## Epistemic state
OBSERVED — directly tested
```

---

## Cloud Dependency Audit

Before testing, identify explicit cloud dependencies in each repo:

| Dependency type | What to check | Fleet status |
|---|---|---|
| Model API calls | `openai.com`, `anthropic.com`, Google AI endpoints in code | UNKNOWN — needs grep |
| Package registry | `pip install`, `npm install` at runtime (not build time) | Build-time only is OK; runtime is L0 |
| Cloud storage | S3, GCS, Azure Blob references | UNKNOWN |
| Auth services | OAuth providers, cloud IAM | UNKNOWN |
| Monitoring | Cloud APM, external logging endpoints | UNKNOWN |
| Documentation | External doc links that are required at runtime | UNKNOWN |

**Action:** Run a cloud-dependency grep across the 4 candidate repos before L2 testing.

---

## Relationship to Rubric D10

Rubric D10 (Offline Capability) maps directly to this profile:

| D10 Score | Air-Gap Level |
|---|---|
| 0 | L0 — Cloud dependent |
| 1 | L1 — Degraded offline |
| 2 | L2 — Offline capable |
| 3 | L3 — Air-gapped |
| 4 | L4+ — Air-gapped + auditable / L5 sync |

Current fleet D10 mean: 1.4 (between L0 and L1 — mostly aspirational mentions, no evidence).

**Goal:** Raise 4 core repos to D10=2 (L2) with evidence, then stretch to D10=3-4 (L3-L4) for the DoD funding differentiator.

---

## Do-Not-Claim Rules

- Do not claim "air-gapped" without a Level 3 test with evidence
- Do not claim "offline capable" without a Level 2 test with evidence
- Do not assume air-gapped simply because something runs locally
- Do not claim DoD DDIL compliance — these are HUMMBL internal levels, not government certifications
- Use exact language: "TESTED TO HUMMBL AIR-GAP LEVEL 2 — EVIDENCE AVAILABLE"

---

## Next Actions

1. Run cloud-dependency grep on 4 candidate repos
2. Execute L2 test on `hummbl-bus` first (simplest — no model needed)
3. Execute L2 test on `hummbl-governance-kernel`
4. Execute L2 test on `governed-counterpart`
5. Execute L2 test on `provider-governance`
6. Record all evidence in `air-gap/test-results/`
7. Stretch: L3 test on the best-performing repo
