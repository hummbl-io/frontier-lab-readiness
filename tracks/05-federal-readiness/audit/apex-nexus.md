# Federal Readiness Audit — apex-nexus

**Date:** 2026-08-26 | **Commit:** 38b6647 (feat/qwen-27b-eval-judge) | **Epistemic state:** OBSERVED
**Rubric:** v0.1 | **Profile result:** GAP-IDENTIFIED for all profiles (mean 2.00)

Note: repo is the mesh junction for rules, skills, contracts, agents, and CI. Per `AGENTS.md`: 753 skills, 189 rules, 124 agent definitions, governed-agent verifier tests, fleet eval suite.

---

## Scores

| Dim | Score | Evidence |
|---|---|---|
| D1 Provenance | 1 | `tags=0`, `hasChangelog=true`. `ciMentionsSlsa=false`, `ciMentionsSign=false`, `sbomFiles=0`. No releases at all. |
| D2 Security | 3 | `hasSecurityMd=true`, `hasDependabot=true`, `hasCodeql=1`. `mentionsThreatModel=false`, `mentionsTrustBoundary=false`. |
| D3 Tests | 3 | `testFileCount=141`, `hasCi=true` (11 workflows). Verifier tests + fleet eval suite per AGENTS.md. |
| D4 Docs | 3 | `readmeLines=116`, `docsFileCount=841` (largest doc set in fleet). `mentionsArchitecture=true`, `mentionsNist=true`, `mentionsCmmc=true`. No threat model. |
| D5 Release | 1 | `tags=0`, `hasChangelog=true`. No signed releases, no SLSA. |
| D6 Evidence | 3 | `evidenceFiles=152`. `hasReceiptsDir=false`. High evidence file count. |
| D7 SBOM | 0 | `sbomFiles=0`, `ciMentionsSbom=false`. |
| D8 Dep Controls | 1 | `hasLockfile=false` — **no lockfile at all**. `hasDependabot=true`. `floatingDepHits=0` (no manifest to scan). This is a critical reproducibility gap. |
| D9 Reproducibility | 1 | No lockfile, no Dockerfile. Cannot reproduce. |
| D10 Offline | 2 | `mentionsOffline=true`, `mentionsLocalModel=true`. Aspirational. |
| D11 API/Schema | 2 | `jsonSchemaFiles=33`. No OpenAPI, no MCP config. |
| D12 Governance | 3 | `govFiles=107`, `hasAgentsMd=true`. Strong governance surface (124 agent definitions, contracts). |
| D13 Vulnerability | 3 | `hasSecurityMd=true`, `hasDependabot=true`, `hasCodeql=1`. |

**Mean: 2.00**

---

## Critical Gaps

1. **No lockfile at all** (D8=1) — reproducibility broken; cannot pin dependencies
2. **SBOM absent** (D7=0)
3. **No releases / tags** (D5=1) — `tags=0`
4. **No SLSA provenance / signed releases** (D1/D5)
5. **No threat model** (D2/D4) — despite 841 doc files
6. **No demonstrated offline capability** (D10=2)

---

## Remediation Priority

**CRITICAL:** Add lockfile (uv.lock or poetry.lock) · Generate SBOM in CI · Create first tagged release
**HIGH:** Add SLSA provenance · Document threat model · Pin all CI actions to SHAs
**MEDIUM:** Demonstrate offline operation · Add OpenAPI spec for verifier/eval APIs
