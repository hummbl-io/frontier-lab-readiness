# ThreatOps / Blue Team / SOC Hiring Signals

> **Domain:** Threat Operations, Security Operations Centers (SOC), Detection Engineering, Threat Hunting, Incident Response, Digital Forensics
> **Research basis:** Job descriptions from NSA, CISA, CrowdStrike, Palo Alto Networks, Mandiant/Google, Rapid7, SentinelOne + Reddit hiring manager threads

---

## Top 10 Keywords from Job Descriptions

### Tier 1 (Appear in 80%+ of JDs)
1. **MITRE ATT&CK** — Mandatory framework fluency
2. **Threat Hunting** — Proactive, hypothesis-driven investigation
3. **Incident Response** — Detection, containment, eradication, recovery
4. **SIEM** (Splunk, Sentinel, QRadar, ELK) — Log analysis, correlation, alerting
5. **EDR** (CrowdStrike Falcon, SentinelOne, Defender) — Host telemetry
6. **Log Analysis** — Forensic timeline reconstruction
7. **Malware Analysis** — Static/dynamic analysis (IDA, Wireshark, Volatility)
8. **Detection Engineering** — Sigma rules, YARA, SPL queries
9. **Threat Intelligence** — IOCs, TTPs, adversary profiling
10. **Forensics** — Memory analysis, disk imaging, chain of custody

### Tier 2 (50-80% of mid-to-senior roles)
- Python/PowerShell scripting
- Network forensics (Wireshark, NetFlow)
- Cloud security (AWS/Azure/GCP IAM, CloudTrail)
- Lateral movement detection
- SOAR playbook automation
- APT operations / nation-state tradecraft

---

## Top 5 Portfolio Signals

### #1: Hypothesis-Driven Threat Hunting Documentation
**Highest signal.** Demonstrates security thinking, not just tool operation.

**Structure each hunt:**
- Executive summary (risk, why it matters)
- Hypothesis (what we expect, why)
- Scope (systems, time windows, identities)
- Data sources (logs/telemetry)
- Detection queries (SIEM-agnostic where possible)
- MITRE ATT&CK mapping
- Validation/tuning notes
- Null results (shows methodology, not just wins)

**Examples:**
- Divine Augustine "CorpHealth Traceback Hunt" (Defender XDR/KQL)
- Edward Trimble's Detection Engineering Portfolio
- Epiphanistic's threat_hunting repo

### #2: Detection Engineering Projects
Build 5-10 production-style detection rules mapped to MITRE ATT&CK.
- Behavioral detections (correlation-based, not just signature)
- False-positive tuning with documented metrics
- Platform-specific: KQL, SPL, Sigma
- Real-world scenarios: brute force, lateral movement, exfiltration

### #3: CTF Placements + Documented Walkthroughs
- Top 10% on HackTheBox or TryHackMe
- 5-10 detailed writeups (problem, recon, exploitation, lessons)
- GitHub repo with organized CTF solutions

### #4: Published Technical Writing
- 3-5 blog posts on deep-dives
- Conference submissions (BSides, local meetups)
- LinkedIn posts with technical substance

### #5: Open-Source Contributions & Tool Development
- Sigma rules repository contributions
- Yara-Rules contributions
- Custom tools: log parser, SIEM query builder, threat intel aggregator

---

## Career Paths Into ThreatOps

### Path 1: IT Operations → SOC L1 → L2 → Threat Hunter (Most Common, 2-3 yrs)
- Help desk/sysadmin → SOC alert triage → deep investigation → proactive hunting

### Path 2: MSSP → Specialized Role (Fastest Growth, 2-3 yrs)
- 2 years at MSSP = 5 years at single-company SOC (diverse exposure)

### Path 3: Self-Taught/Bootcamp → Entry SOC (Fastest for Career Changers, 6-12 mo)
- Security+ → TryHackMe labs → home lab → portfolio → entry role

---

## Compensation (2026)

| Role | Entry (0-2 yrs) | Mid (2-5 yrs) | Senior (7+ yrs) |
|------|-----------------|---------------|-----------------|
| SOC Analyst L1 | $60K-$85K | $90K-$130K | $120K-$160K |
| SOC Analyst L2 | — | $110K-$150K | $140K-$180K |
| Threat Hunter | — | $130K-$170K | $160K-$210K |
| Detection Engineer | — | $140K-$180K | $170K-$230K |
| Incident Responder | — | $130K-$170K | $160K-$220K |
| Malware Analyst | — | $110K-$150K | $150K-$210K |

---

## Certification Hierarchy

| Cert | Level | Weight | Notes |
|------|-------|--------|-------|
| CompTIA Security+ | Entry | High | DoD 8570 baseline |
| GIAC GCIH | Mid | High | Incident response |
| GIAC GCFE/GCFA | Mid | High | Forensics |
| OSCP | Mid | Very High | For pentest crossover |
| CISSP | Senior | High | Management track |
| CEH | Any | Low | Multiple choice; weak signal |

---

## 5 Gaps New Entrants Can Fill

1. **Cloud-native threat hunting** — Azure Sentinel + CloudTrail labs are rare
2. **False-positive-tuned detections** — Most candidates write rules; few tune them
3. **Threat intelligence operationalization** — CTI → detection pipeline automation
4. **Business-risk framing** — Technical findings + business impact = senior signal
5. **SOAR automation** — Python playbooks that scale analyst capacity

---

## Distribution Strategy for Blue Team

1. **LinkedIn** — Optimize headline: "Threat Hunter | Detection Engineer | MITRE ATT&CK"
2. **GitHub** — Portfolio structure: threat-hunting/, detection-engineering/, labs/
3. **Blog** — SEO-friendly: "How to hunt for [technique]" + code snippets
4. **Reddit** — r/netsec monthly hiring thread, r/SecurityCareerAdvice
5. **Conferences** — BSides local chapters (submit talks, volunteer)

---

## Action Plan: 6-Month Timeline

### Month 1-2: Foundation
- [ ] Earn Security+ (if targeting government/contractor)
- [ ] Set up GitHub with professional profile
- [ ] Start security blog
- [ ] Complete 10 HackTheBox machines + write 2 posts

### Month 3-4: Specialization
- [ ] Build 3-5 documented threat hunts (hypothesis-driven)
- [ ] Write 5-10 detection rules with tuning notes
- [ ] Complete cloud threat hunting lab (Azure Sentinel)
- [ ] Publish 2 blog posts on detection engineering

### Month 5-6: Differentiation
- [ ] Contribute to Sigma or Yara-Rules (merged PR)
- [ ] Submit talk to BSides local
- [ ] Build SOAR playbook or automation script
- [ ] Achieve top 10% CTF ranking

---

*Generated with research synthesis on 2026-06-17*
