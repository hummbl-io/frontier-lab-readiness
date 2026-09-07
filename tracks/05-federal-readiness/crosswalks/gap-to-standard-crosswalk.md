# HUMMBL → Federal/DoD Standard Crosswalk

**Date:** 2026-08-26
**Source:** `gaps/top-10-gaps.md`, Military Acceptance Standard §7 Priority Research Track
**Classification:** APPLICABLE / ADJACENT / NOT APPLICABLE / FUTURE

This crosswalk maps HUMMBL's 10 highest-value gaps to concrete U.S. federal and DoD standards. It does not mechanically claim all are applicable — each is classified with rationale.

---

## Standards Inventory

| Standard | Full Name | Relevance to HUMMBL |
|---|---|---|
| NIST SSDF | SP 800-218 Secure Software Development Framework | Core — secure SDLC practices |
| NIST SP 800-171 | Protecting CUI in Nonfederal Systems | CUI-READY profile boundary |
| NIST SP 800-171A | Assessment for 800-171 | CUI assessment procedures |
| NIST AI RMF | AI Risk Management Framework (SP 800-600) | AI-specific governance, mapping, measuring |
| NIST AI Gen Profile | Generative AI Profile | LLM-specific controls |
| NIST CSF | Cybersecurity Framework 2.0 | General cybersecurity baseline |
| NIST SP 800-207 | Zero Trust Architecture | Trust boundary / authority model |
| NIST SP 800-189 | Resilient Edge / DNS | DDIL / edge operations |
| FIPS 140-3 | Cryptographic Module Validation | If crypto modules used |
| CISA Secure by Design | Secure by Design principles | Voluntary but expected |
| DoD Zero Trust | Zero Trust Reference Architecture | DOD-READY |
| CMMC | Cybersecurity Maturity Model Certification | DOD-READY (if handling CUI) |
| RMF | Risk Management Framework (DoD 8510.01) | DOD-READY authorization |
| DISA STIGs | Security Technical Implementation Guides | If deployed on DoD infra |
| DoD DevSecOps | DevSecOps Reference Design | Software factory guidance |
| EO 14028 | Executive Order on Cybersecurity | SBOM + supply-chain requirements |
| SLSA | Supply-chain Levels for Software Artifacts | Build provenance levels |
| in-toto | Software supply-chain attestation | Framework for provenance |
| Sigstore / cosign | Code signing | Artifact signing |
| SPDX | Software Package Data Exchange | SBOM format |
| CycloneDX | SBOM specification | SBOM format |
| OpenLineage | Data/execution lineage | Execution provenance |
| OpenTelemetry | Observability | Runtime evidence |
| OpenAPI | API specification | Interoperability |
| JSON Schema | Data schema | Interoperability |
| MCP | Model Context Protocol | AI tool interface standard |
| FAR 52.227 | Software rights in federal contracts | Procurement / IP |
| NIST SP 800-218A | SSDF Assessment | SSDF verification |
| OSV / CVE | Vulnerability databases | Vulnerability handling |
| ISO 29147 | Vulnerability disclosure | Coordinated disclosure |

---

## Gap → Standard Crosswalk

### Gap 1: No SBOMs → Supply-chain standards

| Standard | Classification | Rationale |
|---|---|---|
| NIST SSDF PS.1 | **APPLICABLE** | "Protect Software" — SBOM is a core deliverable. HUMMBL delivers software → must produce SBOM. |
| EO 14028 §4(d)(iii) | **APPLICABLE** | Federal software procurement requires SBOM. Directly applicable if HUMMBL is sold to federal agencies. |
| NTIA SBOM Minimum Elements | **APPLICABLE** | Defines what an SBOM must contain (supplier, component, version, dependency relationship, SBOM author, timestamp). Baseline. |
| SPDX | **APPLICABLE** | One of two accepted SBOM formats. Choose SPDX or CycloneDX. |
| CycloneDX | **APPLICABLE** | Other accepted format. Recommended for HUMMBL (better for AI/ML components per OWASP). |
| CISA SBOM Sharing | **ADJACENT** | Sharing requirements evolve; HUMMBL should be ready to share but not required until federal delivery. |
| NIST SP 800-161 | **ADJACENT** | Supply chain risk management — broader than SBOM but relevant. |

### Gap 2: No signed releases / SLSA provenance → Build integrity standards

| Standard | Classification | Rationale |
|---|---|---|
| SLSA Build Level 2 | **APPLICABLE** | Industry standard for build provenance. Achievable with GitHub Actions. HUMMBL should target Level 2 minimum, Level 3 for DOD-READY. |
| NIST SSDF PS.2 | **APPLICABLE** | "Verify Software Integrity" — requires verification of build provenance. |
| in-toto | **APPLICABLE** | Framework for cryptographically attesting build steps. SLSA uses in-toto attestations. |
| Sigstore / cosign | **APPLICABLE** | Keyless code signing for artifacts. Free, automated, fits GitHub Actions. |
| NIST SSDF PW.4 | **APPLICABLE** | "Produce Well-Secured Software" — includes reproducible builds. |
| DoD DevSecOps Reference Design | **ADJACENT** | References SLSA-equivalent practices; HUMMBL should align but DoD-specific guidance is for DoD-owned factories. |
| FIPS 140-3 | **FUTURE** | If HUMMBL uses cryptographic modules for signing, FIPS-validated modules may be required for CUI-READY+. Not yet applicable. |

### Gap 3: No lockfiles / floating deps → Reproducibility standards

| Standard | Classification | Rationale |
|---|---|---|
| NIST SSDF PS.3 | **APPLICABLE** | "Control Software" — includes controlling open-source dependencies (pinning). |
| NIST SSDF PW.4.2 | **APPLICABLE** | "Reproducible Builds" — pinned dependencies are a prerequisite. |
| SLSA Source Level 2 | **APPLICABLE** | Source integrity requires verifiable, pinned references. |
| NIST SP 800-218A | **ADJACENT** | SSDF assessment would verify pinning practices. |
| CISA Secure by Design | **ADJACENT** | Recommends dependency pinning as a baseline practice. |

### Gap 4: No demonstrated air-gap capability → DDIL standards

| Standard | Classification | Rationale |
|---|---|---|
| DoD DDIL Operating Concept | **APPLICABLE** | HUMMBL explicitly targets disconnected/edge operation. DDIL is the DoD framing. |
| NIST SP 800-189 | **ADJACENT** | Resilient edge / DNS security — relevant to edge deployment but focused on DNS infrastructure. |
| DoD JADC2 | **ADJACENT** | Joint All-Domain Command and Control — contested connectivity context. HUMMBL edge systems would operate in this environment. |
| DISA STIGs | **FUTURE** | If HUMMBL is deployed on DoD networks/infra, STIGs apply. Not applicable until deployment. |
| NIST AI RMF MANAGE 1.3 | **APPLICABLE** | "Deployed AI system is designed to operate under degraded conditions" — directly maps to DDIL. |

### Gap 5: No threat models / trust boundaries → Security engineering standards

| Standard | Classification | Rationale |
|---|---|---|
| NIST SSDF PO.5 | **APPLICABLE** | "Protect from Unauthorized Access" — threat modeling is a core practice. |
| NIST SP 800-171 §3.1 | **APPLICABLE** (CUI-READY) | Access control / security boundaries. Applies when CUI is in scope. |
| NIST AI RMF MAP 1.6 | **APPLICABLE** | "Threat modeling for AI systems" — AI-specific threat modeling. |
| NIST SP 800-207 | **ADJACENT** | Zero Trust Architecture — trust boundary model. HUMMBL should map authority model to Zero Trust principles but full ZTA is for DOD-READY. |
| NIST CSF 2.0 (Identify) | **APPLICABLE** | Asset/risk identification includes threat modeling. |
| DoD Zero Trust Reference Architecture | **FUTURE** | DOD-READY target. Not applicable until DoD deployment. |

### Gap 6: No OpenAPI specs → Interoperability standards

| Standard | Classification | Rationale |
|---|---|---|
| OpenAPI 3.x | **APPLICABLE** | Industry standard for API documentation. Federal integrators expect this. |
| JSON Schema | **APPLICABLE** | HUMMBL already uses this (60+ files in governance repos). Formalize as contract. |
| MCP (Model Context Protocol) | **ADJACENT** | HUMMBL uses MCP in 4 repos. Standardize as the AI tool interface. Not a federal requirement but an industry direction. |
| NIST AI RMF (Interoperability) | **APPLICABLE** | AI RMF expects documented interfaces for AI system components. |
| DoD Zero Trust (standardized interfaces) | **ADJACENT** | ZTA requires standardized API interfaces. |
| FIPS 197 / TLS 1.3 | **ADJACENT** | If APIs carry sensitive data, FIPS-validated crypto required. Not yet applicable. |

### Gap 7: No machine-readable claims/evidence ledger → Evidence standards

| Standard | Classification | Rationale |
|---|---|---|
| NIST AI RMF MEASURE | **APPLICABLE** | "Measure, Track, Document" — the entire MEASURE function is about evidence. |
| NIST AI RMF GOVERN 2.2 | **APPLICABLE** | "Documentation of AI system" — claims/evidence structure. |
| OpenLineage | **ADJACENT** | Execution provenance standard. HUMMBL should map receipts to OpenLineage but it's not mandatory. |
| OpenTelemetry | **ADJACENT** | Runtime observability. Useful for execution evidence but not mandatory for federal-ready. |
| NIST SSDF PW.1.1 | **APPLICABLE** | "Document design decisions" — evidence of design rationale. |
| Military Acceptance Standard §8 | **APPLICABLE** | 20 required evidence artifacts — HUMMBL's own standard, directly applicable. |

### Gap 8: No vulnerability disclosure SLA → Vulnerability handling standards

| Standard | Classification | Rationale |
|---|---|---|
| NIST SSDF RV.1 | **APPLICABLE** | "Respond to Vulnerability Reports" — requires documented process. |
| CISA Vulnerability Disclosure Program | **ADJACENT** | CISA's program for civilian agencies. HUMMBL should align but isn't a CISA product. |
| ISO 29147 | **APPLICABLE** | Vulnerability disclosure standard. Industry baseline. |
| ISO 30118 | **ADJACENT** | Vulnerability handling for IoT/products. Adjacent if HUMMBL FIELD products. |
| NIST SP 800-171 §3.11 | **APPLICABLE** (CUI-READY) | System and information integrity — vulnerability scanning and remediation. |
| OSV / CVE monitoring | **APPLICABLE** | Automated vulnerability databases for dependencies. |

### Gap 9: provider-governance secrets + unpushed → Security operations standards

| Standard | Classification | Rationale |
|---|---|---|
| NIST SSDF PO.5 | **APPLICABLE** | "Protect from Unauthorized Access" — secrets management. |
| NIST SP 800-171 §3.13 | **APPLICABLE** (CUI-READY) | Network security — includes credential protection. |
| OWASP A02:2021 | **APPLICABLE** | Cryptographic Failures — hardcoded secrets. |
| NIST SP 800-63B | **ADJACENT** | Authentication lifecycle — relevant if secrets are auth credentials. |
| CISA Secure by Design | **APPLICABLE** | "Eliminate entire classes of vulnerability" — hardcoded secrets are a known class. |

### Gap 10: governed-counterpart not procurement-legible → Procurement standards

| Standard | Classification | Rationale |
|---|---|---|
| NIST SSDF (documentation) | **APPLICABLE** | All SSDF practices require documentation. |
| FAR 52.227-14 | **APPLICABLE** | Rights in data/software for federal contracts. HUMMBL must declare license. |
| Military Acceptance Standard §3 | **APPLICABLE** | HUMMBL's own procurement legibility standard. |
| NIST SP 800-218 (all) | **APPLICABLE** | SSDF requires documented processes — no README = no documentation. |
| DFARS 252.227-7014 | **FUTURE** | DoD-specific software rights. Applicable only for DoD contracts. |

---

## Applicability Summary

| Standard | Classification | Gaps it addresses |
|---|---|---|
| NIST SSDF SP 800-218 | **APPLICABLE** | 1, 2, 3, 5, 7, 8, 9, 10 |
| NIST SP 800-171 | **APPLICABLE (CUI-READY)** | 5, 8, 9 |
| NIST AI RMF | **APPLICABLE** | 4, 5, 6, 7 |
| SLSA | **APPLICABLE** | 2, 3 |
| in-toto | **APPLICABLE** | 2 |
| Sigstore / cosign | **APPLICABLE** | 2 |
| SPDX / CycloneDX | **APPLICABLE** | 1 |
| EO 14028 | **APPLICABLE** | 1, 2 |
| OpenAPI / JSON Schema | **APPLICABLE** | 6 |
| ISO 29147 | **APPLICABLE** | 8 |
| OWASP | **APPLICABLE** | 9 |
| FAR 52.227 | **APPLICABLE** | 10 |
| DoD DDIL | **APPLICABLE** | 4 |
| NIST SP 800-207 (Zero Trust) | **ADJACENT** → FUTURE | 5, 6 |
| CMMC | **FUTURE** (DOD-READY) | 5, 8, 9 |
| RMF (DoD 8510.01) | **FUTURE** (DOD-READY) | All (authorization to operate) |
| DISA STIGs | **FUTURE** (deployment) | 4, 5 |
| FIPS 140-3 | **FUTURE** (crypto modules) | 2, 6 |
| DoD Zero Trust Reference Architecture | **FUTURE** (DOD-READY) | 5, 6 |
| DFARS 252.227-7014 | **FUTURE** (DoD contracts) | 10 |
| OpenLineage / OpenTelemetry | **ADJACENT** | 7 |
| MCP | **ADJACENT** | 6 |

---

## Mandatory vs Benchmark

**Mandatory for FEDERAL-READY** (must close before claiming the profile):
- NIST SSDF (all practices) — Gaps 1, 2, 3, 5, 7, 8, 9, 10
- EO 14028 SBOM requirement — Gap 1
- SLSA Build Level 2 — Gap 2
- SPDX or CycloneDX SBOM — Gap 1
- OpenAPI / JSON Schema — Gap 6
- ISO 29147 vulnerability disclosure — Gap 8
- FAR 52.227 license declaration — Gap 10

**Benchmark (useful but not blocking):**
- NIST AI RMF (map against, not certify) — Gaps 4, 5, 6, 7
- OpenLineage / OpenTelemetry — Gap 7
- MCP standardization — Gap 6
- CISA Secure by Design (voluntary)

**Future (when pursuing higher profiles):**
- NIST SP 800-171 (CUI-READY) — Gaps 5, 8, 9
- CMMC, RMF, DoD Zero Trust, DISA STIGs (DOD-READY)
- FIPS 140-3 (if crypto modules)
- DFARS (DoD contracts)
