# Federal Readiness Audit — governance-bench

**Date:** 2026-08-26 | **Commit:** cec6c40 (fix/dedup-and-test-job) | **Epistemic state:** OBSERVED
**Rubric:** v0.1 | **Profile result:** GAP-IDENTIFIED for all profiles (mean 0.92 — lowest in fleet)

Note: Governance benchmark with authority_boundaries task fixtures. Actively being remediated (score_utils dedup refactor).

---

## Scores

| Dim | Score | Evidence |
|---|---|---|
| D1 Provenance | 1 | `tags=0`, `hasChangelog=false`. No SLSA/sign/SBOM. |
| D2 Security | 2 | `hasSecurityMd=true`, `hasDependabot=true`, `hasCodeql=1`. `mentionsThreatModel=false`. |
| D3 Tests | 1 | `testFileCount=3`. Minimal — though task fixtures have verify.py scripts. |
| D4 Docs | 1 | `readmeLines=109`, `docsFileCount=1`. Very thin. |
| D5 Release | 0 | `tags=0`, `hasChangelog=false`. No release process. |
| D6 Evidence | 0 | `evidenceFiles=0`. `hasReceiptsDir=false`. |
| D7 SBOM | 0 | Absent. |
| D8 Dep Controls | 2 | `pyproject.toml`, `floatingDepHits=0`, `hasDependabot=true`. No real lockfile. |
| D9 Reproducibility | 2 | `hasDockerfile=72` (one per task fixture). No lockfile. |
| D10 Offline | 0 | `mentionsOffline=false`. |
| D11 API/Schema | 0 | `jsonSchemaFiles=0`, `openApiFiles=0`. |
| D12 Governance | 0 | `govFiles=0`, `hasAgentsMd=false`. **No governance docs despite being a governance benchmark.** |
| D13 Vulnerability | 3 | `hasSecurityMd=true`, `hasDependabot=true`, `hasCodeql=1`. |

**Mean: 0.92**

## Critical Gaps
1. **No governance docs** (D12=0) — ironic for a governance benchmark 2. No API/schema (D11=0) 3. No release process (D5=0) 4. No evidence structure (D6=0) 5. No offline capability (D10=0) 6. SBOM absent (D7=0) 7. Minimal tests (D3=1) 8. Thin docs (D4=1)

## Remediation
**CRITICAL:** Add AGENTS.md + governance docs · Add lockfile · SBOM in CI · Expand test suite (benchmark should have golden-fixture scoring)
**HIGH:** Add API schema for task fixtures · Create release process · Add evidence structure
**MEDIUM:** Add offline capability · Document architecture
