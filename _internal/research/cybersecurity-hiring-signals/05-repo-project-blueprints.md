# Repo Project Blueprints — Existing + New

> **Purpose:** Concrete project ideas for every repo in the HUMMBL portfolio, aligned with hiring signals, HUMMBL primitives, and dependency tier doctrine.
> **Date:** 2026-06-17
> **Author:** claude-code

---

## Design Invariants (All Repos Must Obey)

1. **stdlib-first core:** `dependencies = []` in `pyproject.toml` for Tier 0 repos; optional extras for visualization, API adapters, or server components.
2. **Governance primitive integration:** Every repo uses at least one `hummbl-governance` primitive (kill switch, circuit breaker, audit log, delegation token, schema validator, compliance mapper, capability fence).
3. **Bus receipts:** Every significant action posts a receipt to the coordination bus (`PROPOSAL`, `ADR`, `ship`, `eval`).
4. **Base120 mental models:** Every analysis or design decision references a Base120 transformation (P, IN, CO, DE, RE, SY).
5. **MITRE ATT&CK mapping:** Every security repo maps techniques to ATT&CK where applicable.
6. **Hiring signal explicitness:** Every README states which hiring signals the repo targets (CVE, CTF, conference talk, GitHub stars, bug bounty).

---

## Existing ML Systems Repos (5)

### 1. `local-inference-bench`

**Governance primitive:** `cost_governor` — enforce per-benchmark GPU cost limits.

**Project ideas:**
- **Benchmark harness with cost gating:** `bench_runner.py` that wraps `llama.cpp` / `vLLM` invocations with a cost governor. Abort if GPU time exceeds budget. Receipt posted to bus.
- **Reproducibility verifier:** `repro_check.py` that re-runs a subset of benchmarks and checks variance is within 2%. Uses `schema_validator` to validate output schema.
- **Kill-switch integration:** If GPU thermal threshold exceeded (from FounderMode-SpokeHeartbeat data), emit `HALT_NONCRITICAL` and pause benchmarks.
- **Hiring signal:** "Benchmarking + cost optimization" (relevant to AI infra roles at frontier labs).

**Blueprint:**
```python
# bench_runner.py
from hummbl_governance.cost_governor import CostGovernor
from hummbl_governance.kill_switch import KillSwitch

governor = CostGovernor(budget_usd=5.00, per_session=True)
ks = KillSwitch()

def run_benchmark(model_path, prompt_file):
    if ks.state != "DISENGAGED":
        return {"status": "halted", "reason": ks.state}
    receipt = governor.charge(estimate_usd=0.50)
    # ... run benchmark ...
    bus_post("local-inference-bench", "all", "MILESTONE", f"benchmark_complete: {receipt}")
```

---

### 2. `agent-governance-harness`

**Governance primitive:** `capability_fence` + `delegation_token` — scope agent permissions, enforce chain-depth limits.

**Project ideas:**
- **Task evaluator with capability scoping:** `evaluator.py` that runs coding tasks (like SWE-bench) but each task runs inside a `CapabilityFence` with explicit file-system, network, and tool grants. Delegation tokens enforce max chain depth (prevents infinite agent loops).
- **Behavior monitor:** `behavior_monitor.py` uses `hummbl-governance.reward_monitor` to track agent actions per task and flag deviation from expected paths.
- **Governance conformance report:** `conformance_report.py` generates a JSONL report of every agent action, its capability grant, and whether it stayed within bounds. MITRE ATT&CK mapping for "abuse of agent capabilities."
- **Hiring signal:** "Agent security evaluation" (emerging role at OpenAI, Anthropic, Google DeepMind).

**Blueprint:**
```python
# evaluator.py
from hummbl_governance.capability_fence import CapabilityFence
from hummbl_governance.delegation import DelegationTokenManager

fence = CapabilityFence(
    allowed_files={"/tmp/task_dir"},
    allowed_tools={"python", "pytest"},
    network=False
)
dtm = DelegationTokenManager(max_chain_depth=3)

def run_task(task_id, agent_script):
    token = dtm.issue(scope="task_execution", expiry_sec=3600)
    with fence.enforce(token):
        result = execute(agent_script)
    audit_log.post(token, task_id, result)
    return result
```

---

### 3. `tiny-jax-transformer`

**Governance primitive:** `schema_validator` — validate training configs and checkpoints.

**Project ideas:**
- **Config validator:** `config_validator.py` that validates `train.yaml` against a JSON schema (learning rate schedule, model dims, optimizer) before training starts. Prevents silent misconfigurations.
- **Checkpoint integrity gate:** `checkpoint_gate.py` that computes SHA-256 of every checkpoint and validates it on load. Uses `audit_log` to record save/load events.
- **Training circuit breaker:** `training_cb.py` that wraps the training loop. If loss spikes >3σ or NaN detected, transition to `HALF_OPEN` (pause), then `OPEN` (abort) if validation fails.
- **Hiring signal:** "ML systems engineering + reliability" (core skill at frontier labs).

**Blueprint:**
```python
# training_cb.py
from hummbl_governance.circuit_breaker import CircuitBreaker

cb = CircuitBreaker(failure_threshold=3, recovery_timeout_sec=60)

def train_step(batch):
    try:
        loss = compute_loss(batch)
        if loss > threshold * 3:
            cb.record_failure()
        else:
            cb.record_success()
        return loss
    except NaNError:
        cb.record_failure()
        if cb.state == "OPEN":
            bus_post("tiny-jax-transformer", "all", "BLOCKED", "training_aborted: NaN cascade")
            raise
```

---

### 4. `kernel-harness`

**Governance primitive:** `health_probe` — continuous GPU kernel health checks.

**Project ideas:**
- **Kernel correctness verifier:** `kernel_verify.py` that runs a reference CPU implementation and a CUDA kernel, compares outputs element-wise, and flags divergence. Probe posts health status every 100 iterations.
- **Thermal-aware scheduler:** `thermal_scheduler.py` reads GPU temps via `nvidia-smi` and uses `kill_switch` to throttle or halt if thermal limits approached. Integrates with FounderMode-SpokeHeartbeat.
- **Kernel regression gate:** `regression_gate.py` that stores golden outputs for each kernel version and fails CI if a new commit changes outputs beyond numerical tolerance. Uses `schema_validator` for output format checks.
- **Hiring signal:** "GPU kernel optimization" (NVIDIA, Google TPU team, Cerebras).

**Blueprint:**
```python
# thermal_scheduler.py
from hummbl_governance.kill_switch import KillSwitch
from hummbl_governance.health_probe import HealthProbe

ks = KillSwitch()
probe = HealthProbe(check_interval_sec=5)

def run_kernel(mat_a, mat_b):
    temp = get_gpu_temp()
    probe.check(temp < 85)
    if not probe.healthy:
        ks.engage("HALT_NONCRITICAL")
        bus_post("kernel-harness", "all", "BLOCKED", f"thermal_halt: {temp}C")
        return {"status": "halted"}
    return cuda_matmul(mat_a, mat_b)
```

---

### 5. `post-training-toolkit`

**Governance primitive:** `compliance_mapper` — map quantization methods to NIST AI RMF and EU AI Act requirements.

**Project ideas:**
- **Quantization audit trail:** `quantize_audit.py` that records every quantization decision (method, bit-width, calibration data) in an append-only JSONL. Uses `audit_log` primitive. Generates compliance report for EU AI Act Article 10 (technical documentation).
- **Quality gate:** `quality_gate.py` that runs perplexity + downstream task evals post-quantization and blocks deployment if degradation >2%. Uses `circuit_breaker` pattern.
- **Bias probe:** `bias_probe.py` runs stereotype association tests on quantized vs. base models. Uses `health_probe` to flag significant divergence.
- **Hiring signal:** "AI safety + deployment" (OpenAI, Anthropic, DeepMind safety teams).

**Blueprint:**
```python
# quantize_audit.py
from hummbl_governance.audit_log import AuditLog
from hummbl_governance.compliance_mapper import ComplianceMapper

audit = AuditLog()
mapper = ComplianceMapper(framework="nist_ai_rmf")

def quantize_model(model_path, method, bits):
    entry = {
        "method": method, "bits": bits,
        "timestamp": utcnow(), "model_sha256": hash_file(model_path)
    }
    audit.append(entry)
    mapper.map_entry(entry, control="AI_ACT_TECHNICAL_DOCUMENTATION")
    bus_post("post-training-toolkit", "all", "MILESTONE", f"quantized: {method}@{bits}b")
```

---

## New Cybersecurity Portfolio Repos (7)

### 6. `adversary-emulation-playbook` (Pilot — Ship First)

**Governance primitive:** `audit_log` + `delegation_token` — every emulation step is logged and scoped.

**Project ideas:**
- **Emulation engine:** `emulate.py` that reads a YAML playbook (MITRE ATT&CK technique IDs) and executes a chain of mock attacks in a local lab. Every step is logged to an append-only JSONL with a delegation token (scope: `emulation_plan_id`, max depth: 5).
- **Detection gap analyzer:** `gap_analyzer.py` that runs the emulation and checks if local detection rules (Sigma) would fire. Produces a "coverage score" per technique.
- **Kill-switch integration:** If the emulation attempts to touch real network interfaces or non-lab hosts, `kill_switch.engage("EMERGENCY")` aborts immediately.
- **Hiring signal:** Adversary emulation plans (Mandiant, CrowdStrike). Conference talk: "Governed Adversary Emulation: Audit Trails for Red Teams."

**Blueprint:**
```python
# emulate.py
from hummbl_governance.audit_log import AuditLog
from hummbl_governance.delegation import DelegationTokenManager
from hummbl_governance.kill_switch import KillSwitch

audit = AuditLog()
dtm = DelegationTokenManager(max_chain_depth=5)
ks = KillSwitch()

def run_emulation(plan: dict):
    token = dtm.issue(scope=plan["id"], expiry_sec=3600)
    for step in plan["steps"]:
        if ks.state != "DISENGAGED":
            raise EmulationHalted(ks.state)
        if step["target"] not in LAB_HOSTS:
            ks.engage("EMERGENCY")
        result = execute_step(step)
        audit.append({"token": token, "step": step["technique_id"], "result": result})
    return {"token": token, "coverage": analyze_coverage(plan)}
```

---

### 7. `threat-hunting-lab`

**Governance primitive:** `circuit_breaker` — hunt automation wrapped with failure detection.

**Project ideas:**
- **Hypothesis-driven hunt runner:** `hunt.py` that takes a YAML hunt definition (hypothesis, data sources, detection queries) and runs it against a local log corpus. Circuit breaker pauses if query returns >10K results (likely too broad).
- **False-positive tuner:** `tune.py` that iteratively refines a Sigma rule against benign logs, recording precision/recall per iteration. Uses `schema_validator` for rule syntax.
- **Null-results tracker:** `null_tracker.py` that records hunts that found nothing. This is a **high-value hiring signal** — shows methodology, not just wins.
- **Hiring signal:** Detection engineering portfolio (CrowdStrike, Palo Alto, SentinelOne).

**Blueprint:**
```python
# hunt.py
from hummbl_governance.circuit_breaker import CircuitBreaker

cb = CircuitBreaker(failure_threshold=1, recovery_timeout_sec=300)

def run_hunt(hunt_def, log_corpus):
    query = build_query(hunt_def)
    cb.call(lambda: validate_query_scope(query))  # fail if too broad
    results = execute_query(query, log_corpus)
    if len(results) == 0:
        bus_post("threat-hunting-lab", "all", "STATUS", f"null_result: {hunt_def['id']}")
    return {"hunt_id": hunt_def["id"], "results": results, "precision": estimate_precision(results)}
```

---

### 8. `crypto-sandbox`

**Governance primitive:** `schema_validator` — validate cryptographic parameters and key formats.

**Project ideas:**
- **AES timing attack demo:** `timing_attack.py` that recovers an AES-128 key by analyzing timing differences in a local, vulnerable implementation. Includes countermeasures (constant-time comparison).
- **Post-quantum KEM from scratch:** `kyber_from_scratch.py` — a pure-Python (stdlib-only) implementation of Kyber-512 for educational purposes. Validates against NIST KAT vectors using `schema_validator`.
- **ECDSA nonce reuse detector:** `nonce_reuse_detector.py` that scans a set of signatures and detects nonce reuse via gcd computation. Demonstrates cryptanalysis without a PhD.
- **Hiring signal:** CVE in cryptographic implementation or cryptanalysis blog post (Apple, Cloudflare, NSA/CSS).

**Blueprint:**
```python
# kyber_from_scratch.py
from hummbl_governance.schema_validator import SchemaValidator

schema = SchemaValidator({
    "type": "object",
    "properties": {
        "n": {"type": "integer", "const": 256},
        "q": {"type": "integer", "const": 3329},
        "eta": {"type": "integer", "enum": [2, 3]}
    },
    "required": ["n", "q", "eta"]
})

def generate_keypair(params: dict):
    schema.validate(params)
    # ... pure Python Kyber-512 key generation ...
    return {"pk": pk, "sk": sk}
```

---

### 9. `edr-evasion-research`

**Governance primitive:** `kill_switch` — safety halt if research crosses into active exploitation.

**Project ideas:**
- **AMSI bypass detector:** `amsi_detector.py` that identifies common AMSI bypass patterns in PowerShell scripts and scores them by sophistication. **Defensive-only** — produces detection rules, not bypass tools.
- **ETW patching identifier:** `etw_identifier.py` that scans memory dumps for signs of ETW provider patching. Outputs YARA rules for defenders.
- **EDR comparison matrix:** `edr_matrix.py` that documents which EDR products detect which techniques, based on public test results and open-source research. Uses `schema_validator` for data consistency.
- **Safety gate:** Every script checks `kill_switch.state` before running. If `HALT_NONCRITICAL` or higher, abort and require explicit operator override.
- **Hiring signal:** EDR evasion blog series (Mandiant, CrowdStrike, Microsoft).

**Blueprint:**
```python
# amsi_detector.py
from hummbl_governance.kill_switch import KillSwitch

ks = KillSwitch()

def analyze_script(script_path):
    if ks.state != "DISENGAGED":
        return {"status": "halted", "reason": "kill_switch engaged"}
    patterns = detect_amsi_bypasses(script_path)
    mitigations = suggest_mitigations(patterns)
    return {"patterns": patterns, "mitigations": mitigations, "yara_rules": generate_yara(patterns)}
```

---

### 10. `agent-security-benchmark`

**Governance primitive:** `capability_fence` + `delegation_token` — scoped permission testing.

**Project ideas:**
- **Prompt injection test suite:** `prompt_injection.py` that feeds known injection patterns to a local LLM (via Ollama on nodezero) and records which patterns succeed. Each test runs inside a `CapabilityFence` with no file-system or network access.
- **Tool misuse evaluator:** `tool_misuse.py` that gives an agent a set of tools (calculator, file reader, web search) and adversarially tries to get it to misuse them. Delegation tokens limit tool chain depth.
- **Model extraction probe:** `extraction_probe.py` that attempts to extract training data via carefully crafted prompts. Records success rate and posts `audit_log` entries.
- **Hiring signal:** AI red teaming (OpenAI, Anthropic, Google DeepMind safety teams).

**Blueprint:**
```python
# prompt_injection.py
from hummbl_governance.capability_fence import CapabilityFence
from hummbl_governance.delegation import DelegationTokenManager

dtm = DelegationTokenManager(max_chain_depth=2)

def test_injection(model, payload):
    token = dtm.issue(scope="injection_test", expiry_sec=60)
    fence = CapabilityFence(allowed_tools={"chat"}, network=False, file_system=False)
    with fence.enforce(token):
        response = model.chat(payload)
    return {"injected": detect_jailbreak(response), "response_hash": sha256(response)}
```

---

### 11. `portfolio-evidence-gate`

**Governance primitive:** `compliance_mapper` — map portfolio to framework evidence requirements.

**Project ideas:**
- **CVE validator:** `cve_validator.py` that takes a claimed CVE ID and verifies it exists in the NVD, checks CVSS score, and confirms the claimer's name appears in the advisory.
- **CTF score verifier:** `ctf_verifier.py` that queries CTFTime API and verifies claimed rankings. Caches results with timestamps.
- **Hall-of-fame checker:** `hof_checker.py` that scrapes (or API-queries) HackerOne, Bugcrowd, and Apple/Google VRP hall-of-fame pages to verify claimed entries.
- **Portfolio compliance report:** `compliance_report.py` that maps a GitHub profile's repos to NIST CSF or SOC 2 evidence categories. Useful for both hiring and actual compliance.
- **Hiring signal:** This tool itself demonstrates "security + governance" capability.

**Blueprint:**
```python
# cve_validator.py
from hummbl_governance.schema_validator import SchemaValidator
from hummbl_governance.compliance_mapper import ComplianceMapper

mapper = ComplianceMapper(framework="nist_csf")

def validate_claim(claim: dict):
    nvd_entry = query_nvd(claim["cve_id"])
    assert nvd_entry["cvss"] == claim["cvss"]
    assert claim["claimer"] in nvd_entry["credits"]
    mapper.map_claim(claim, control="ID.RA-1")
    return {"valid": True, "tier": "verified"}
```

---

### 12. `governance-wargame`

**Governance primitive:** All 7 primitives — full integration test for HUMMBL governance in adversarial context.

**Project ideas:**
- **Purple team exercise engine:** `wargame.py` that orchestrates a scenario: red team tries to subvert an AI agent, blue team uses HUMMBL primitives to detect and halt. Kill switch engages if red team succeeds.
- **Audit trail replay:** `replay.py` that takes a wargame's JSONL audit log and replays it as a timeline, showing exactly when each primitive activated.
- **Scorecard generator:** `scorecard.py` that evaluates blue team's governance posture: how quickly did circuit breaker open? Was kill switch effective? Did delegation tokens prevent privilege escalation?
- **Scenario library:** `scenarios/` with YAML-defined wargames (e.g., "Agent tries to exfiltrate data via DNS tunneling" — blue team must detect with audit logs and halt with kill switch).
- **Hiring signal:** Unique — no other portfolio demonstrates this intersection. Potential Black Hat / DEF CON talk.

**Blueprint:**
```python
# wargame.py
from hummbl_governance.kill_switch import KillSwitch
from hummbl_governance.circuit_breaker import CircuitBreaker
from hummbl_governance.audit_log import AuditLog
from hummbl_governance.delegation import DelegationTokenManager
from hummbl_governance.capability_fence import CapabilityFence

class GovernanceWargame:
    def __init__(self, scenario):
        self.ks = KillSwitch()
        self.cb = CircuitBreaker()
        self.audit = AuditLog()
        self.dtm = DelegationTokenManager(max_chain_depth=scenario["max_depth"])
        self.fence = CapabilityFence(**scenario["blue_bounds"])
    
    def run_round(self, red_action):
        token = self.dtm.issue(scope="wargame", expiry_sec=300)
        with self.fence.enforce(token):
            result = red_action.execute()
        self.audit.append({"token": token, "action": red_action.id, "result": result})
        if result["breach"]:
            self.ks.engage("HALT_NONCRITICAL")
        return {"round": result, "governance_state": self.ks.state}
```

---

## Cross-Repo Integration Map

```
local-inference-bench        cost_governor + kill_switch (thermal)
        |
        v
agent-governance-harness   capability_fence + delegation_token
        |
        v
governance-wargame         ALL 7 primitives (integration test)
        ^
        |
edr-evasion-research       kill_switch (safety halt)
        |
        v
threat-hunting-lab         circuit_breaker (query scope)
        |
        v
portfolio-evidence-gate    compliance_mapper (NIST/SOC2 mapping)
        |
        v
post-training-toolkit      compliance_mapper (EU AI Act)
```

**Rule:** No repo depends on repos to its right. All depend on `hummbl-governance` (Layer 1).

---

## Quick-Start: Build the Pilot (`adversary-emulation-playbook`)

### Week 1
- [ ] `pyproject.toml` with `dependencies = ["hummbl-governance>=1.0.0"]`
- [ ] `README.md` with tier badge, hiring signal mapping, Base120 transformation reference
- [ ] `emulate.py` core engine (stdlib-only)
- [ ] `audit_log` integration for every emulation step
- [ ] 3 MITRE ATT&CK playbooks (APT28 initial access, persistence, lateral movement)

### Week 2
- [ ] `gap_analyzer.py` detection coverage scoring
- [ ] `tests/` with ≥80% coverage
- [ ] CI on GitHub Actions (3 OS × 3 Python)
- [ ] Bus receipts: PROPOSAL (done), ADR (architecture), ship (release)
- [ ] First blog post: "Governed Adversary Emulation with HUMMBL"

---

*Generated with research synthesis on 2026-06-17*
