# Federal Readiness Audit — hummbl-eval

**Date:** 2026-08-26 | **Commit:** 4f008c7 (fix/ruff-errors-and-test-fixes) | **Epistemic state:** OBSERVED
**Rubric:** v0.1 | **Profile result:** GAP-IDENTIFIED for all profiles (mean 1.77)

Note: Fleet evaluation suite with golden-fixture scoring per AGENTS.md. Actively being remediated (43 ruff errors fixed on fix/ci-ubuntu-latest-and-ruff branch). **Only repo with an SBOM file.**

---

## Scores

| Dim | Score | Evidence |
|---|---|---|
| D1 Provenance | 2 | `tags=0`, `hasChangelog=true`, `sbomFiles=1` (only repo with SBOM). `ciMentionsSlsa=false`, `ciMentionsSign=false`. |
| D2 Security | 3 | `hasSecurityMd=true`, `hasDependabot=true`, `hasCodeql=1`, `mentionsThreatModel=true`. |
| D3 Tests | 3 | `testFileCount=44`, `hasCi=true`. Golden-fixture scoring per AGENTS.md. |
| D4 Docs | 2 | `readmeLines=44` (short), `docsFileCount=16`, `mentionsThreatModel=true`, `mentionsArchitecture=true`. |
| D5 Release | 1 | `tags=0`, `hasChangelog=true`. No signing. |
| D6 Evidence | 1 | `evidenceFiles=2`. `hasReceiptsDir=false`. |
| D7 SBOM | 2 | `sbomFiles=1` (only repo with any SBOM). `ciMentionsSbom=false` — not automated in CI. |
| D8 Dep Controls | 2 | `pyproject.toml` (manifest), `floatingDepHits=9`, `hasDependabot=true`. No real lockfile. |
| D9 Reproducibility | 1 | No Dockerfile, no real lockfile. 9 floating deps. |
| D10 Offline | 0 | `mentionsOffline=false`. |
| D11 API/Schema | 1 | `jsonSchemaFiles=3`. No OpenAPI. |
| D12 Governance | 2 | `govFiles=4`, `hasAgentsMd=true`. |
| D13 Vulnerability | 3 | `hasSecurityMd=true`, `hasDependabot=true`, `hasCodeql=1`. |

**Mean: 1.77**

## Critical Gaps
1. **No offline capability** (D10=0) — evals should run air-gapped 2. SBOM exists but not automated (D7=2) 3. No real lockfile + 9 floating deps (D8/D9) 4. No SLSA/sign (D1/D5) 5. Low evidence structure (D6=1) 6. No OpenAPI (D11=1)

## Remediation
**CRITICAL:** Automate SBOM generation in CI · Add lockfile (uv.lock) · Pin floating deps · Add offline eval capability
**HIGH:** Add SLSA provenance · Formalize eval API schema · Document reproducibility
**MEDIUM:** Expand evidence ledger · Add threat model docs · Create tagged release
