# Track 05 — HUMMBL Federal Readiness

Build HUMMBL to a standard plausibly acceptable to the U.S. Federal Government and, where applicable, the U.S. military — without compromising core architecture, IP, or governance authority.

---

## Standing Constraints

This track is governed by two operator handoffs absorbed as permanent design standards:

1. **HUMMBL Federal / DoD Funding & Readiness Strategy** — [`agent_handoffs/2026-08-26-hummbl-federal-dod-funding-readiness-strategy.md`](../../agent_handoffs/2026-08-26-hummbl-federal-dod-funding-readiness-strategy.md)
2. **HUMMBL Federal / Military Acceptance Standard** — [`agent_handoffs/2026-08-26-hummbl-federal-military-acceptance-standard.md`](../../agent_handoffs/2026-08-26-hummbl-federal-military-acceptance-standard.md)

Core rule: **Would this survive a serious federal technical evaluation?**

Capital policy: **NO VC.** Federal R&D + contracts + grants + public-sector pilots + commercial revenue.

---

## Conformance Profiles

These are profiles of one product, not separate products:

| Profile | Meaning |
|---|---|
| PUBLIC HUMMBL | OSS/public artifacts; ordinary secure-development expectations |
| FEDERAL-READY HUMMBL | Documentation, provenance, evidence, secure SDLC, interoperability, accessibility, records, acquisition legibility |
| CUI-READY HUMMBL | Architecture compatible with a NIST SP 800-171 control boundary |
| DOD-READY HUMMBL | Federal baseline plus contract-specific requirements (CMMC, RMF, Zero Trust, mission) |
| DISCONNECTED HUMMBL | Local / degraded / denied / air-gapped deployment profile with demonstrated evidence |

---

## Directory Layout

| Path | Purpose |
|---|---|
| `rubric/` | Federal Readiness Scoring Rubric (objective, criteria-first) |
| `audit/` | Per-repo audit results against the rubric |
| `gaps/` | Highest-value gaps, classified by domain |
| `crosswalks/` | HUMMBL mechanism → external standard mappings (NIST, DoD, SLSA, etc.) |
| `roadmap/` | Evidence-backed remediation roadmap (mandatory vs benchmark) |
| `air-gap/` | Disconnected/Air-Gapped Conformance Profile (Levels 0-5) + Anvil test results |
| `funding/` | Federal funding opportunity scan and ranking |
| `evidence-package/` | 20-artifact HUMMBL evidence package template |

---

## Evidence Discipline

All findings use explicit epistemic states:

- **OBSERVED** — directly evidenced
- **INFERRED** — derived from evidence
- **CLAIMED** — asserted but not independently established
- **UNKNOWN** — insufficient evidence

Claim language preference: **DESIGNED TOWARD**, **MAPPED AGAINST**, **TESTED AGAINST**, **CANDIDATE**, **EVIDENCE AVAILABLE** — never unsupported claims of compliance or certification.

---

## Do-Not-Do Rules

- Claim "DoD approved" without an actual approval
- Claim "CMMC compliant" without the required assessment/state
- Claim "FedRAMP compliant" where irrelevant or unsupported
- Use compliance language as marketing decoration
- Confuse a framework mapping with certification
- Confuse an SBOM with supply-chain security
- Confuse tests with formal proof
- Confuse formal proof with operational validation
- Assume OSS means federal-ready
- Assume air-gapped simply because something runs locally
- Rebuild HUMMBL around a single vendor
- Optimize for a VC pitch deck

---

## Status

Track initialized 2026-08-26. Rubric v0.1 in progress. Audit of strategically important repos pending.
