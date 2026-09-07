# Federal Readiness Audit — hummbl-security-auditor

**Date:** 2026-08-26 | **Commit:** 46e0431 (fix/stop-swallowing-test-failures) | **Epistemic state:** OBSERVED
**Rubric:** v0.1 | **Profile result:** GAP-IDENTIFIED for all profiles (mean 1.38)

Note: Ironic that the security auditor repo itself scores low on security dimensions. Actively being remediated (fix/stop-swallowing-test-failures branch).

---

## Scores

| Dim | Score | Evidence |
|---|---|---|
| D1 Provenance | 1 | `tags=0`, `hasChangelog=true`. No SLSA/sign/SBOM. |
| D2 Security | 3 | `hasSecurityMd=true`, `hasDependabot=true`, `hasCodeql=1`, `mentionsTrustBoundary=true` (one of 2 repos). `mentionsThreatModel=false`. |
| D3 Tests | 2 | `testFileCount=21`, `hasCi=true` (2 workflows). |
| D4 Docs | 2 | `readmeLines=139`, `docsFileCount=12`, `mentionsTrustBoundary=true`, `mentionsArchitecture=true`. Thin doc set. |
| D5 Release | 1 | `tags=0`, `hasChangelog=true`. No signing. |
| D6 Evidence | 1 | `evidenceFiles=0`. `hasReceiptsDir=false`. |
| D7 SBOM | 0 | Absent. |
| D8 Dep Controls | 2 | `pyproject.toml` (manifest), `floatingDepHits=2`, `hasDependabot=true`. No real lockfile. |
| D9 Reproducibility | 1 | No Dockerfile, no real lockfile. |
| D10 Offline | 0 | `mentionsOffline=false`, `mentionsLocalModel=false`. **No offline capability or mention.** |
| D11 API/Schema | 1 | `jsonSchemaFiles=1`. No OpenAPI. |
| D12 Governance | 1 | `govFiles=3`, `hasAgentsMd=true`. Minimal governance docs. |
| D13 Vulnerability | 3 | `hasSecurityMd=true`, `hasDependabot=true`, `hasCodeql=1`. |

**Mean: 1.38**

## Critical Gaps
1. **No offline capability** (D10=0) — only repo with zero mention 2. SBOM absent (D7=0) 3. No real lockfile (D8/D9) 4. No evidence structure (D6=1) 5. Minimal governance docs (D12=1) 6. No SLSA/sign (D1/D5)

## Remediation
**CRITICAL:** Add lockfile · SBOM in CI · Add offline capability (security auditing should work air-gapped)
**HIGH:** Add SLSA provenance · Expand governance docs · Document threat model · Formalize API schema
**MEDIUM:** Expand test suite · Add evidence ledger
