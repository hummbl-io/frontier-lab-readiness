# HUMMBL Federal Readiness Scoring Rubric v0.1

**Status:** v0.1 — criteria-first, objective, machine-verifiable where possible
**Created:** 2026-08-26
**Source:** `agent_handoffs/2026-08-26-hummbl-federal-dod-funding-readiness-strategy.md` §Repository Audit Standard + `agent_handoffs/2026-08-26-hummbl-federal-military-acceptance-standard.md` §3 Default Engineering Requirements

---

## Purpose

Score every important HUMMBL repository against a fixed, objective rubric so that federal readiness is measurable rather than asserted. Do not invent scores without criteria. Do not collapse dimensions.

---

## Scoring Scale

Each dimension is scored independently on a 0-4 scale:

| Score | Label | Meaning |
|---|---|---|
| 0 | ABSENT | No evidence the dimension is addressed |
| 1 | AD HOC | Present but informal, inconsistent, or undocumented |
| 2 | DEFINED | Documented process/structure exists but not consistently applied or verified |
| 3 | MANAGED | Consistently applied, verified, with evidence; gaps are known and tracked |
| 4 | OPTIMIZING | Verified, externally legible, continuously improved, machine-readable evidence where practical |

A dimension is **UNSUPPORTED** when there is insufficient evidence to score it (treated as 0 with a note).

---

## Dimensions

13 dimensions, each with objective criteria. A score is the highest level whose criteria are all met.

### D1 — PROVENANCE

Artifacts expose: source repository, path, commit, artifact digest, build provenance, dependency provenance, execution provenance, test result, release identity, signer/authority posture.

| Score | Criteria |
|---|---|
| 0 | No provenance metadata exists |
| 1 | Git history is the only provenance; no build/execution/release provenance |
| 2 | Release identity and commit SHAs are documented; build provenance partial |
| 3 | Full provenance chain from source to release with hashes; mapped to SLSA/in-toto/Sigstore (exact relationship stated, not overclaimed) |
| 4 | Machine-readable provenance attestations (SLSA provenance, in-toto layout, Sigstore signatures) generated automatically and independently verifiable |

### D2 — SECURITY

Least privilege, explicit trust boundaries, authentication, authorization, secure defaults, secrets management, dependency controls, integrity validation, threat modeling, vulnerability handling, failure containment.

| Score | Criteria |
|---|---|
| 0 | No security controls; secrets in repo; no authn/authz model |
| 1 | Basic secrets hygiene (no hardcoded secrets, .env gitignored); ad hoc auth |
| 2 | Documented trust boundaries; authn/authz model defined; secrets managed; dependency controls partial |
| 3 | Threat model documented; vulnerability handling process; dependency scanning; security tests; mapped to NIST SSDF SP 800-218 |
| 4 | Continuous security validation (SAST/DAST in CI), red-team tested, mapped to NIST SSDF + 800-171 where CUI-relevant, external security review evidence |

### D3 — TESTS

Acceptance criterion, test fixture, expected result, actual result, failure mode, reproducibility instructions, machine-readable output. Distinguish unit / integration / operational / security / formal proof / empirical benchmark.

| Score | Criteria |
|---|---|
| 0 | No tests |
| 1 | Some manual or ad hoc tests; no fixtures |
| 2 | Automated test suite exists; pass/fail recorded; coverage partial |
| 3 | Acceptance criteria per major capability; known-answer tests; failure-mode tests; reproducibility instructions; test types distinguished (unit vs integration vs operational) |
| 4 | Comprehensive: unit + integration + operational + security + failure-mode; machine-readable results; independent evaluator can reproduce; benchmark results versioned |

### D4 — DOCS

Architecture overview, threat model, interfaces, data model, trust boundaries, install/deploy, test procedure, limitations, known risks, operational requirements, evidence links, release history. Documentation supports evaluation without oral interpretation from the creator.

| Score | Criteria |
|---|---|
| 0 | No documentation beyond a stub README |
| 1 | README with basic install instructions |
| 2 | Architecture overview + interfaces + install/deploy documented |
| 3 | Full doc set: architecture, threat model, trust boundaries, data model, test procedure, limitations, known risks, release history |
| 4 | Docs enable independent federal evaluation; evidence links resolve; procurement-legibility section (ownership, licenses, dependencies, deployment model, cost drivers, exit path) |

### D5 — RELEASE PROCESS

Semantic/versioned releases, immutable references, commit SHAs, artifact hashes, dependency locks, SBOMs, signed artifacts, release provenance, rollback, change logs, migration documentation. "Latest" is not the only reproducible state.

| Score | Criteria |
|---|---|
| 0 | No release process; only main branch |
| 1 | Tags or version numbers exist but informal |
| 2 | Semantic versioning; change log; release artifacts published |
| 3 | Signed releases; SBOM per release; dependency locks; rollback documented; release provenance |
| 4 | Reproducible builds; signed artifacts with Sigstore; SLSA build level ≥2; automated release pipeline with attestation |

### D6 — EVIDENCE

Claims/evidence ledger with claim ID, status, evidence source, provenance, scope, limitations, verification method. Epistemic states: OBSERVED / INFERRED / PROPOSED / UNVERIFIED. Execution receipts.

| Score | Criteria |
|---|---|
| 0 | No evidence ledger; claims unsupported |
| 1 | Some claims link to commits or issues informally |
| 2 | Claims/evidence ledger exists; epistemic states used; execution receipts for major actions |
| 3 | Machine-readable evidence ledger; provenance per claim; verification method documented; mapped to OpenLineage or equivalent |
| 4 | Full evidence package (20 artifacts per Military Acceptance Standard §8); third-party-evaluable; receipts durable and tamper-evident |

### D7 — SBOM

Software bill of materials present, in a standard format (SPDX or CycloneDX), with dependency tree, hashes, and license information.

| Score | Criteria |
|---|---|
| 0 | No SBOM |
| 1 | Dependency list exists (e.g., requirements.txt, package.json) but not in SBOM format |
| 2 | SBOM generated in SPDX or CycloneDX format; manual or partial |
| 3 | SBOM generated automatically per release; includes transitive dependencies and hashes |
| 4 | SBOM signed, versioned, with VEX (Vulnerability Exploitability eXchange); drift-detected between releases; independently verifiable |

### D8 — DEPENDENCY CONTROLS

Pinned dependencies, hashes, vulnerability scanning, vulnerability disclosure process, minimal trusted computing base, floating-dependency avoidance.

| Score | Criteria |
|---|---|
| 0 | Floating dependencies (e.g., `latest`, `*`, unbounded `>=`); no lockfile |
| 1 | Lockfile exists but not enforced |
| 2 | Dependencies pinned to exact versions; lockfile enforced in CI |
| 3 | Vulnerability scanning in CI (Dependabot, Snyk, OSV, or equivalent); vulnerability disclosure process documented; minimum-release-age policy |
| 4 | Pinned + hashed + scanned + disclosed + minimal TCB documented; supply-chain attack surface continuously monitored; remediation SLAs defined |

### D9 — REPRODUCIBILITY

Deterministic test fixtures, pinned dependencies, versioned datasets, documented environments, reference implementations, known-answer tests, repeatable benchmark procedures. An independent evaluator can reproduce important claims or understand precisely why reproduction is impossible.

| Score | Criteria |
|---|---|
| 0 | Cannot reproduce; no environment documentation |
| 1 | Runs on operator's machine; partial environment notes |
| 2 | Documented environment (Python version, OS, hardware); pinned deps; reproducibility instructions |
| 3 | Deterministic test fixtures; known-answer tests; reference implementation; CI runs on clean environment |
| 4 | Fully reproducible builds; versioned datasets; independent evaluator has reproduced results; reproducibility is a CI gate |

### D10 — OFFLINE CAPABILITY

Functionality under denied/disrupted/intermittent/limited (DDIL) connectivity and fully air-gapped operation. See Air-Gap Conformance Profile (Levels 0-5).

| Score | Criteria |
|---|---|
| 0 | LEVEL 0 — Cloud dependent; fails without external connectivity |
| 1 | LEVEL 1 — Degraded offline; some functionality survives |
| 2 | LEVEL 2 — Offline capable; core functionality survives indefinitely without internet |
| 3 | LEVEL 3 — Air-gapped; operates with intentional physical/network isolation; evidence recorded |
| 4 | LEVEL 4+ — Air-gapped + auditable (traceable/reproducible/reviewable while isolated) and/or LEVEL 5 (disconnected synchronization without destroying provenance) |

### D11 — API/SCHEMA MATURITY

Open schemas, documented APIs, exportability, protocol adapters, vendor-neutral interfaces, replaceable model/infrastructure providers, standard-library-only foundations where appropriate. OpenAPI, JSON Schema, MCP where applicable.

| Score | Criteria |
|---|---|
| 0 | No documented API; internal-only formats |
| 1 | API exists but undocumented or HUMMBL-only format |
| 2 | API documented (OpenAPI or equivalent); schemas in JSON Schema; some adapters |
| 3 | Vendor-neutral interfaces; replaceable model/infrastructure providers; exportability documented; protocol adapters for external standards |
| 4 | Open schemas + documented APIs + adapters + replaceable providers + standard-library-only foundations; interoperability tested against reference implementations |

### D12 — GOVERNANCE

Who can act, authorize, approve, revoke; delegation; least privilege; separation of duties; auditability; immutable/tamper-evident evidence. Execution authority and governance authority not collapsed. AI-generated output must not silently become institutional authority.

| Score | Criteria |
|---|---|
| 0 | No governance model; single operator does everything |
| 1 | Informal roles; no delegation or revocation model |
| 2 | Authority model documented; roles defined; auditability partial |
| 3 | Separation of duties enforced; delegation and revocation supported; tamper-evident evidence; governance authority distinct from execution authority |
| 4 | Machine-enforced authority model; immutable audit trail; external review of governance model; mapped to NIST 800-207 Zero Trust where relevant |

### D13 — VULNERABILITY HANDLING

Vulnerability disclosure process, security advisory mechanism, patch SLA, known vulnerability tracking, CVE monitoring for dependencies.

| Score | Criteria |
|---|---|
| 0 | No vulnerability handling |
| 1 | Reactive only; fixes when discovered ad hoc |
| 2 | Documented disclosure process (SECURITY.md); security advisories issued |
| 3 | CVE monitoring for dependencies; patch SLA defined; security advisory mechanism active |
| 4 | Continuous CVE monitoring + automated patch PRs + public advisory feed + coordinated disclosure (CNA-ready); mean-time-to-remediation tracked |

---

## Composite Scores

### Per-Profile Readiness

Each profile has a different weighting. A repo does not need D10 (offline) at score 4 for PUBLIC HUMMBL, but it is critical for DISCONNECTED HUMMBL.

| Profile | Critical Dimensions (must be ≥3) | Important Dimensions (should be ≥2) |
|---|---|---|
| PUBLIC HUMMBL | D2 Security, D3 Tests, D8 Dep Controls | D1 Provenance, D4 Docs, D9 Reproducibility |
| FEDERAL-READY HUMMBL | D1, D2, D3, D4, D5, D6, D8, D11 | D7 SBOM, D9, D12 Governance |
| CUI-READY HUMMBL | D1, D2, D5, D6, D7, D8, D12 (all ≥3, mapped to 800-171) | D10, D13 |
| DOD-READY HUMMBL | All dimensions ≥3, with CMMC/RMF/Zero Trust crosswalks | — |
| DISCONNECTED HUMMBL | D10 ≥4, plus D1, D2, D6, D9 ≥3 | D11, D12 |

### Readiness Label

A repo earns a profile label only when **all** critical dimensions for that profile meet the threshold. Otherwise it is **GAP-IDENTIFIED** for that profile, with the specific sub-threshold dimensions named.

---

## Audit Procedure

1. Clone/checkout the repo at a pinned commit.
2. For each dimension, gather evidence (files, CI config, test output, release artifacts, docs).
3. Score each dimension 0-4 with evidence citation (file path + line, or artifact reference).
4. Record epistemic state per score (OBSERVED if directly inspected, INFERRED if derived, etc.).
5. Compute profile readiness labels.
6. Record gaps (dimensions below threshold) with remediation priority.
7. Output machine-readable JSON + human-readable markdown.

---

## Output Format

Each audited repo gets:

- `audit/<repo-name>.md` — human-readable audit with per-dimension scores, evidence, and gaps
- `audit/<repo-name>.json` — machine-readable scores for aggregation

Aggregate rollup:

- `audit/ROLLUP.md` — fleet-wide score matrix, top gaps, profile-readiness counts

---

## Versioning

This rubric is versioned. Changes to criteria require a version bump and re-audit of scored repos. Current: **v0.1**.
