# Federal Readiness Audit — hummbl-governance

**Date:** 2026-08-26 | **Commit:** 88386c3 (main) | **Epistemic state:** OBSERVED
**Rubric:** v0.1 | **Profile result:** GAP-IDENTIFIED for all profiles (mean 2.15)

---

## Scores

| Dim | Score | Evidence |
|---|---|---|
| D1 Provenance | 2 | `tags=15`, `hasChangelog=true`. `ciMentionsSlsa=false`, `ciMentionsSign=false`, `sbomFiles=0`. Tags exist but no build/release provenance or signing. |
| D2 Security | 2 | `hasSecurityMd=true`, `hasDependabot=true`, `hasGitignore=true`. `hasCodeql=0`. `mentionsThreatModel=false`, `mentionsTrustBoundary=false`. No secrets found in secrets audit. |
| D3 Tests | 3 | `testFileCount=523`, `hasTestsDir=true`, `hasCi=true` (6 workflows). High test volume. |
| D4 Docs | 3 | `readmeLines=534`, `docsFileCount=439`, `mentionsArchitecture=true`, `mentionsNist=true`, `mentionsCmmc=true`. No threat model or trust boundary docs. |
| D5 Release | 2 | `tags=15`, `hasChangelog=true`. No signed releases, no SLSA provenance. |
| D6 Evidence | 3 | `evidenceFiles=108`. `hasReceiptsDir=false`. High evidence file count but no structured ledger. |
| D7 SBOM | 0 | `sbomFiles=0`, `ciMentionsSbom=false`. |
| D8 Dep Controls | 2 | `lockfiles=pyproject.toml,package.json` (manifests, not lockfiles — no poetry.lock/package-lock.json). `floatingDepHits=11`. `hasDependabot=true`. |
| D9 Reproducibility | 2 | `hasDockerfile=1`, `hasDockercompose=1`. No real lockfile. Floating deps. |
| D10 Offline | 2 | `mentionsOffline=true`, `mentionsLocalModel=false`. Aspirational. |
| D11 API/Schema | 3 | `jsonSchemaFiles=60`, `mcpFiles=2`. No OpenAPI. |
| D12 Governance | 3 | `govFiles=74`, `hasAgentsMd=true`. Strong governance docs. |
| D13 Vulnerability | 2 | `hasSecurityMd=true`, `hasDependabot=true`. `hasCodeql=0`. No patch SLA. |

**Mean: 2.15**

---

## Critical Gaps

1. **SBOM absent** (D7=0)
2. **No real lockfile** (D8=2) — pyproject.toml/package.json are manifests; 11 floating-dep hits
3. **No CodeQL** (D2) — `hasCodeql=0`
4. **No threat model / trust boundary** (D2/D4)
5. **No SLSA provenance / signed releases** (D1/D5)
6. **No demonstrated offline capability** (D10=2)

---

## Remediation Priority

**CRITICAL:** Add real lockfile (poetry.lock or uv.lock) · Generate SBOM in CI · Add CodeQL workflow
**HIGH:** Document threat model + trust boundaries · Add SLSA provenance to release · Pin floating deps
**MEDIUM:** Demonstrate offline operation · Add OpenAPI spec · Document patch SLA
