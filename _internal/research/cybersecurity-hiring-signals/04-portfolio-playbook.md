# Portfolio Playbook: From Zero to Frontier Lab Hire

> **Purpose:** Actionable 12-month roadmap for building a cybersecurity portfolio that gets you hired at frontier labs and elite firms.
> **Domains:** ThreatOps, Cryptography, Pen Testing, Red Team, Adversary Emulation
> **Last updated:** 2026-06-17

---

## The Hiring Formula (Cross-Domain)

```
Security Thinking (40%) + Observable Proof-of-Work (35%) + Soft Skills (15%) + Credentials (10%) = HIRED
```

**Security thinking:** Systematic analysis, pattern recognition, attacker perspective, curiosity about how systems fail.

**Observable proof-of-work:** GitHub repos, documented hunts, detection rules, CTF writeups, CVEs, blog posts, conference talks.

**Soft skills:** Communication, problem-solving, collaboration, willingness to learn.

**Credentials:** Certifications, degrees, clearances.

---

## 12-Month Roadmap by Starting Point

### Track A: Starting from Zero (No Security Experience)

| Month | Focus | Key Deliverables |
|-------|-------|------------------|
| 1 | Foundation | Security+ study (2-3 hrs/day); set up home lab |
| 2 | Foundation | Pass Security+; complete 10 TryHackMe rooms; write 1 blog post |
| 3 | Specialization | Pick domain (blue team vs. offensive); start domain-specific learning |
| 4 | Projects | Build first 3 projects in chosen domain; GitHub repo with README |
| 5 | Visibility | Start blog (1 post/2 weeks); optimize LinkedIn; join r/netsec |
| 6 | CTF | Join HackTheBox; complete 15 machines; write 3 writeups |
| 7 | Open Source | First contribution to established project (Sigma, Yara, Metasploit) |
| 8 | Advanced Cert | Start OSCP or GCIH (depending on domain) |
| 9 | Portfolio Polish | 5-10 projects, 10+ blog posts, consistent GitHub activity |
| 10 | Networking | Submit talk to BSides; attend 1 conference; engage on Twitter |
| 11 | Job Ready | Resume polished, portfolio website live, referrals secured |
| 12 | Apply | Target 20 roles; leverage network; interview with portfolio ready |

### Track B: Career Changer (IT Background)

| Month | Focus | Key Deliverables |
|-------|-------|------------------|
| 1 | Bridge | Document existing IT skills as security-relevant; set up lab |
| 2 | Projects | Build 2 projects showing security application of IT knowledge |
| 3 | Visibility | Start blog; write "How I transitioned from IT to security" |
| 4 | Specialization | Deep dive into chosen domain; start advanced cert |
| 5 | CTF | HackTheBox Pro Hacker rank pursuit; write detailed writeups |
| 6 | Open Source | Contribute to 1 project; build 1 original tool |
| 7 | Portfolio | 5+ projects, 5+ blog posts, active GitHub |
| 8 | Networking | Attend BSides; engage on LinkedIn; find mentor |
| 9 | Cert | Pass OSCP or GCIH |
| 10 | Speaking | Submit talk proposal; write "lessons learned" series |
| 11 | Refine | Portfolio website; resume with quantified accomplishments |
| 12 | Apply | Target roles at MSSPs first (fastest path), then specialize |

### Track C: Experienced Professional (Pivoting Within Security)

| Month | Focus | Key Deliverables |
|-------|-------|------------------|
| 1 | Assessment | Audit existing portfolio against signal hierarchy; identify gaps |
| 2 | Specialization | Choose new domain; map transferable skills |
| 3 | Projects | Build 3 projects demonstrating new domain expertise |
| 4 | Visibility | Blog series: "What I learned switching from X to Y" |
| 5 | CTF | Compete in domain-relevant CTFs; document thoroughly |
| 6 | Open Source | Contribute to 2+ projects in new domain |
| 7 | Cert | Advanced cert in new domain (OSEP, CRTO, GCIH) |
| 8 | Research | Publish 1 original research piece or tool |
| 9 | Speaking | Submit to BSides or regional conference |
| 10 | Networking | Connect with hiring managers in target domain |
| 11 | Portfolio | 8+ projects, 15+ blog posts, conference talk scheduled |
| 12 | Apply | Target senior roles; leverage existing network |

---

## The Portfolio Structure

### GitHub Organization
```
your-github/
├── threat-hunting/              (blue team)
│   ├── hunt-01-lateral-movement/
│   ├── hunt-02-persistence/
│   └── queries/ (KQL, SPL, Sigma)
├── detection-engineering/       (blue team)
│   ├── sigma-rules/
│   ├── yara-rules/
│   └── tuning-notes/
├── adversary-emulation/         (red team)
│   ├── apt28-emulation/
│   ├── apt29-emulation/
│   └── c2-profiles/
├── exploit-development/         (offensive)
│   ├── cve-pocs/
│   └── custom-tools/
├── cryptanalysis/               (crypto)
│   ├── timing-attacks/
│   └── post-quantum/
├── ctf-writeups/
│   ├── hackthebox/
│   ├── tryhackme/
│   └── defcon-2026/
├── labs/
│   ├── siem-lab/
│   ├── edr-lab/
│   └── cloud-security-lab/
└── README.md (portfolio overview)
```

### README.md Template
```markdown
# Security Portfolio — [Your Name]

**Target role:** [Threat Hunter | Red Team Operator | Cryptographer | etc.]
**Location:** [City, Remote]
**Contact:** [email] | [LinkedIn] | [Twitter]

## Verified Accomplishments
- Published CVEs: [list with CVSS scores]
- Bug Bounty: [Hall of Fame entries, total earnings]
- CTF: [rankings, notable finishes]
- Blog: [link to Medium/personal blog]

## Projects
### [Project 1 Name]
[One-line description]. [Tech stack]. [Link to repo].

### [Project 2 Name]
[One-line description]. [Tech stack]. [Link to repo].

## Certifications
- [Cert Name] — [Date]

## Writing
- [Blog Post Title] — [Date] — [Link]
```

---

## Blog Content Calendar (Sustainable)

### Frequency: 1 post every 2 weeks (26 posts/year)

**Week 1-2:** "How to hunt for [technique]" — evergreen, SEO-friendly
**Week 3-4:** "I analyzed [CVE/incident] — here's what I found" — timely
**Week 5-6:** Tool review or lab setup guide — practical
**Week 7-8:** "Lessons from [CTF challenge]" — demonstrates skill
**Week 9-10:** Methodology post — "How I approach [problem]"
**Week 11-12:** Research update — "What I'm learning now"

**SEO tips:**
- Use keywords from job descriptions (MITRE ATT&CK, threat hunting, detection engineering)
- Include code snippets (KQL, Python, SPL) — they rank well
- Link to your GitHub repos
- Cross-post to LinkedIn

---

## LinkedIn Optimization

### Headline Formula
```
[Role] | [Specialization] | [Key Framework] | [Proof Point]
```
**Examples:**
- "Threat Hunter | Cloud Security | MITRE ATT&CK | 3 Published CVEs"
- "Red Team Operator | Adversary Emulation | OSCP + OSEP | DEF CON Speaker"
- "Cryptographer | Post-Quantum Security | NIST Standards | Apple Hall of Fame"

### About Section Structure
1. **What you do** (1 sentence)
2. **Proof points** (2-3 bullets with quantified accomplishments)
3. **What you're looking for** (1 sentence)

### Content Strategy
- 1-2 posts/week
- Mix: technical insights, lessons learned, tool reviews, industry commentary
- Engage with hiring managers at target companies
- Comment thoughtfully on others' posts (not just "great post!")

---

## CTF Strategy (Efficient)

### For Blue Team Candidates
- **TryHackMe:** Defensive Security path (structured, beginner-friendly)
- **Blue Team Village CTFs** (DEF CON, BSides)
- **CyberDefenders** (SOC analyst challenges)
- Target: Top 1% TryHackMe + 5 detailed writeups

### For Offensive Candidates
- **HackTheBox:** Pro Hacker rank (30+ machines)
- **Pwnable.kr / Pwnable.tw** (binary exploitation)
- **Cryptohack** (cryptography)
- Target: Top 10% HTB + 10 detailed writeups + 2 CTF competition finishes

### For Red Team Candidates
- **HackTheBox:** Pro Hacker + Active Directory tracks
- **PentesterLab** (web app security)
- **VulnHub** (custom vulnerable machines)
- Target: HTB Pro Hacker + AD mastery + 1 custom vulnerable lab

---

## Certification Roadmap by Domain

### Blue Team / ThreatOps
| Timeline | Cert | Purpose |
|----------|------|---------|
| Month 1-3 | CompTIA Security+ | Baseline, DoD compliance |
| Month 4-6 | GIAC GCIH | Incident response |
| Month 7-9 | GIAC GCFE | Forensics |
| Month 10-12 | CISSP | Senior/management track |

### Offensive / Pen Testing
| Timeline | Cert | Purpose |
|----------|------|---------|
| Month 1-4 | OSCP | Table stakes |
| Month 5-7 | OSEP or CRTO | Differentiator |
| Month 8-10 | OSWE | Web app specialization |
| Month 11-12 | OSCE3 or CRTE | Elite signal |

### Cryptography
| Timeline | Cert | Purpose |
|----------|------|---------|
| Month 1-6 | OSCP or Security+ | Baseline security knowledge |
| Month 7-12 | Domain-specific research | No cert substitute for published research |

**Note for crypto:** Certifications matter less than published research. Focus on:
- Cryptanalysis implementations (GitHub)
- Side-channel attack demonstrations
- Post-quantum cryptography implementations
- Conference talks or academic papers

---

## Monthly Checklist

### Every Month
- [ ] 2 blog posts published
- [ ] 1 GitHub project updated or created
- [ ] 5+ LinkedIn posts
- [ ] 3+ meaningful Reddit comments
- [ ] 1 CTF challenge completed (with writeup)

### Every Quarter
- [ ] Portfolio audit: what's working, what's missing?
- [ ] 1 open-source contribution (merged PR)
- [ ] 1 networking event (virtual or in-person)
- [ ] Resume update with new accomplishments

### Every 6 Months
- [ ] 1 conference talk submission
- [ ] 1 mentor check-in
- [ ] Job market assessment: are you competitive?
- [ ] Portfolio website refresh

---

## Red Flags to Avoid

### Portfolio Red Flags
- [ ] No README documentation
- [ ] Abandoned projects (last commit >6 months)
- [ ] Copy-paste code without attribution
- [ ] No evidence of understanding the code
- [ ] Only beginner tutorials, no original research

### Application Red Flags
- [ ] Certifications only, no projects
- [ ] Vague technical descriptions
- [ ] No verifiable accomplishments
- [ ] No communication skills evidence
- [ ] Inconsistent story ("5 years experience" with no portfolio)

### Interview Red Flags
- [ ] Can't explain your own code
- [ ] No methodology for approaching problems
- [ ] Only knows tools, not principles
- [ ] Can't explain findings to non-technical audience

---

## Quick-Start: This Week

1. **Day 1:** Set up GitHub profile with professional README
2. **Day 2:** Create LinkedIn headline using formula above
3. **Day 3:** Choose your domain (blue team, offensive, crypto, red team)
4. **Day 4:** Set up home lab (SIEM, vulnerable machines, or crypto environment)
5. **Day 5:** Start first project (keep it small, document everything)
6. **Day 6:** Write first blog post ("What I'm building and why")
7. **Day 7:** Share on LinkedIn, engage with 3 security professionals

---

## Resources

### Courses & Certs
- Offensive Security: OSCP, OSEP, OSWE, OSCE3
- TCM Security: CRTP, CRTE
- SANS: GCIH, GCFE, GXPN, GREM
- CompTIA: Security+

### Platforms
- HackTheBox: hackthebox.com
- TryHackMe: tryhackme.com
- CyberDefenders: cyberdefenders.org
- PentesterLab: pentesterlab.com
- Cryptohack: cryptohack.org
- OverTheWire: overthewire.org

### Communities
- r/netsec, r/cybersecurity, r/AskNetsec, r/SecurityCareerAdvice
- Discord: HackTheBox, TryHackMe, BloodHound
- Twitter/X: Follow security researchers, tool authors, hiring managers

### Research & Tools
- MITRE ATT&CK: attack.mitre.org
- Sigma: github.com/SigmaHQ/sigma
- Atomic Red Team: github.com/redcanaryco/atomic-red-team
- Sliver C2: github.com/BishopFox/sliver

---

*Generated with research synthesis on 2026-06-17*
