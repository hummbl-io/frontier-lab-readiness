# Federal Readiness Audit — provider-governance

**Date:** 2026-08-26 | **Commit:** 804d74c (main) | **Epistemic state:** OBSERVED
**Rubric:** v0.1 | **Profile result:** GAP-IDENTIFIED for all profiles (highest mean score in fleet at 2.54, but still below threshold)

---

## Scores

| Dim | Score | Evidence |
|---|---|---|
| D1 Provenance | 2 | `hasChangelog=true`, `ciMentionsSign=true` (signing referenced in CI), but `ciMentionsSlsa=false`, `sbomFiles=0`, `tags=0`. No SLSA/in-toto/Sigstore attestations. Git history + changelog only. |
| D2 Security | 2 | `hasSecurityMd=true`, `hasDependabot=true`, `hasCodeql=1`. BUT: Stripe-related secrets found in `founder_mode/founder_mode/scripts/setup_stripe_plans.py` (secrets audit, prior sweep). 72 commits ahead of origin (unpushed). `mentionsThreatModel=false`, `mentionsTrustBoundary=false`. |
| D3 Tests | 3 | `testFileCount=853`, `hasCi=true`, `ciFileCount=30` (heaviest CI in fleet). Test volume high; failure-mode/known-answer tests not verified. |
| D4 Docs | 3 | `readmeLines=323`, `docsFileCount=300`, `mentionsArchitecture=true`. No threat model or trust boundary docs. No procurement-legibility section. |
| D5 Release | 2 | `hasChangelog=true`, `ciMentionsSign=true`. `tags=0` (no releases). No SLSA provenance, no signed artifacts verified. |
| D6 Evidence | 4 | `evidenceFiles=249`, `hasReceiptsDir=true` (only repo with receipts/ dir). Highest evidence file count in fleet. Epistemic states not verified as machine-readable. |
| D7 SBOM | 0 | `sbomFiles=0`, `ciMentionsSbom=false`. No SBOM in any format. |
| D8 Dep Controls | 3 | `uv.lock` present (real lockfile), `floatingDepHits=3` (low), `hasDependabot=true`. BUT: 16 unpinned GitHub Actions in CI workflows (CI audit finding). No vuln disclosure SLA. |
| D9 Reproducibility | 2 | `uv.lock` + `hasDockercompose=1`. No Dockerfile. Reproducibility instructions not documented. |
| D10 Offline | 2 | `mentionsOffline=true`, `mentionsLocalModel=true`. Aspirational mentions only — no demonstrated air-gap evidence. |
| D11 API/Schema | 3 | `jsonSchemaFiles=63`, `mcpFiles=1`. Strong schema presence. No OpenAPI spec. Provider replaceability not documented. |
| D12 Governance | 4 | `govFiles=271` (highest in fleet), `hasAgentsMd=true`. Extensive governance documentation. Machine-enforcement not verified. |
| D13 Vulnerability | 3 | `hasSecurityMd=true`, `hasDependabot=true`, `hasCodeql=1`. No patch SLA, no CVE monitoring process, no coordinated disclosure. |

**Mean: 2.54** (highest in fleet)

---

## Critical Gaps

1. **SBOM absent** (D7=0) — mandatory for FEDERAL-READY
2. **No release tags / signed releases** (D5=2) — 72 commits unpushed, no versioned releases
3. **Secrets in repo** (D2) — Stripe secrets in setup_stripe_plans.py; must be removed/rotated
4. **No threat model / trust boundary** (D2/D4) — required for CUI-READY
5. **No SLSA provenance** (D1=2) — build provenance not verifiable
6. **Unpinned CI actions** (D8) — 16 unpinned GitHub Actions (supply-chain risk)
7. **No demonstrated offline capability** (D10=2) — mentioned but untested

---

## Remediation Priority

**CRITICAL (do first):**
- Remove/rotate Stripe secrets from `setup_stripe_plans.py`; purge from git history if needed
- Push the 72 unpushed commits (or rebase to a clean state)
- Pin all GitHub Actions to SHAs
- Generate SBOM (CycloneDX or SPDX) in CI

**HIGH:**
- Create first tagged release with signed artifacts (Sigstore/cosign)
- Document threat model and trust boundaries
- Add SLSA provenance generation to release pipeline
- Document reproducibility instructions

**MEDIUM:**
- Demonstrate offline operation (air-gap test on Anvil)
- Add OpenAPI spec for provider interfaces
- Document patch SLA and CVE monitoring process
