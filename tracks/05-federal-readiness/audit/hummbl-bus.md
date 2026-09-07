# Federal Readiness Audit — hummbl-bus

**Date:** 2026-08-26 | **Commit:** b70bf75 (fix/devin/self-hosted-runner) | **Epistemic state:** OBSERVED
**Rubric:** v0.1 | **Profile result:** GAP-IDENTIFIED for all profiles (mean 1.54)

---

## Scores

| Dim | Score | Evidence |
|---|---|---|
| D1 Provenance | 1 | `tags=1`, `hasChangelog=true`. No SLSA/sign/SBOM. |
| D2 Security | 3 | `hasSecurityMd=true`, `hasDependabot=true`, `mentionsThreatModel=true` (one of 3 repos). `hasCodeql=0`. |
| D3 Tests | 2 | `testFileCount=102`, `hasCi=true` (1 workflow). |
| D4 Docs | 2 | `readmeLines=73` (short), `docsFileCount=39`, `mentionsArchitecture=true`, `mentionsThreatModel=true`. |
| D5 Release | 1 | `tags=1`, `hasChangelog=true`. No signing. |
| D6 Evidence | 1 | `evidenceFiles=1`. `hasReceiptsDir=false`. |
| D7 SBOM | 0 | Absent. |
| D8 Dep Controls | 2 | `pyproject.toml` (manifest), `floatingDepHits=8`, `hasDependabot=true`. No real lockfile. |
| D9 Reproducibility | 1 | No Dockerfile, no real lockfile. |
| D10 Offline | 2 | `mentionsOffline=true`, `mentionsLocalModel=true`. Aspirational. |
| D11 API/Schema | 1 | `jsonSchemaFiles=0`, `openApiFiles=0`. No formal schemas. |
| D12 Governance | 2 | `govFiles=12`, `hasAgentsMd=true`. |
| D13 Vulnerability | 2 | `hasSecurityMd=true`, `hasDependabot=true`. No CodeQL. |

**Mean: 1.54**

## Critical Gaps
1. SBOM absent (D7=0) 2. No real lockfile + 8 floating deps (D8/D9) 3. No SLSA/sign (D1/D5) 4. No formal API schema (D11=1) 5. Low evidence structure (D6=1) 6. No CodeQL (D13)

## Remediation
**CRITICAL:** Add lockfile · SBOM in CI · Add CodeQL
**HIGH:** Add SLSA provenance · Formalize API schema (OpenAPI or JSON Schema for bus messages) · Pin floating deps
**MEDIUM:** Demonstrate offline · Document trust boundaries · Expand README
