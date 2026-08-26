# Federal Readiness Audit — hummbl-governance-coord-bus

**Date:** 2026-08-26 | **Commit:** 4910bf5 (fix/devin/coord-bus-mcp-write-path) | **Epistemic state:** OBSERVED
**Rubric:** v0.1 | **Profile result:** GAP-IDENTIFIED for all profiles (mean 2.15)

---

## Scores

| Dim | Score | Evidence |
|---|---|---|
| D1 Provenance | 2 | `tags=15`, `hasChangelog=true`. No SLSA/sign/SBOM. |
| D2 Security | 2 | `hasSecurityMd=true`, `hasDependabot=true`. `hasCodeql=0`. `mentionsThreatModel=false`. |
| D3 Tests | 3 | `testFileCount=207`, `hasCi=true` (6 workflows). |
| D4 Docs | 3 | `readmeLines=534`, `docsFileCount=430`, `mentionsArchitecture=true`, `mentionsNist=true`, `mentionsCmmc=true`. No threat model. |
| D5 Release | 2 | `tags=15`, `hasChangelog=true`. No signing. |
| D6 Evidence | 3 | `evidenceFiles=58`. `hasReceiptsDir=false`. |
| D7 SBOM | 0 | Absent. |
| D8 Dep Controls | 2 | `pyproject.toml,package.json` (manifests), `floatingDepHits=11`, `hasDependabot=true`. No real lockfile. |
| D9 Reproducibility | 2 | `hasDockerfile=1`, `hasDockercompose=1`. No real lockfile. |
| D10 Offline | 2 | `mentionsOffline=true`, `mentionsLocalModel=false`. Aspirational. |
| D11 API/Schema | 3 | `jsonSchemaFiles=41`, `mcpFiles=1`. No OpenAPI. |
| D12 Governance | 3 | `govFiles=49`, `hasAgentsMd=true`. |
| D13 Vulnerability | 2 | `hasSecurityMd=true`, `hasDependabot=true`. `hasCodeql=0`. |

**Mean: 2.15**

## Critical Gaps
1. SBOM absent (D7=0) 2. No real lockfile + 11 floating deps (D8/D9) 3. No CodeQL (D2/D13) 4. No threat model (D2/D4) 5. No SLSA/sign (D1/D5) 6. No demonstrated offline (D10=2)

## Remediation
**CRITICAL:** Add lockfile · SBOM in CI · Add CodeQL · Pin floating deps
**HIGH:** Add SLSA provenance · Document threat model · Demonstrate offline
**MEDIUM:** Add OpenAPI · Document patch SLA
