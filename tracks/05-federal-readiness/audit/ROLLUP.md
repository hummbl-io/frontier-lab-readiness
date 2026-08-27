# HUMMBL Federal Readiness Audit — Rollup v0.1

**Date:** 2026-08-26
**Rubric:** `rubric/federal-readiness-scoring-rubric-v0.1.md` (v0.1, 13 dimensions, 0-4 scale)
**Repos audited:** 10 (most strategically important — core governance, runtime, security, eval, agent systems)
**Method:** Automated probing (`audit-federal-readiness.ps1`) + manual scoring with evidence citation. Epistemic state: **OBSERVED** for all probe-derived scores (directly inspected filesystem/CI config).

---

## Score Matrix

Scale: 0 ABSENT · 1 AD HOC · 2 DEFINED · 3 MANAGED · 4 OPTIMIZING

| Repo | D1 Prov | D2 Sec | D3 Test | D4 Docs | D5 Rel | D6 Evid | D7 SBOM | D8 Dep | D9 Repro | D10 Offline | D11 API | D12 Gov | D13 Vuln | **Mean** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hummbl-governance | 2 | 2 | 3 | 3 | 2 | 3 | 0 | 2 | 2 | 2 | 3 | 3 | 2 | **2.15** |
| hummbl-bus | 1 | 3 | 2 | 2 | 1 | 1 | 0 | 2 | 1 | 2 | 1 | 2 | 2 | **1.54** |
| apex-nexus | 1 | 3 | 3 | 3 | 1 | 3 | 0 | 1 | 1 | 2 | 2 | 3 | 3 | **2.00** |
| provider-governance | 2 | 2 | 3 | 3 | 2 | 4 | 0 | 3 | 2 | 2 | 3 | 4 | 3 | **2.54** |
| hummbl-security-auditor | 1 | 3 | 2 | 2 | 1 | 1 | 0 | 2 | 1 | 0 | 1 | 1 | 3 | **1.38** |
| governance-bench | 1 | 2 | 1 | 1 | 0 | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 3 | **0.92** |
| hummbl-eval | 2 | 3 | 3 | 2 | 1 | 1 | 2 | 2 | 1 | 0 | 1 | 2 | 3 | **1.77** |
| hummbl-governance-coord-bus | 2 | 2 | 3 | 3 | 2 | 3 | 0 | 2 | 2 | 2 | 3 | 3 | 2 | **2.15** |
| hummbl-governance-kernel | 1 | 1 | 2 | 3 | 0 | 2 | 0 | 1 | 1 | 2 | 2 | 3 | 1 | **1.46** |
| governed-counterpart | 0 | 1 | 2 | 1 | 0 | 2 | 0 | 1 | 1 | 2 | 1 | 2 | 0 | **1.00** |
| **Dimension mean** | **1.3** | **2.2** | **2.4** | **2.3** | **1.0** | **2.0** | **0.2** | **1.8** | **1.4** | **1.4** | **1.7** | **2.3** | **2.2** | — |

---

## Dimension-Level Findings

### D7 SBOM — Fleet-wide critical gap (mean 0.2)

**OBSERVED:** 9 of 10 repos have zero SBOM files. Only `hummbl-eval` has 1 SBOM file, and its CI does not mention SBOM generation (`ciMentionsSbom=false`). No repo generates SBOMs automatically per release. No repo uses SPDX or CycloneDX in CI.

**Impact:** This is the single weakest dimension across the fleet. Federal supply-chain requirements (EO 14028, NIST SSDF PS.1, DoD software factory guidance) expect SBOMs for delivered software. This is a **mandatory** gap for FEDERAL-READY and above.

### D5 Release Process — Weak (mean 1.0)

**OBSERVED:** Only `hummbl-governance` and `hummbl-governance-coord-bus` have tags (15 each). 7 of 10 repos have zero release tags. No repo has signed releases (`ciMentionsSign=false` except `provider-governance` which mentions signing). No repo has SLSA provenance (`ciMentionsSlsa=false` across all 10). Only `provider-governance` has a `receipts/` directory.

**Impact:** "Latest" is the only reproducible state for most repos. Federal procurement requires immutable, versioned, verifiable releases. **Mandatory** gap.

### D1 Provenance — Weak (mean 1.3)

**OBSERVED:** No repo has SLSA provenance, in-toto layouts, or Sigstore signatures in CI (`ciMentionsSlsa=false` all 10). Provenance is git-history-only for most repos. `provider-governance` mentions signing in CI but does not generate provenance attestations.

**Impact:** Federal evaluators cannot independently verify build provenance. **Mandatory** gap for FEDERAL-READY+.

### D9 Reproducibility — Weak (mean 1.4)

**OBSERVED:** Only `provider-governance` has a real lockfile (`uv.lock`). `apex-nexus`, `hummbl-governance-kernel`, and `governed-counterpart` have **no lockfile at all**. Several repos have `pyproject.toml`/`package.json` (manifests, not lockfiles). `governance-bench` has 72 Dockerfiles (one per task fixture) but no lockfile. Floating-dependency hits: `hummbl-governance` (11), `hummbl-governance-coord-bus` (11), `hummbl-eval` (9), `hummbl-bus` (8).

**Impact:** Independent evaluators cannot reproduce builds. **Mandatory** gap.

### D10 Offline / DDIL — Weak (mean 1.4)

**OBSERVED:** 7 of 10 repos mention offline/air-gap/DDIL in docs. 5 mention local models. But no repo has demonstrated evidence of air-gapped operation — mentions are aspirational, not tested. `hummbl-security-auditor`, `governance-bench`, and `hummbl-eval` do not mention offline at all.

**Impact:** Reuben specifically wants demonstrable air-gappable capability. This is a first-class proof track with zero current evidence. **Critical** gap for DISCONNECTED HUMMBL profile.

### D8 Dependency Controls — Mixed (mean 1.8)

**OBSERVED:** 9 of 10 repos have Dependabot. 3 repos have no lockfile. Floating dependencies present in 6 repos. From the CI audit dimension: `provider-governance` had 16 unpinned GitHub Actions, `HUMMBL-Unified-Tier-Framework` had 11 unpinned (CI workflow lint findings). No repo has a documented vulnerability disclosure SLA or minimum-release-age policy.

**Impact:** Supply-chain attack surface is unmanaged. **Mandatory** gap for FEDERAL-READY+.

### D11 API/Schema Maturity — Mixed (mean 1.7)

**OBSERVED:** Strong JSON Schema presence in governance repos (`hummbl-governance` 60, `provider-governance` 63, `hummbl-governance-coord-bus` 41, `hummbl-governance-kernel` 54). MCP config present in 4 repos. But **zero repos have OpenAPI specs**. No repo documents vendor-neutral interface contracts or provider replaceability formally.

**Impact:** Interoperability is partial. **Important** gap for FEDERAL-READY.

### D2 Security — Moderate (mean 2.2)

**OBSERVED:** 9 of 10 repos have SECURITY.md (all except `hummbl-governance-kernel`). 7 of 10 have CodeQL. Only `hummbl-bus`, `hummbl-eval`, and `hummbl-governance-kernel` mention threat models. Only `hummbl-security-auditor` and `hummbl-governance-kernel` mention trust boundaries. From the secrets audit: `provider-governance` had Stripe-related secrets in `setup_stripe_plans.py`; `pliny-lab` had a `.env` file (since deleted and pushed).

**Impact:** Security is ad hoc to defined, not managed. Threat modeling is largely absent. **Mandatory** gap for CUI-READY+.

### D12 Governance — Strongest dimension (mean 2.3)

**OBSERVED:** Governance files are abundant (`provider-governance` 271, `apex-nexus` 107, `hummbl-governance` 74, `hummbl-governance-coord-bus` 49, `hummbl-governance-kernel` 29). 9 of 10 repos have AGENTS.md. This is HUMMBL's strongest dimension — appropriate, given HUMMBL is a governed agent system.

**Impact:** Governance is a relative strength but authority models are documented, not machine-enforced. No repo maps to NIST 800-207 Zero Trust.

### D3 Tests — Moderate (mean 2.4)

**OBSERVED:** Test file counts vary widely (`provider-governance` 853, `hummbl-governance` 523, `hummbl-governance-coord-bus` 207, `governed-counterpart` 102, `hummbl-bus` 102, `apex-nexus` 141; but `governance-bench` 3, `hummbl-governance-kernel` 18, `hummbl-security-auditor` 21). All repos with CI run tests. Failure-mode tests and known-answer tests are not consistently present.

### D4 Docs — Moderate (mean 2.3)

**OBSERVED:** `apex-nexus` has 841 doc files, `hummbl-governance` 439, `hummbl-governance-coord-bus` 430, `provider-governance` 300. But threat models and trust boundaries are mentioned in only 3 and 2 repos respectively. No repo has a procurement-legibility section. `governed-counterpart` has no README.

### D6 Evidence — Moderate (mean 2.0)

**OBSERVED:** `provider-governance` has 249 evidence files + `receipts/` dir. `apex-nexus` 152, `hummbl-governance` 108, `hummbl-governance-coord-bus` 58. But `governance-bench` and `hummbl-security-auditor` have zero. No repo has a machine-readable claims/evidence ledger with epistemic states.

### D13 Vulnerability Handling — Moderate (mean 2.2)

**OBSERVED:** 9 of 10 repos have SECURITY.md. 7 have CodeQL. 9 have Dependabot. But no repo has a documented patch SLA, CVE monitoring with automated remediation, or coordinated disclosure process. `governed-counterpart` has none of these.

---

## Profile Readiness Labels

A repo earns a profile label only when **all** critical dimensions meet threshold (≥3 for critical, ≥2 for important). Otherwise: **GAP-IDENTIFIED**.

| Repo | PUBLIC | FEDERAL-READY | CUI-READY | DOD-READY | DISCONNECTED |
|---|---|---|---|---|---|
| hummbl-governance | GAP (D2=2) | GAP (D1,D5,D7,D8<3) | GAP | GAP | GAP (D10=2) |
| hummbl-bus | GAP (D2=3,D3=2) | GAP (D1,D5,D6,D7,D8,D11<3) | GAP | GAP | GAP |
| apex-nexus | GAP (D8=1) | GAP (D1,D5,D7,D8,D9<3) | GAP | GAP | GAP |
| provider-governance | GAP (D2=2) | GAP (D1,D5,D7,D9<3) | GAP (D7,D10<3) | GAP | GAP |
| hummbl-security-auditor | GAP (D3=2) | GAP (D1,D5,D6,D7,D9,D10,D11,D12<3) | GAP | GAP | GAP (D10=0) |
| governance-bench | GAP (D2=2,D3=1) | GAP (D1,D3,D4,D5,D6,D7,D10,D11,D12<3) | GAP | GAP | GAP (D10=0) |
| hummbl-eval | GAP (D8=2) | GAP (D1,D5,D6,D7,D9,D10,D11<3) | GAP | GAP | GAP (D10=0) |
| hummbl-governance-coord-bus | GAP (D2=2) | GAP (D1,D5,D7,D8,D9<3) | GAP | GAP | GAP |
| hummbl-governance-kernel | GAP (D2=1) | GAP (D1,D2,D5,D7,D8,D9,D13<3) | GAP | GAP | GAP |
| governed-counterpart | GAP (D2=1) | GAP (D1,D2,D4,D5,D7,D8,D9,D11,D13<3) | GAP | GAP | GAP |

**Result: 0 of 10 repos meet any conformance profile above PUBLIC.** Every repo is GAP-IDENTIFIED for FEDERAL-READY and above. The fleet is currently at **PUBLIC HUMMBL** maturity (and several repos are below PUBLIC for security/deps).

---

## Per-Repo Audit Files

Detailed per-repo scores with evidence citations:

- `audit/hummbl-governance.md`
- `audit/hummbl-bus.md`
- `audit/apex-nexus.md`
- `audit/provider-governance.md`
- `audit/hummbl-security-auditor.md`
- `audit/governance-bench.md`
- `audit/hummbl-eval.md`
- `audit/hummbl-governance-coord-bus.md`
- `audit/hummbl-governance-kernel.md`
- `audit/governed-counterpart.md`

Machine-readable probe data: `audit/audit-probes.json`, `audit/audit-probes.csv`

---

## Highest-Value Gaps (preview — full analysis in `gaps/top-10-gaps.md`)

1. **No SBOMs anywhere** (D7, fleet-wide) — 9/10 repos have zero SBOM
2. **No signed releases or SLSA provenance** (D1/D5, fleet-wide) — 0/10 have Sigstore/SLSA
3. **No lockfiles in 3 repos + floating deps in 6** (D8/D9) — reproducibility broken
4. **No demonstrated air-gap capability** (D10, fleet-wide) — aspirational only
5. **No threat models or trust boundaries** (D2/D4, 8/10 repos) — security is ad hoc
6. **No OpenAPI specs** (D11, fleet-wide) — interoperability partial
7. **No machine-readable claims/evidence ledger** (D6) — evidence is file-volume, not structured
8. **No vulnerability disclosure SLA / CVE process** (D13) — reactive only
9. **provider-governance secrets exposure + 72 unpushed commits** (D2) — highest-risk repo
10. **governed-counterpart has no README, no LICENSE, no CI** (D2/D4/D5) — not procurement-legible

---

## Next Steps

1. `gaps/top-10-gaps.md` — classify each gap by domain (SECURITY/EVIDENCE/REPRODUCIBILITY/...)
2. `crosswalks/` — map each gap to concrete NIST/DoD standards
3. `roadmap/remediation-roadmap.md` — evidence-backed remediation with mandatory-vs-benchmark separation
4. `air-gap/conformance-profile.md` — Levels 0-5 + Anvil test plan
5. `funding/opportunity-scan.md` — federal funding pathways
6. `evidence-package/template.md` — 20-artifact package template
