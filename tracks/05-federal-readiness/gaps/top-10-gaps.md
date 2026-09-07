# Top 10 Highest-Value Federal Readiness Gaps

**Date:** 2026-08-26
**Source:** `audit/ROLLUP.md` (10 repos audited against Rubric v0.1)
**Classification domains:** SECURITY · EVIDENCE · REPRODUCIBILITY · INTEROPERABILITY · DDIL · DOCUMENTATION · SUPPLY_CHAIN · AUTHORITY · OPERATIONS · PROCUREMENT
**Epistemic state:** OBSERVED (all gaps directly evidenced in audit probes)

---

## Summary

| # | Gap | Domain | Severity | Repos affected | Standard |
|---|---|---|---|---|---|
| 1 | No SBOMs anywhere | SUPPLY_CHAIN | CRITICAL | 9/10 | NIST SSDF PS.1, EO 14028 |
| 2 | No signed releases / SLSA provenance | SUPPLY_CHAIN + EVIDENCE | CRITICAL | 10/10 | SLSA, NIST SSDF PS.2, in-toto |
| 3 | No lockfiles + floating deps | REPRODUCIBILITY + SUPPLY_CHAIN | CRITICAL | 7/10 | NIST SSDF PS.3, SLSA |
| 4 | No demonstrated air-gap capability | DDIL | CRITICAL | 10/10 | DoD DDIL, NIST SP 800-189 |
| 5 | No threat models / trust boundaries | SECURITY + DOCUMENTATION | HIGH | 8/10 | NIST SSDF PO.5, NIST 800-171 |
| 6 | No OpenAPI specs / vendor-neutral interfaces | INTEROPERABILITY | HIGH | 10/10 | NIST AI RMF, DoD Zero Trust |
| 7 | No machine-readable claims/evidence ledger | EVIDENCE | HIGH | 10/10 | NIST AI RMF MEASURE, OpenLineage |
| 8 | No vulnerability disclosure SLA / CVE process | SECURITY + OPERATIONS | HIGH | 10/10 | NIST SSDF RV.1, CISA SBOM |
| 9 | provider-governance secrets + 72 unpushed | SECURITY + OPERATIONS | CRITICAL | 1 repo | NIST SSDF PO.5, 800-171 3.13 |
| 10 | governed-counterpart not procurement-legible | PROCUREMENT + DOCUMENTATION | HIGH | 1 repo | NIST SSDF, FAR 52.227 |

---

## Gap 1 — No SBOMs anywhere

**Domain:** SUPPLY_CHAIN
**Severity:** CRITICAL
**Repos affected:** 9 of 10 (only `hummbl-eval` has 1 SBOM file, not automated)
**Evidence:** `audit-probes.json` — `sbomFiles=0` for 9 repos; `ciMentionsSbom=false` for all 10
**Standard:** NIST SSDF SP 800-218 PS.1 (Protect Software); EO 14028 §4(d)(iii) (SBOM requirement for federal software); NTIA SBOM minimum elements
**Why it matters:** Federal procurement of software requires an SBOM. Without it, HUMMBL cannot be delivered to any federal customer. This is the single highest-leverage remediation: one CI integration (syft/cyclonedx) closes it across the fleet.
**Remediation:** Add `syft` or `cyclonedx` SBOM generation step to each repo's release CI workflow. Output SPDX or CycloneDX format. Attach to GitHub Release artifacts.
**Mandatory for:** FEDERAL-READY, CUI-READY, DOD-READY

---

## Gap 2 — No signed releases / SLSA provenance

**Domain:** SUPPLY_CHAIN + EVIDENCE
**Severity:** CRITICAL
**Repos affected:** 10 of 10
**Evidence:** `ciMentionsSlsa=false` all 10; `ciMentionsSign=false` for 9 (only `provider-governance` mentions signing); `tags=0` for 7 repos
**Standard:** SLSA (Supply-chain Levels for Software Artifacts) Build Level ≥2; NIST SSDF PS.2 (Verify Software Integrity); Sigstore/cosign for signing; in-toto for attestation
**Why it matters:** Federal evaluators cannot independently verify that a HUMMBL release artifact was built from the claimed source. "Latest main branch" is not a verifiable release.
**Remediation:** Adopt SLSA GitHub Actions generator. Sign release artifacts with Sigstore/cosign. Generate in-toto attestations. Publish provenance alongside releases.
**Mandatory for:** FEDERAL-READY, CUI-READY, DOD-READY

---

## Gap 3 — No lockfiles + floating dependencies

**Domain:** REPRODUCIBILITY + SUPPLY_CHAIN
**Severity:** CRITICAL
**Repos affected:** 7 of 10 have no real lockfile (`apex-nexus`, `hummbl-governance-kernel`, `governed-counterpart` have none; `hummbl-governance`, `hummbl-bus`, `hummbl-governance-coord-bus`, `hummbl-eval` have manifests only). Floating-dep hits: 11, 11, 9, 8, 3, 2.
**Evidence:** `audit-probe.json` — `hasLockfile=false` for 3 repos; `lockfiles=pyproject.toml` (manifest not lockfile) for 4 more; `floatingDepHits` >0 for 6 repos
**Standard:** NIST SSDF PS.3 (Control Software); SLSA Source integrity; NIST SP 800-218 PW.4.2 (pinned dependencies)
**Why it matters:** Independent evaluators cannot reproduce builds. Floating dependencies mean the software that runs today may differ from what runs tomorrow without any code change. This is a supply-chain attack vector.
**Remediation:** Generate `uv.lock` or `poetry.lock` for Python repos; `package-lock.json` for Node. Enforce lockfile in CI (fail if drift). Pin all dependencies to exact versions. Add minimum-release-age policy (≥7 days).
**Mandatory for:** FEDERAL-READY, CUI-READY, DOD-READY

---

## Gap 4 — No demonstrated air-gap capability

**Domain:** DDIL (Denied, Disrupted, Intermittent, Limited)
**Severity:** CRITICAL
**Repos affected:** 10 of 10 (7 mention offline in docs; 0 have demonstrated evidence)
**Evidence:** `mentionsOffline=true` for 7 repos but no test fixtures, no offline test results, no air-gap conformance evidence
**Standard:** DoD DDIL operating concept; NIST SP 800-189 (resilient edge); DoD JADC2 contested connectivity; Military Acceptance Standard §9 Air-Gap Proof Track (Levels 0-5)
**Why it matters:** Reuben specifically wants demonstrable air-gappable capability. This is a first-class proof track and a differentiator for DoD/DARPA/DIU funding (disconnected AI, edge inference, contested connectivity are explicit solicitation themes). No evidence = no claim.
**Remediation:** Build Air-Gap Conformance Profile (Levels 0-5). Run repeatable offline tests on Anvil. Record evidence per component. Start with `hummbl-governance-kernel` and `hummbl-bus` (both mention local models).
**Mandatory for:** DISCONNECTED HUMMBL profile; differentiator for DOD-READY

---

## Gap 5 — No threat models / trust boundaries

**Domain:** SECURITY + DOCUMENTATION
**Severity:** HIGH
**Repos affected:** 8 of 10 lack threat models; 8 of 10 lack trust boundaries (only `hummbl-bus`, `hummbl-eval` mention threat models; only `hummbl-security-auditor`, `hummbl-governance-kernel` mention trust boundaries)
**Evidence:** `mentionsThreatModel=false` for 8 repos; `mentionsTrustBoundary=false` for 8 repos
**Standard:** NIST SSDF PO.5 (Protect from Unauthorized Access — threat modeling); NIST SP 800-171 §3.1 (access control / trust boundaries); NIST AI RMF MAP 1.6 (threat modeling for AI systems)
**Why it matters:** Security without a threat model is theater. Federal security assessors expect a documented threat model and trust boundary diagram. CUI-READY requires this.
**Remediation:** Write a STRIDE or PASTA threat model for each core repo. Document trust boundaries (where data crosses from PUBLIC to INTERNAL to FCI to CUI). Map to NIST 800-171 control families.
**Mandatory for:** CUI-READY, DOD-READY

---

## Gap 6 — No OpenAPI specs / vendor-neutral interfaces

**Domain:** INTEROPERABILITY
**Severity:** HIGH
**Repos affected:** 10 of 10 (`openApiFiles=0` across all)
**Evidence:** `openApiFiles=0` all 10; `jsonSchemaFiles>0` in 8 (partial — schemas exist but no API contract)
**Standard:** NIST AI RMF (interoperability); DoD Zero Trust architecture (standardized interfaces); OpenAPI 3.x; JSON Schema; MCP where applicable
**Why it matters:** Federal systems integration requires documented APIs. JSON Schema for data is good but insufficient — the API contract (endpoints, methods, auth, error responses) must be formal. Vendor lock-in is a procurement red flag.
**Remediation:** Write OpenAPI 3.x specs for each repo's primary API. Document provider replaceability (model providers, infrastructure providers). Build protocol adapters where external standards exist.
**Mandatory for:** FEDERAL-READY; important for DOD-READY

---

## Gap 7 — No machine-readable claims/evidence ledger

**Domain:** EVIDENCE
**Severity:** HIGH
**Repos affected:** 10 of 10 (evidence files exist in volume but no structured ledger with epistemic states)
**Evidence:** `evidenceFiles>0` in 9 repos (up to 249) but no machine-readable ledger; `hasReceiptsDir=true` only in `provider-governance` and `governed-counterpart`; no OBSERVED/INFERRED/CLAIMED/UNKNOWN epistemic states enforced
**Standard:** NIST AI RMF MEASURE function (measure, track, document); OpenLineage for execution provenance; Military Acceptance Standard §8 (20 required evidence artifacts)
**Why it matters:** A polished README is not evidence. Federal evaluators need a structured, machine-readable claims ledger where each claim has an evidence path, provenance, scope, limitations, and verification method. File volume ≠ evidence quality.
**Remediation:** Build a claims/evidence ledger format (JSON Schema). Each claim: ID, status, evidence source, provenance, scope, limitations, verification method, epistemic state. Generate execution receipts. Map to OpenLineage.
**Mandatory for:** FEDERAL-READY, CUI-READY, DOD-READY

---

## Gap 8 — No vulnerability disclosure SLA / CVE process

**Domain:** SECURITY + OPERATIONS
**Severity:** HIGH
**Repos affected:** 10 of 10 (9 have SECURITY.md but none have patch SLA, CVE monitoring process, or coordinated disclosure)
**Evidence:** `hasSecurityMd=true` for 9; `hasCodeql=1` for 7; `hasDependabot=true` for 9; but no documented SLA, no CVE monitoring process, no coordinated disclosure (CNA-ready)
**Standard:** NIST SSDF RV.1 (Respond to Vulnerability Reports); CISA Vulnerability Disclosure Program; CISA SBOM sharing; ISO 29147 (vulnerability disclosure)
**Why it matters:** Federal customers require a documented vulnerability response process. Having SECURITY.md is necessary but insufficient — the SLA, escalation, and patch process must be defined.
**Remediation:** Document patch SLA (e.g., critical 7 days, high 30 days, medium 90 days). Add automated CVE monitoring (Dependabot + OSV). Document coordinated disclosure process. Publish security advisories.
**Mandatory for:** FEDERAL-READY, CUI-READY, DOD-READY

---

## Gap 9 — provider-governance secrets exposure + 72 unpushed commits

**Domain:** SECURITY + OPERATIONS
**Severity:** CRITICAL
**Repos affected:** 1 (`provider-governance` — the highest-risk repo in the fleet)
**Evidence:** Stripe-related secrets found in `founder_mode/founder_mode/scripts/setup_stripe_plans.py` (secrets audit); 72 commits ahead of origin (unpushed); 16 unpinned GitHub Actions in CI
**Standard:** NIST SSDF PO.5 (Protect from Unauthorized Access); NIST SP 800-171 §3.13 (network security / secrets); OWASP A02:2021 (Cryptographic Failures)
**Why it matters:** Secrets in a repo are an active security incident. 72 unpushed commits mean the canonical state is not on the remote — a provenance and operations failure. This is the highest-risk single-repo finding.
**Remediation:** Remove/rotate Stripe secrets. Purge from git history if needed (git filter-repo). Push the 72 commits (or rebase to clean state). Pin all 16 GitHub Actions to SHAs.
**Mandatory for:** Any profile — this is a blocking security issue

---

## Gap 10 — governed-counterpart not procurement-legible

**Domain:** PROCUREMENT + DOCUMENTATION
**Severity:** HIGH
**Repos affected:** 1 (`governed-counterpart`)
**Evidence:** `hasReadme=false`, `hasLicense=false`, `hasCi=false`, `hasDependabot=false`, `hasSecurityMd=false`, `tags=0`, `hasLockfile=false`. Has 102 test files but no CI to run them.
**Standard:** NIST SSDF (documentation); FAR 52.227 (software rights); Military Acceptance Standard §3 PROCUREMENT LEGIBILITY
**Why it matters:** A federal evaluator looking at this repo cannot determine who owns it, what license applies, how to deploy it, or whether it works. This is the canonical "not procurement-legible" case. It also has 102 tests that never run — wasted validation capacity.
**Remediation:** Add README (architecture, deploy, test, limitations). Add LICENSE. Add CI (run the 102 existing tests). Add Dependabot. Add lockfile. Add SECURITY.md.
**Mandatory for:** PUBLIC HUMMBL (this repo is currently below PUBLIC)

---

## Domain Rollup

| Domain | Gaps | Severity |
|---|---|---|
| SUPPLY_CHAIN | 1, 2, 3 | CRITICAL ×3 |
| DDIL | 4 | CRITICAL |
| SECURITY | 5, 8, 9 | HIGH + HIGH + CRITICAL |
| EVIDENCE | 2, 7 | CRITICAL + HIGH |
| REPRODUCIBILITY | 3 | CRITICAL |
| INTEROPERABILITY | 6 | HIGH |
| DOCUMENTATION | 5, 10 | HIGH + HIGH |
| OPERATIONS | 8, 9 | HIGH + CRITICAL |
| PROCUREMENT | 10 | HIGH |

**AUTHORITY** — no gap identified as top-10; D12 Governance is the fleet's strongest dimension (mean 2.3). Authority model documentation is a relative strength. Machine-enforcement is a future improvement but not a top-10 gap.

---

## Next Steps

- `crosswalks/` — map each gap to the full set of applicable NIST/DoD standards with APPLICABLE/ADJACENT/NOT APPLICABLE/FUTURE classification
- `roadmap/remediation-roadmap.md` — sequence remediation with mandatory-vs-benchmark separation and effort estimates
