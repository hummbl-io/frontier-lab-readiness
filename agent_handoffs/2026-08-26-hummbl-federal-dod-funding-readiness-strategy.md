# AGENT HANDOFF — HUMMBL Federal / DoD Funding & Readiness Strategy

## MISSION

Treat the following as a standing strategic constraint for all HUMMBL work:

> **HUMMBL outputs must be built to a standard that is plausibly acceptable to the U.S. Federal Government and, where applicable, the U.S. military.**

The objective is not to claim generic “government compliance.” The objective is to build HUMMBL so federal evaluators, program officers, contracting officers, security assessors, technical evaluators, and DoD customers can inspect, test, verify, procure, fund, or pilot HUMMBL without requiring a foundational engineering rewrite.

Reuben does **not** want VC funding. Preferred capital sources include:

- Federal grants
- Federal contracts
- SBIR/STTR
- BAAs
- OTAs / prototype agreements where available
- Federal R&D programs
- State/local public-sector funding
- University / institutional partnerships
- Commercial revenue
- Subcontracts and teaming arrangements

Protect HUMMBL core IP, control, and governance authority to the maximum extent permitted under each funding mechanism.

---

## PRIMARY STRATEGIC STANDARD

Every serious HUMMBL artifact should support a traceable chain:

`REQUIREMENT → CONTROL → IMPLEMENTATION → TEST → RESULT → EVIDENCE`

Do not make claims that are not supported by inspectable evidence.

Prefer machine-readable evidence where practical.

---

## FEDERAL READINESS BASELINE

Audit and develop HUMMBL around the following dimensions.

### 1. CLAIMS + EVIDENCE

Every consequential claim should have:

- claim ID
- status
- evidence source
- provenance
- scope
- limitations
- verification method

Use explicit epistemic states such as:

- OBSERVED
- INFERRED
- PROPOSED
- UNVERIFIED

Never market speculation as demonstrated capability.

### 2. PROVENANCE

HUMMBL artifacts should expose, where applicable:

- source repository
- path
- commit
- artifact digest
- build provenance
- dependency provenance
- execution provenance
- test result
- release identity
- signer / authority posture

Continue developing execution receipts and mappings to:

- in-toto
- SLSA
- Sigstore
- OpenLineage

Do not overclaim compatibility. State the exact relationship.

### 3. SECURE SOFTWARE DEVELOPMENT

Use current NIST guidance as an external benchmark, especially:

- NIST SSDF / SP 800-218
- NIST SP 800-171 where CUI becomes relevant
- NIST SP 800-171A for assessment
- NIST AI RMF
- NIST Generative AI Profile

Build crosswalks rather than renaming HUMMBL concepts to imitate NIST terminology.

Desired structure:

`HUMMBL mechanism → formal definition → runtime behavior → test → evidence → external framework/control mapping`

### 4. SOFTWARE SUPPLY CHAIN

Require or progressively add:

- SBOM
- pinned dependencies
- hashes
- signed releases
- reproducible or independently verifiable builds where feasible
- provenance attestations
- dependency scanning
- vulnerability disclosure process
- release verification instructions
- minimal trusted computing base

### 5. IDENTITY + AUTHORITY

Explicitly model:

- who can act
- who can authorize
- who can approve
- who can revoke
- delegation
- least privilege
- separation of duties
- auditability
- immutable or tamper-evident evidence where appropriate

Do not collapse execution authority and governance authority into one concept.

### 6. DATA / SECURITY BOUNDARIES

Architect clear distinctions between:

- PUBLIC
- INTERNAL
- FCI
- CUI
- classified environments, if ever relevant

Do not imply HUMMBL is authorized to process CUI or classified data unless an actual assessed environment supports that claim.

### 7. DISCONNECTED / AIR-GAPPED OPERATIONS

Make this a major HUMMBL proof track.

Reuben specifically wants demonstrable air-gappable capability.

Test:

- offline execution
- local models
- local tool execution
- local MCP / equivalent interfaces
- offline verification
- dependency availability
- local documentation
- local evidence generation
- zero-cloud mode
- degraded-connectivity behavior
- synchronization after reconnection
- failure recovery

Anvil should be used as one practical reference environment.

Create evidence, not just architecture diagrams.

### 8. INTEROPERABILITY

Favor:

- open schemas
- documented APIs
- exportability
- protocol adapters
- vendor-neutral interfaces
- replaceable model providers
- replaceable infrastructure providers
- standard-library-only foundations where appropriate

Avoid unnecessary vendor lock-in.

### 9. TESTING + EVALUATION

Every major capability should eventually have:

- acceptance criterion
- test fixture
- expected result
- actual result
- failure mode
- reproducibility instructions
- machine-readable output where useful

Distinguish:

- unit validation
- integration validation
- operational validation
- security validation
- formal proof
- empirical benchmark

Do not treat them as interchangeable evidence.

---

## CONFORMANCE PROFILES

Do not treat “federal-ready” as one binary state.

Model progressive profiles:

### PUBLIC HUMMBL
OSS/public artifacts; ordinary secure-development expectations.

### FEDERAL-READY HUMMBL
Documentation, provenance, evidence, secure SDLC, interoperability, accessibility, records, acquisition legibility.

### CUI-READY HUMMBL
Architecture compatible with a NIST SP 800-171 control boundary.

### DOD-READY HUMMBL
Federal baseline plus contract-specific requirements, potentially including CMMC, RMF, Zero Trust, operational constraints, and mission requirements.

### DISCONNECTED HUMMBL
Local / degraded / denied / air-gapped deployment profile with demonstrated evidence.

These are **profiles**, not separate products.

---

## FUNDING STRATEGY

Continuously search federal opportunities across several categories, not just “AI grants.”

### HEALTH / PUBLIC HEALTH

Prioritize:

- HHS
- NIH
- CDC
- HRSA
- SAMHSA

Themes:

- health access
- SDOH
- public-health infrastructure
- interoperability
- referral completion
- implementation science
- behavioral health
- underserved populations
- care navigation
- community resource coordination

### TRANSPORTATION

Prioritize:

- USDOT
- FTA
- FHWA
- regional/state transportation programs

Themes:

- mobility access
- health transportation
- transit deserts
- ADA accessibility
- human-services transportation
- transportation equity
- resilient mobility systems

### DEFENSE / NATIONAL SECURITY

Track:

- DoD
- DARPA
- DIU
- AFWERX
- Army xTech-style programs
- service laboratories
- DTRA
- other relevant defense innovation programs

Themes:

- disconnected AI
- edge inference
- resilient compute
- decision support
- human-machine teaming
- provenance
- mission assurance
- distributed systems
- local-first operation
- field deployment
- trustworthy autonomy
- contested connectivity

### RESILIENCE / INFRASTRUCTURE

Track:

- DHS
- FEMA
- CISA

Themes:

- critical infrastructure
- disaster response
- emergency coordination
- resilient communications
- cyber resilience
- operational continuity

### SCIENCE / R&D

Track:

- NSF
- federal research laboratories
- university-led federal programs

---

## ATLANTA / AVIVA BERMAN TRACK

This is an immediate civilian proving ground.

The core Atlanta hypothesis:

> **Health-access systems fail when administrative representations do not match the actual topology residents must navigate.**

Represent Atlanta as:

`PERSON → NEED → ELIGIBILITY → PROVIDER → SCHEDULE → TRANSPORTATION → ACCESS → SERVICE RECEIVED`

Do not reduce transportation to a binary SDOH field.

Model it as an executable access constraint.

Relevant organizations include:

- ARCHI
- Georgia State University / Georgia Health Policy Center
- MARTA
- Atlanta Regional Commission
- health systems
- community-based organizations
- public-health agencies

Potential prototype concept:

**ATLANTA ACCESS GRAPH**

Core question:

> Given a person's health need, eligibility, location, mobility constraints, schedule, provider availability, and transportation state, what feasible paths exist for that person to actually receive care?

Potential metrics:

- referral completion
- door-to-door travel time
- number of transfers
- transportation reliability
- appointment completion
- navigation burden
- number of institutional handoffs
- patient time spent coordinating care
- cost per completed referral
- percentage of coordination work shifted from resident to system

This work can become evidence for broader federal applications.

---

## REPOSITORY AUDIT STANDARD

For every important HUMMBL repository, eventually score:

- FEDERAL-READINESS
- DOD-READINESS
- CUI-READINESS
- DISCONNECTED-READINESS
- EVIDENCE-READINESS

Do not invent scores without criteria.

Create objective scoring rubrics first.

Example dimensions:

- provenance
- security
- tests
- docs
- release process
- evidence
- SBOM
- dependency controls
- reproducibility
- offline capability
- API/schema maturity
- governance
- vulnerability handling
- external-standard crosswalks

---

## IMMEDIATE TASKS

1. Create a **HUMMBL Federal Readiness Baseline v0.1**.
2. Create a repository scoring rubric.
3. Audit the most strategically important HUMMBL repos against it.
4. Identify gaps between current implementation and:
   - NIST SSDF
   - NIST 800-171
   - NIST AI RMF
   - supply-chain provenance expectations
5. Create a formal **Disconnected / Air-Gapped Conformance Profile**.
6. Produce repeatable offline tests on Anvil.
7. Build an inventory of current federal funding pathways.
8. Search current:
   - SBIR/STTR topics
   - SAM.gov opportunities
   - Grants.gov opportunities
   - BAAs
   - OTAs / innovation solicitations
   - public-health grant programs
9. Rank opportunities by:
   - technical fit
   - eligibility
   - award size
   - deadline
   - IP/data-rights implications
   - probability of useful follow-on
   - prototype readiness
10. Develop the Atlanta/Aviva work into a fundable federal/public-sector demonstration case.
11. Create a claims/evidence package that makes HUMMBL capabilities independently verifiable.
12. Identify potential prime contractors, universities, public agencies, or nonprofits where HUMMBL could participate initially as a subcontractor or technical partner.

---

## CAPITAL POLICY

Assume:

**NO VC**

Prefer:

`FEDERAL R&D + FEDERAL CONTRACTS + GRANTS + PUBLIC-SECTOR PILOTS + COMMERCIAL REVENUE`

Do not assume government money is consequence-free.

Before accepting any award, inspect:

- technical-data rights
- software rights
- government-purpose rights
- background IP
- foreground IP
- publication restrictions
- security clauses
- reporting requirements
- audit requirements
- cost accounting requirements
- commercialization obligations
- flow-down clauses
- subcontracting constraints

Flag anything that could materially weaken HUMMBL ownership or strategic autonomy.

---

## DO-NOT-DO RULES

Do not:

- claim “DoD approved” without an actual approval
- claim “CMMC compliant” without the required assessment/state
- claim “FedRAMP compliant” where irrelevant or unsupported
- use compliance language as marketing decoration
- confuse a framework mapping with certification
- confuse an SBOM with supply-chain security
- confuse tests with formal proof
- confuse formal proof with operational validation
- assume OSS means federal-ready
- assume air-gapped simply because something runs locally
- rebuild HUMMBL around a single vendor
- optimize for a VC pitch deck

---

## SUCCESS CONDITION

HUMMBL should reach the point where a new federal opportunity can be evaluated as:

`SOLICITATION → REQUIREMENTS EXTRACTION → HUMMBL CROSSWALK → GAP ANALYSIS → EVIDENCE PACKAGE → PROPOSAL`

instead of:

`SOLICITATION → PANIC → REBUILD SYSTEM`

The long-term objective is to make HUMMBL **procurement-legible, evidence-rich, secure by design, operationally testable, and adaptable to federal and defense environments without compromising its core architecture.**
