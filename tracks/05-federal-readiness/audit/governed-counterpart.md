# Federal Readiness Audit — governed-counterpart

**Date:** 2026-08-26 | **Commit:** 1a4c17a (main) | **Epistemic state:** OBSERVED
**Rubric:** v0.1 | **Profile result:** GAP-IDENTIFIED for all profiles (mean 1.00 — second lowest)

Note: Missing basic procurement-legibility artifacts: no README, no LICENSE, no CI, no Dependabot. Has `receipts/` dir (one of 2 repos).

---

## Scores

| Dim | Score | Evidence |
|---|---|---|
| D1 Provenance | 0 | `tags=0`, `hasChangelog=false`. No SLSA/sign/SBOM. No release process at all. |
| D2 Security | 1 | `hasSecurityMd=false`. `hasGitignore=true`. `hasCi=false` — no CI at all. No CodeQL. |
| D3 Tests | 2 | `testFileCount=102`, `hasTestsDir=true`. But `hasCi=false` — tests not run automatically. |
| D4 Docs | 1 | `hasReadme=false` (**no README**), `docsFileCount=17`. `mentionsArchitecture=true`. |
| D5 Release | 0 | `tags=0`, `hasChangelog=false`, `hasCi=false`. |
| D6 Evidence | 2 | `evidenceFiles=10`, `hasReceiptsDir=true` (one of 2 repos with receipts/). |
| D7 SBOM | 0 | Absent. |
| D8 Dep Controls | 1 | `hasLockfile=false`, `hasDependabot=false`. No dependency controls. |
| D9 Reproducibility | 1 | No lockfile, no Dockerfile, no CI. |
| D10 Offline | 2 | `mentionsOffline=true`, `mentionsLocalModel=true`. Aspirational. |
| D11 API/Schema | 1 | `jsonSchemaFiles=12`. No OpenAPI, no MCP. |
| D12 Governance | 2 | `govFiles=12`, `hasAgentsMd=true`. |
| D13 Vulnerability | 0 | `hasSecurityMd=false`, `hasDependabot=false`, `hasCi=false`, `hasCodeql=0`. **Zero vulnerability handling.** |

**Mean: 1.00**

## Critical Gaps
1. **No README** (D4=1) — not procurement-legible 2. **No LICENSE** (D4) — ownership unclear 3. **No CI** (D2/D5/D13) — tests not run, no automation 4. **No SECURITY.md** (D2/D13=0) 5. No lockfile, no Dependabot (D8=1) 6. No release process (D5=0) 7. SBOM absent (D7=0)

## Remediation
**CRITICAL:** Add README + LICENSE · Add CI (run the 102 existing tests) · Add SECURITY.md · Add Dependabot · Add lockfile
**HIGH:** SBOM in CI · Add CodeQL · Create release process · Add SLSA provenance
**MEDIUM:** Demonstrate offline · Formalize API schema · Expand governance docs
