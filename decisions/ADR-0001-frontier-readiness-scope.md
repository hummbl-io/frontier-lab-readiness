# ADR-0001: Frontier Readiness Scope and Privacy Constraints

**Status:** Adopted  
**Date:** 2026-06-17  
**Decider:** Reuben (operator) + agent (devin)  
**Context:** Agent handoff ingestion of Vlad Feinberg / Peterman Pod frontier-lab career advice  

---

## Decision

1. This repository (`frontier-lab-readiness/`) is a **public-safe career proof-of-work system**.
2. It must **never** expose private credentials, private client data, or sensitive internal repository contents.
3. All agent-generated work must be **auditable**: tool calls, session references, and bus receipts where applicable.
4. All external claims require **citations**; claims without sources must be flagged as opinion or hypothesis.
5. The project remains **model-agnostic**; no artifact should assume a single provider or API.
6. Google DeepMind / Vlad Feinberg material is treated as **strategic input**, not canonical authority.

---

## Rationale

### Why public-safe?

The purpose of this repo is to demonstrate competence to external hiring managers, reviewers, and collaborators. If the content cannot be shown to a stranger, it does not belong here. Private assets (e.g., internal Gitea repos, client SOWs, proprietary infrastructure) remain in their existing locations.

### Why auditable?

Agent-generated artifacts are easy to produce but hard to verify. By requiring tool-call traces, session IDs, and bus receipts, we preserve the chain of custody for any claim. This also models the governance standards we advocate for in agent systems.

### Why model-agnostic?

Frontier labs and AI infra companies use diverse stacks (JAX, PyTorch, Triton, CUDA, custom silicon). A model-agnostic posture prevents lock-in and signals systems-level thinking.

### Why treat Feinberg as input, not authority?

Vlad Feinberg’s advice is high-signal and current, but it represents one practitioner’s perspective. This repo may diverge from his specific exercise set based on hardware constraints, time availability, or strategic prioritization. The operator retains final authority.

---

## Consequences

### Positive

- Clean separation between public career artifacts and private HUMMBL infrastructure.
- Reproducible, externally reviewable experiments.
- No risk of accidental credential leakage in a repo that is likely to be shared widely.

### Negative

- Some of Reuben’s strongest assets (e.g., internal governance systems, client work) cannot be directly included.
- Extra overhead to sanitize or reconstruct internal experiments for public consumption.
- Agent-generated work may require additional verification steps before publication.

---

## Compliance Checklist

Before any file in this repo is shared externally, verify:

- [ ] No API keys, tokens, passwords, or credentials.
- [ ] No private repository URLs or internal hostnames.
- [ ] No client data, PII, or proprietary business logic.
- [ ] No claims that imply guaranteed employment at any specific company.
- [ ] All external claims cite sources with URLs or DOIs.
- [ ] Source notes separate claim, interpretation, and action.

---

## Related

- `README.md` — project purpose and proof standards
- `ROADMAP.md` — phased execution plan
- `sources/vlad-feinberg-frontier-lab.md` — primary strategic input
