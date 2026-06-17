# Red Team / Adversary Emulation / Black Hat Research Hiring Signals

> **Domain:** Red team operations, adversary emulation, offensive security research, CTF, wargames, security simulations
> **Research basis:** Job postings from Mandiant, CrowdStrike, Microsoft Offensive Research, Google TAG, Bugcrowd + community hiring signals

---

## Top 10 Keywords from Job Descriptions

1. **"Adversary emulation" / "Adversarial simulation"** — Core competency, not just pentesting
2. **"EDR evasion" / "Detection bypass"** — Defeating Falcon, Defender, CrowdStrike
3. **"MITRE ATT&CK"** — Framework fluency is table stakes
4. **"C2 framework"** — Cobalt Strike, Sliver, Mythic, Empire, Covenant
5. **"Payload development"** — Custom shellcode, loaders, stagers
6. **"Lateral movement"** — Active Directory, Kerberos, token manipulation
7. **"Privilege escalation"** — Windows/Linux kernel exploitation
8. **"Threat intelligence"** — Translating real-world TTPs into emulation plans
9. **"Purple team" / "Red-blue collaboration"** — Working with defenders
10. **"OPSEC" / "Operational security"** — Infrastructure design, C2 profiles, tradecraft

---

## Top 5 Portfolio Signals

### #1: Published Research + Conference Talks (40% weight)
- Black Hat, DEF CON, Blue Team Village — speaking slots are gold standard
- Blog posts on offensive techniques (Medium, personal site)
- GitHub repos with 100+ stars
- CVE disclosures — even one carries significant weight
- MITRE ATT&CK contributions (adversary emulation plans)

> **Hiring manager signal:** "Security community participation (conference speaker, tool development contributor)" is explicitly listed as preferred at Mandiant, CrowdStrike, and Microsoft.

### #2: CTFTime Rankings (Top 50 globally = credible)
- **Top 100** = credible signal
- **Top 10** = strong differentiator
- Specific CTFs matter more than volume

**Prestige ranking:**
| CTF | Prestige | Signal |
|-----|----------|--------|
| DEF CON CTF | ⭐⭐⭐⭐⭐ | Highest (invite-only) |
| PlaidCTF | ⭐⭐⭐⭐⭐ | PPP-organized, top 20 |
| ASIS CTF | ⭐⭐⭐⭐ | International, difficult |
| TokyoWesterns | ⭐⭐⭐⭐ | Consistently high difficulty |
| Shellphish CTF | ⭐⭐⭐⭐ | Legendary organizer |
| HackTheBox CTF | ⭐⭐⭐ | Good for credibility |

> **Reality check:** CTFTime top 50 + published writeups + conference talk > CTFTime top 10 alone.

### #3: Hands-On Lab Experience (Documented)
- HackTheBox / TryHackMe progression with documented journey
- Vulnerable infrastructure you built yourself
- Purple team exercises with write-ups
- National Cyber Range / CyberVAN (if accessible)

**Key:** Document what you learned, not just what you completed.

### #4: Certifications (Stacked, not single)
| Tier | Cert | Cost | Recognition |
|------|------|------|-------------|
| Table Stakes | OSCP | $1,499 | ✅✅✅ Excellent |
| Differentiator | OSEP / CRTO | $499-$2,749 | ✅✅ Good |
| Elite | OSCE3 / CRTE | $2,749 | ✅✅✅ Excellent |

> **Hiring manager insight:** 91% prefer certified candidates. OSCP is floor; OSEP/CRTO/OSCE3 are ceiling.

### #5: GitHub Portfolio (Quality > Quantity)
**High-signal repos:**
- Contributions to Sliver (11.3K stars), Empire (8K stars), Covenant (5K stars)
- Original tools with documentation (200+ stars beats 1K of abandoned code)
- Exploit development (public POCs for CVEs)
- Adversary emulation content (MITRE ATT&CK implementations)
- Infrastructure-as-code (C2 profiles, OPSEC tooling)

**Red flags:** No docs, abandoned >2 years, copy-paste tutorial code.

---

## Most Prestigious CTFs & Wargames

### Tier 1: Invitation-Only
| CTF | Notes |
|-----|-------|
| DEF CON CTF | Top 8 teams only; if you're here, you're known |
| PlaidCTF | Organized by PPP; top 20 teams |
| ASIS CTF | International, consistently difficult |

### Tier 2: Open but Highly Competitive
| CTF | Notes |
|-----|-------|
| TokyoWesterns CTF | Top 10 finish = strong signal |
| UIUCTF | University of Illinois, well-respected |
| Balsn CTF | Taiwan-based, high quality |

### Tier 3: Accessible but Valuable
| CTF | Notes |
|-----|-------|
| HackTheBox CTF | Top 100 finish = credible |
| TryHackMe Events | Beginner-friendly |
| PicoCTF | Educational, good for entry-level |

### Wargame Platforms
| Platform | Type | Hiring Value |
|----------|------|--------------|
| National Cyber Range (NCR) | Government simulation | High (if accessible) |
| CyberVAN | High-fidelity enterprise | High (if accessible) |
| OverTheWire | Wargame | Medium (Bandit, Natas, Leviathan) |

---

## How to Document Adversary Simulation Experience

### Format 1: Case Study (Blog Post)
```
"Emulating APT28 Against Enterprise AD: Lessons from a Red Team Exercise"

1. Threat actor profile (TTPs from MITRE ATT&CK)
2. Emulation plan (which techniques replicated)
3. Technical execution (tools, payloads, C2)
4. Detection gaps identified
5. Defensive recommendations
6. Lessons learned
```

### Format 2: GitHub Repository
```
adversary-emulation-apt28/
├── README.md (threat actor overview + ATT&CK mapping)
├── emulation-plan.md (step-by-step execution)
├── payloads/ (custom shellcode, loaders)
├── c2-profiles/ (Sliver/Cobalt Strike profiles)
├── detection-evasion/ (EDR bypass techniques)
└── reporting/ (sample findings document)
```

### Specific Techniques to Document
1. **Lateral movement:** Kerberoasting, DCSync, token impersonation
2. **Privilege escalation:** Windows kernel exploits, Linux privesc
3. **EDR evasion:** Direct syscalls, userland unhooking, process injection variants
4. **C2 operations:** Custom profiles, DNS tunneling, HTTP beaconing
5. **Persistence:** Registry modifications, scheduled tasks, WMI events
6. **Data exfiltration:** Covert channels, DNS exfiltration, encrypted C2

---

## CTF Player → Professional Red Teamer: The Transition

### The Gap (What CTF Doesn't Teach)
| Skill | CTF | Red Team | How to Bridge |
|-------|-----|----------|---------------|
| Speed | 48-hour race | Weeks/months, stealth | Slow down; practice OPSEC |
| Reporting | Flag submission | Executive + technical reports | Write detailed findings docs |
| Evasion | Not required | Core competency | Study EDR/AV internals |
| Methodology | Exploit-focused | Threat-actor-focused | Learn MITRE ATT&CK deeply |
| Collaboration | Team competition | Purple team exercises | Participate in internal assessments |

### 3-Month Transition Plan

**Month 1: Deepen Adversary Knowledge**
- Study 5 real-world threat actors (APT28, Lazarus, FIN7)
- Map TTPs to MITRE ATT&CK
- Read threat intel reports (Mandiant, CrowdStrike, Recorded Future)
- Document: 1 blog post on a threat actor's techniques

**Month 2: Build Evasion Expertise**
- Take OSEP or CRTO course
- Study EDR internals (Falcon, Defender, SentinelOne)
- Develop custom payloads (C, C++, Rust)
- Document: GitHub repo with EDR evasion techniques

**Month 3: Demonstrate Operational Capability**
- Participate in purple team exercise
- Build adversary emulation lab (MITRE ATT&CK technique implementation)
- Write technical report (findings + recommendations)
- Document: Case study blog post + GitHub repo

---

## Compensation Ranges (2026)

### By Role Level
| Role | Base Salary | Total Comp |
|------|-------------|-----------|
| Junior Red Team Operator (0-2 yrs) | $120K-$150K | $150K-$180K |
| Red Team Operator (2-5 yrs) | $160K-$200K | $200K-$260K |
| Senior Red Team Operator (5-7 yrs) | $168K-$233K | $244K-$320K |
| Principal Red Team Operator (7+ yrs) | $230K-$319K | $334K-$450K+ |
| AI Security Red Teamer | $183K-$255K | $302K-$380K |

### By Employer Tier
- **FAANG + Frontier AI labs:** +20-30% premium
- **Mandiant/CrowdStrike/Bugcrowd:** Market rate
- **Government contractors (with clearance):** +15-25% premium

---

## What "Black Hat Research" Means in Hiring

In hiring, "black hat research" is reframed as **"offensive research in a defensive context."**

### Acceptable Research
- "EDR Evasion Techniques: A Technical Deep Dive" (with mitigations)
- "Bypassing Windows Defender: Detection Gaps and Fixes"
- "Lateral Movement in Azure AD: TTPs and Detection"
- CVE disclosures with responsible disclosure

### Unacceptable Research
- Malware-as-a-service tutorials
- Ransomware development guides
- Botnet construction documentation

### How to Position It
> "I researched EDR evasion techniques to understand detection gaps. My findings identified 3 novel bypass methods, all reported to vendors with mitigations included in my published report."

---

## GitHub Repos That Get Red Teamers Hired

### C2 Frameworks & Implants
| Repo | Stars | Category |
|------|-------|----------|
| Sliver | 11.3K | Modern Cobalt Strike alternative |
| Empire | 8K | PowerShell post-exploitation |
| Covenant | 5K | .NET C2 framework |
| Mythic | 3K | Modular C2 framework |

### Exploitation & Payload Development
| Repo | Stars | Category |
|------|-------|----------|
| Metasploit | 33K | Industry standard |
| Impacket | 14K | Network protocol library |
| Pwntools | 10K | Exploit dev toolkit |

### Adversary Emulation
| Repo | Stars | Category |
|------|-------|----------|
| CALDERA | — | MITRE adversary emulation platform |
| Atomic Red Team | — | Technique implementations |

### What Makes a Repo Hire-Worthy
1. Clear documentation (README, examples, use cases)
2. Active maintenance (commits within last 6 months)
3. Community engagement (issues, PRs, discussions)
4. Technical depth (not copy-paste code)
5. Real-world applicability

---

## Social Proof & Visibility

### Twitter/X Security Community
- Regular technical posts on offensive techniques
- Engagement with security researchers
- Sharing research findings with proper attribution
- 1K+ followers = credible signal

### Conference Speaking Prestige
1. Black Hat USA/Europe — Highest (peer-reviewed)
2. DEF CON — High (Red Team Village, Arsenal)
3. SANS Security Summit — High
4. Usenix Security — High (academic)
5. Regional BSides — Medium (good for building portfolio)

### Bug Bounty Rankings
- **HackerOne top 100** = credible
- **Bugcrowd Crowdforce** = elite signal (invite-only)
- Combined with published research and CTF performance = strong candidacy

---

## Employer-Specific Deep Dives

### Mandiant (Google Cloud)
- 2-5 years red team/pentest experience
- OSCE, OSEP, OSEE, OSCP, CCSAS, CCT, or SANS certs
- Tool development (Python, C#, C++, Rust, Nim)
- Threat actor intelligence incorporation
- Public speaking / reporting skills

### CrowdStrike
- 5+ years cloud security + red team operations
- EDR bypass and tampering expertise
- AWS/Azure/GCP deep knowledge
- MITRE ATT&CK fluency
- Reverse engineering (IDA, Ghidra, WinDbg)

### Microsoft Offensive Research
- 5+ years red teaming / offensive security
- C2 framework design and implant development
- Adversary emulation at scale
- AI/ML security research (emerging)
- Agentic systems and LLM-driven workflows

### Google TAG (Threat Analysis Group)
- 2-3 years offensive security (red teaming, vuln research, pentest)
- Custom exploit development
- Security control bypass capability
- Cloud environment expertise
- Excellent communication skills

---

## Action Plan: 6-Month Portfolio Build

### Month 1: Foundation
- [ ] Earn OSCP (if targeting entry-level)
- [ ] Create GitHub with professional profile
- [ ] Start personal blog
- [ ] Join CTF team

### Month 2: Skill Building
- [ ] Complete OSEP or CRTO course
- [ ] Build adversary emulation lab (1 threat actor, 5 techniques)
- [ ] Publish 1 blog post on adversary emulation
- [ ] Contribute to 1 open-source red team project

### Month 3: Demonstration
- [ ] Publish GitHub repo with adversary emulation content
- [ ] Participate in 1 CTF competition (document writeup)
- [ ] Write 1 technical blog post on evasion technique
- [ ] Submit talk proposal to regional conference (BSides)

### Month 4: Amplification
- [ ] Publish 2 more blog posts
- [ ] Release 1 original tool on GitHub (even if small)
- [ ] Speak at 1 local meetup or BSides
- [ ] Engage on Twitter/X (daily posts on research)

### Month 5: Credibility
- [ ] Publish research on novel technique (with responsible disclosure)
- [ ] Contribute to MITRE ATT&CK or Atomic Red Team
- [ ] Participate in purple team exercise
- [ ] Submit talk to Black Hat or DEF CON

### Month 6: Positioning
- [ ] Update resume with all accomplishments
- [ ] Create portfolio website (GitHub Pages)
- [ ] Network with red team leaders (LinkedIn, Twitter, conferences)
- [ ] Apply to target employers (Mandiant, CrowdStrike, Microsoft, Google)

---

## Final Key Findings

| Finding | Impact | Action |
|---------|--------|--------|
| OSCP is table stakes | Required for entry | Get it if you don't have it |
| OSEP/CRTO is differentiator | Separates mid-level | Pursue after OSCP |
| Published research > CTF ranking | Blog posts + talks > score | Write 5+ blog posts |
| GitHub repos need documentation | Code without docs = no signal | Document everything |
| Conference talks = credibility | 1 Black Hat talk = 50 blog posts | Submit to CFP |
| CTFTime top 50 is credible | Top 100 = baseline, top 10 = strong | Participate in prestigious CTFs |
| EDR evasion is core skill | Every job posting mentions it | Study EDR internals deeply |
| MITRE ATT&CK fluency required | Appears in every JD | Map all work to ATT&CK |
| AI red teaming = premium | +$20K-$30K | Consider specialization |
| Clearance = premium | TS/SCI = +15-25% | Consider government contracting |

---

*Generated with research synthesis on 2026-06-17*
