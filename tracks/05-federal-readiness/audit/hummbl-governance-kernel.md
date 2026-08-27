# Federal Readiness Audit — hummbl-governance-kernel

**Date:** 2026-08-26 | **Commit:** 4368ea4 (main) | **Epistemic state:** OBSERVED
**Rubric:** v0.1 | **Profile result:** GAP-IDENTIFIED for all profiles (mean 1.46)

Note: Mentions threat model AND trust boundary (one of only 2 repos with both). But missing basic hygiene: no SECURITY.md, no lockfile, no changelog, no tags.

---

## Scores

| Dim | Score | Evidence |
|---|---|---|
| D1 Provenance | 1 | `tags=0`, `hasChangelog=false`. No SLSA/sign/SBOM. |
| D2 Security | 1 | `hasSecurityMd=false`. `hasDependabot=true`. `hasCodeql=0`. `mentionsThreatModel=true`, `mentionsTrustBoundary=true`. Basic security hygiene missing despite threat-model awareness. |
| D3 Tests | 2 | `testFileCount=18`, `hasCi=true` (2 workflows). |
| D4 Docs | 3 | `docsFileCount=40`, `mentionsThreatModel=true`, `mentionsTrustBoundary=true`, `mentionsArchitecture=true`, `mentionsOffline=true`, `mentionsLocalModel=true`. `readmeLines=68`. |
| D5 Release | 0 | `tags=0`, `hasChangelog=false`. No release process. |
| D6 Evidence | 2 | `evidenceFiles=9`. `hasReceiptsDir=false`. |
| D7 SBOM | 0 | Absent. |
| D8 Dep Controls | 1 | `hasLockfile=false` — no lockfile. `hasDependabot=true`. |
| D9 Reproducibility | 1 | No Dockerfile, no lockfile. |
| D10 Offline | 2 | `mentionsOffline=true`, `mentionsLocalModel=true`. Aspirational. |
| D11 API/Schema | 2 | `jsonSchemaFiles=54`. No OpenAPI, no MCP. |
| D12 Governance | 3 | `govFiles=29`, `hasAgentsMd=true`. |
| D13 Vulnerability | 1 | `hasSecurityMd=false`. `hasDependabot=true`. `hasCodeql=0`. |

**Mean: 1.46**

## Critical Gaps
1. **No SECURITY.md** (D2=1, D13=1) 2. No lockfile (D8=1) 3. No release process (D5=0) 4. SBOM absent (D7=0) 5. No CodeQL (D2/D13) 6. No SLSA/sign (D1)

## Remediation
**CRITICAL:** Add SECURITY.md · Add lockfile · Add CodeQL · SBOM in CI
**HIGH:** Create release process · Add SLSA provenance · Capitalize on threat-model/trust-boundary awareness by formalizing them
**MEDIUM:** Demonstrate offline · Add OpenAPI · Expand tests
