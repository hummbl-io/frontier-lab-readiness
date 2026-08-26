# HUMMBL Federal Readiness Remediation Roadmap v0.1

**Date:** 2026-08-26
**Source:** `gaps/top-10-gaps.md`, `crosswalks/gap-to-standard-crosswalk.md`
**Principle:** Mandatory gaps block a conformance profile claim. Benchmark gaps improve quality but don't block. Sequence by leverage (fleet-wide fixes first) and severity (security incidents first).

---

## Governing Operating Order (operator-directed, 2026-08-26)

This order supersedes the phase-only sequencing below where they conflict. The hierarchy is `identity → authorization → mutation control → audit evidence → repo/supply-chain readiness → DDIL/mission differentiation` — stronger than treating "federal readiness" as a single checklist.

1. **Freeze and preserve the evidence** from audit sessions with commit SHAs and provenance.
2. **Close GAP-1 + GAP-3:** enforce authority before mutation and give every machine actor unique identity.
3. **Define destructive-action policy:** archive/delete/transfer/force-push/branch-protection/admin/key operations require elevated authorization, with a subset requiring two-person approval.
4. **Implement signed, tamper-evident execution receipts.**
5. **Create the federal software-evidence baseline:** SSDF/self-attestation mapping, SBOM generation, dependency locking, provenance, VDP, build/release evidence.
6. **Run the Repository Readiness program.**
7. **Run DDIL/air-gap testing in parallel as a mission-capability track.**
8. **Build an IPTO HR001126S0011 concept abstract.**
9. **Build toward the November 4 NSF SBIR deadline.**
10. **Pass Navy DV087 unless equivalent Phase-I evidence can actually be demonstrated.**

---

## Sequencing Principle

1. **Active security incidents first** (Gap 9 — secrets, unpushed)
2. **Fleet-wide one-time fixes** (Gaps 1, 2, 3 — SBOM, SLSA, lockfiles — close once, apply everywhere)
3. **Profile-blocking mandatory gaps** (Gaps 5, 6, 7, 8, 10)
4. **Differentiator proof tracks** (Gap 4 — air-gap, the DoD funding differentiator)
5. **Future profile work** (CUI-READY, DOD-READY — not blocking FEDERAL-READY)

---

## Phase 0 — Active Security Incidents (BLOCKING — do immediately)

### 0.1 provider-governance secrets remediation
**Gap:** 9 | **Severity:** CRITICAL | **Effort:** ~2-4 hours
- [ ] Remove Stripe secrets from `founder_mode/founder_mode/scripts/setup_stripe_plans.py`
- [ ] Rotate the exposed Stripe keys (assume compromised)
- [ ] Purge from git history if secrets were committed (`git filter-repo` or BFG)
- [ ] Add secrets to environment / vault, reference via env vars
- [ ] Add `gitleaks` or `trufflehog` pre-commit hook to prevent recurrence
- [ ] Add secrets scanning to CI (GitHub secret scanning + gitleaks action)
**Evidence produced:** cleaned file, rotated keys (confirmation), CI secret-scan workflow, pre-commit hook
**Standard:** NIST SSDF PO.5, OWASP A02:2021, CISA Secure by Design

### 0.2 provider-governance 72 unpushed commits
**Gap:** 9 | **Severity:** CRITICAL | **Effort:** ~1-2 hours
- [ ] Review the 72 commits for any additional secrets/issues
- [ ] Rebase to clean state or push to origin
- [ ] Establish that origin/main is the canonical state
**Evidence produced:** clean origin/main, commit log review
**Standard:** NIST SSDF (provenance), operational hygiene

### 0.3 Pin unpinned GitHub Actions (provider-governance: 16, fleet-wide)
**Gap:** 9 (extends to D8) | **Severity:** HIGH | **Effort:** ~1 hour/repo
- [ ] Pin all `uses:` in CI workflows to full commit SHAs (not `@v3` or `@main`)
- [ ] Apply across all 10 audited repos
**Evidence produced:** pinned CI workflows, diff showing SHA pins
**Standard:** SLSA Source Level 2, NIST SSDF PS.3

---

## Phase 1 — Fleet-Wide Supply Chain Fixes (close once, apply everywhere)

### 1.1 Add lockfiles to all repos
**Gap:** 3 | **Severity:** CRITICAL | **Effort:** ~30 min/repo × 10 = ~5 hours
- [ ] `apex-nexus`: add `uv.lock` or `requirements.txt` with pinned versions
- [ ] `hummbl-governance-kernel`: add `uv.lock`
- [ ] `governed-counterpart`: add `uv.lock`
- [ ] `hummbl-governance`: add `poetry.lock` or `uv.lock` (currently manifest only)
- [ ] `hummbl-bus`: add `uv.lock` (currently manifest only)
- [ ] `hummbl-governance-coord-bus`: add `poetry.lock`/`uv.lock` + `package-lock.json`
- [ ] `hummbl-eval`: add `uv.lock` (currently manifest only)
- [ ] `governance-bench`: add `uv.lock`
- [ ] `hummbl-security-auditor`: add `uv.lock`
- [ ] Enforce lockfile in CI (fail if lockfile drift)
- [ ] Pin all floating dependencies to exact versions
- [ ] Add minimum-release-age policy (≥7 days) to Dependabot config
**Evidence produced:** lockfiles, CI enforcement, pinned dep manifests
**Standard:** NIST SSDF PS.3, PW.4.2, SLSA Source Level 2

### 1.2 Add SBOM generation to CI (all repos)
**Gap:** 1 | **Severity:** CRITICAL | **Effort:** ~1 hour/repo × 10 = ~10 hours (first one ~3h to template, rest ~30min)
- [ ] Create reusable GitHub Action workflow for SBOM generation (CycloneDX via `syft`)
- [ ] Apply to all 10 repos
- [ ] Attach SBOM to GitHub Release artifacts
- [ ] Generate SBOM on every release tag + on main for monitoring
**Evidence produced:** SBOM files (CycloneDX), CI workflow, release artifacts with SBOM
**Standard:** NIST SSDF PS.1, EO 14028 §4(d)(iii), NTIA SBOM minimum elements

### 1.3 Add signed releases + SLSA provenance
**Gap:** 2 | **Severity:** CRITICAL | **Effort:** ~2 hours/repo × 10 (first one ~4h to template)
- [ ] Adopt SLSA GitHub Actions provenance generator
- [ ] Sign release artifacts with `cosign` (Sigstore keyless)
- [ ] Generate in-toto attestations
- [ ] Create first tagged release for repos with `tags=0` (7 repos)
- [ ] Publish provenance alongside releases
**Evidence produced:** signed release artifacts, SLSA provenance attestations, in-toto layouts
**Standard:** SLSA Build Level 2, NIST SSDF PS.2, Sigstore, in-toto

---

## Phase 2 — Profile-Blocking Mandatory Gaps

### 2.1 Threat models + trust boundaries (core repos)
**Gap:** 5 | **Severity:** HIGH | **Effort:** ~4 hours/repo × 8 repos = ~32 hours
- [ ] Write STRIDE threat model for each core repo (start with `provider-governance`, `hummbl-governance`, `apex-nexus`, `hummbl-bus`)
- [ ] Document trust boundaries (PUBLIC / INTERNAL / FCI / CUI crossings)
- [ ] Create trust-boundary diagrams
- [ ] Map to NIST 800-171 control families (for CUI-READY future)
**Evidence produced:** `docs/threat-model.md`, `docs/trust-boundaries.md` per repo
**Standard:** NIST SSDF PO.5, NIST SP 800-171 §3.1, NIST AI RMF MAP 1.6

### 2.2 OpenAPI specs for primary APIs
**Gap:** 6 | **Severity:** HIGH | **Effort:** ~3 hours/repo × 10
- [ ] Write OpenAPI 3.x spec for each repo's primary API
- [ ] Start with `hummbl-bus` (coordination bus API), `provider-governance` (provider interfaces), `hummbl-governance` (governance API)
- [ ] Document vendor-neutral interfaces and provider replaceability
- [ ] Validate specs with `spectral` or `openapi-validator`
**Evidence produced:** `openapi.yaml` per repo, validation results
**Standard:** OpenAPI 3.x, NIST AI RMF (interoperability)

### 2.3 Machine-readable claims/evidence ledger
**Gap:** 7 | **Severity:** HIGH | **Effort:** ~8 hours (format design) + ~2 hours/repo
- [ ] Design claims/evidence ledger JSON Schema (claim ID, status, evidence source, provenance, scope, limitations, verification method, epistemic state)
- [ ] Build generator tool that extracts claims from repo artifacts
- [ ] Populate ledger for each core repo
- [ ] Enforce OBSERVED/INFERRED/CLAIMED/UNKNOWN epistemic states
- [ ] Map execution receipts to OpenLineage (adjacent, not mandatory)
**Evidence produced:** `evidence/claims-ledger.json` per repo, generator tool
**Standard:** NIST AI RMF MEASURE, Military Acceptance Standard §8

### 2.4 Vulnerability disclosure SLA + CVE process
**Gap:** 8 | **Severity:** HIGH | **Effort:** ~4 hours (policy) + ~1 hour/repo
- [ ] Write vulnerability disclosure policy with SLA (critical 7d, high 30d, medium 90d, low 180d)
- [ ] Add automated CVE monitoring (Dependabot + OSV scanner in CI)
- [ ] Document coordinated disclosure process in SECURITY.md
- [ ] Add security advisory mechanism (GitHub Security Advisories)
- [ ] Apply across all 10 repos
**Evidence produced:** updated SECURITY.md with SLA, CVE monitoring CI, advisory feed
**Standard:** NIST SSDF RV.1, ISO 29147, NIST SP 800-171 §3.11

### 2.5 governed-counterpart procurement legibility
**Gap:** 10 | **Severity:** HIGH | **Effort:** ~4 hours
- [ ] Add README (architecture, deploy, test, limitations, known risks)
- [ ] Add LICENSE (match fleet — check `hummbl-governance` license)
- [ ] Add CI workflow (run the 102 existing tests)
- [ ] Add Dependabot config
- [ ] Add lockfile
- [ ] Add SECURITY.md
**Evidence produced:** README, LICENSE, CI workflow, passing tests
**Standard:** NIST SSDF (documentation), FAR 52.227, Military Acceptance Standard §3

---

## Phase 3 — Differentiator Proof Track

### 3.1 Air-Gap Conformance Profile + Anvil tests
**Gap:** 4 | **Severity:** CRITICAL (for DISCONNECTED profile + DoD funding) | **Effort:** ~20-40 hours
- [ ] Build Air-Gap Conformance Profile (Levels 0-5) — see `air-gap/conformance-profile.md`
- [ ] Define test fixtures for each level
- [ ] Run Level 2 (offline capable) tests on Anvil for `hummbl-governance-kernel`, `hummbl-bus`, `provider-governance`, `governed-counterpart` (all mention local models)
- [ ] Record evidence (test output, timestamps, environment)
- [ ] Target Level 3 (air-gapped) for at least one repo
- [ ] Target Level 4 (air-gapped + auditable) as stretch
**Evidence produced:** `air-gap/test-results/` per repo, conformance level certifications
**Standard:** DoD DDIL, NIST AI RMF MANAGE 1.3, Military Acceptance Standard §9

---

## Phase 4 — Future Profile Work (not blocking FEDERAL-READY)

### 4.1 CUI-READY preparation
- [ ] Map HUMMBL architecture to NIST SP 800-171 control families
- [ ] Identify which controls are satisfied / partially satisfied / not satisfied
- [ ] Plan control boundary implementation
- [ ] Prepare for 800-171A assessment
**Trigger:** When a federal opportunity requires CUI handling

### 4.2 DOD-READY preparation
- [ ] CMMC Level 1 self-assessment (basic safeguarding)
- [ ] RMF authorization preparation (system security plan)
- [ ] DoD Zero Trust alignment mapping
- [ ] DISA STIG review for target deployment platform
**Trigger:** When a DoD contract is pursued

---

## Effort Summary

| Phase | Gaps | Effort estimate | Blocking? |
|---|---|---|---|
| Phase 0 — Security incidents | 9 | ~5-8 hours | YES (blocking) |
| Phase 1 — Supply chain | 1, 2, 3 | ~20-25 hours | YES (FEDERAL-READY) |
| Phase 2 — Mandatory gaps | 5, 6, 7, 8, 10 | ~60-80 hours | YES (FEDERAL-READY) |
| Phase 3 — Air-gap proof | 4 | ~20-40 hours | Differentiator (DoD funding) |
| Phase 4 — Future profiles | — | TBD | No (triggered by opportunity) |

**Total to FEDERAL-READY:** ~85-115 hours of focused work
**Total to first DoD funding differentiator:** +20-40 hours (air-gap proof)

---

## Success Metrics

After remediation, re-audit against Rubric v0.1:

| Target | Current | Goal |
|---|---|---|
| Fleet mean score (13 dims) | ~1.7 | ≥2.5 for FEDERAL-READY critical dims |
| Repos with SBOM | 1/10 | 10/10 |
| Repos with lockfiles | 3/10 | 10/10 |
| Repos with signed releases | 0/10 | 10/10 |
| Repos with threat models | 2/10 | 8/10 (core) |
| Repos with OpenAPI specs | 0/10 | 10/10 |
| Repos meeting PUBLIC HUMMBL | ~7/10 | 10/10 |
| Repos meeting FEDERAL-READY | 0/10 | 10/10 |
| Repos meeting DISCONNECTED L2+ | 0/10 | 4/10 (core) |

---

## Operator Decision Points

1. **Secrets purge method** (Phase 0.1): `git filter-repo` rewrites history — requires force-push. Confirm before executing. Alternative: rotate keys and leave history (secrets still in old commits but rotated).
2. **SBOM format**: CycloneDX (recommended for AI/ML) vs SPDX. Pick one for fleet consistency.
3. **Lockfile tool**: `uv` (fast, modern) vs `poetry` (established). Pick one for Python repos.
4. **Air-gap test priority**: Which 4 repos to test first? Recommend `hummbl-governance-kernel`, `hummbl-bus`, `provider-governance`, `governed-counterpart` (all mention local models).
5. **Release strategy**: Per-repo independent releases vs unified fleet release. Recommend per-repo with shared CI templates.

Reuben remains merge authority for all changes unless explicitly instructed otherwise.
