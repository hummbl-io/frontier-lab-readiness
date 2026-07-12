# Distribution Plan: Launch Sequence & Traffic Strategy

> Research date: 2026-06-17
> Sources: 24,000+ Show HN analysis, HN guidelines, r/MachineLearning rules, Twitter/X algorithm research, ML newsletter analysis, awesome-list submission processes

---

## 1. Decision: Personal vs. Org GitHub

### Recommendation: **Personal Account for All 5 Repos**

**Why personal wins for hiring:**
1. **Hiring signal clarity** — Recruiters trace work to a specific person
2. **Founder attribution** — GitHub shows your personal contribution graph
3. **Authenticity** — "I built this" is stronger than "Organization X built this"
4. **Simpler discovery** — Your GitHub profile IS your portfolio

**When to add an org:**
- After repos hit 10K+ stars
- When you have collaborators
- When you form a company

**Practical path:**
- Phase 1 (now): All repos on `github.com/reubenbowlby/`
- Phase 2 (future): Create `github.com/hummbl-labs/` org, transfer repos while keeping personal profile as primary portfolio

---

## 2. Primary Distribution Surfaces (Ranked by Impact)

| Rank | Surface | Timing | Effort | Expected Impact | Audience |
|---|---|---|---|---|---|
| 1 | **Hacker News Show HN** | Day 1, 8-10am PT | High | 1K-3K stars | Technical decision-makers |
| 2 | **GitHub Trending** | Auto (Day 1-3) | Zero | 2K-5K stars | Global developers |
| 3 | **r/MachineLearning Self-Promo Thread** | Day 1, 4pm PT | Medium | 500-1.5K stars | 2.9M ML practitioners |
| 4 | **Twitter/X Thread** | Day 1, 6pm PT | Medium | 500-2K stars | Researchers, founders |
| 5 | **Blog Post (personal domain)** | Day -1 (before launch) | High | 200-1K stars | Learners, practitioners |
| 6 | **Awesome Lists** | Week 2-3 | Medium | 50-200 stars | Permanent discovery |
| 7 | **ML Newsletters** | Week 2 | Low | 100-500 stars | Niche researchers |

**Note:** "Day 1" refers to the launch day of the *first* repo or the *meta-announcement* (not each individual repo).

---

## 3. The 4-Week Launch Sequence

### Week 0: Pre-Launch Preparation

**Days 1-3: Content Creation**
- [ ] Write blog post: "I Built 5 ML Systems to Understand Frontier Lab Work"
- [ ] Create demo video/GIF for each repo (15-30 seconds)
- [ ] Prepare Colab notebook with all 5 repos integrated

**Days 4-5: HN Preparation**
- [ ] Draft 3 title variants for Show HN
- [ ] Prepare first-comment context (what is this, why it matters)
- [ ] Test all repos on a clean machine (fresh clone, fresh venv)

**Day 6: Profile Polish**
- [ ] Update GitHub profile README with narrative arc
- [ ] Pin all 5 repos to profile
- [ ] Add "How They Connect" section to each README

**Day 7: Final QA**
- [ ] Run `make lint && make test` on all 5 repos
- [ ] Verify all badges render correctly
- [ ] Check all links work

---

### Week 1: Launch Week

#### Tuesday (Day 0) — Launch Day

**8:00am PT — Push to GitHub**
- Make all 5 repos public (if not already)
- Push any final README updates
- Verify CI badges are green

**8:30am PT — Show HN Post**
- Title option A: "Show HN: I built 5 ML systems to understand frontier lab work"
- Title option B: "Show HN: From-scratch JAX transformer, agentic kernel optimizer, and 3 more ML systems"
- Title option C: "Show HN: A reproducible ML systems stack — train, benchmark, optimize, evaluate"
- **First comment:** "I built these over 6 months to understand the full ML systems lifecycle. Each repo is standalone but they connect: train a transformer → benchmark it → optimize with LoRA/quantization → generate kernels automatically → evaluate the agents doing the optimization. Happy to answer questions."

**9:00am - 2:00pm PT — Monitor HN**
- Respond to technical questions
- Be respectful, curious, not defensive
- Share specific metrics when asked
- Link to Colab notebook for "can I try it?"

**4:00pm PT — Reddit**
- Post to r/SideProject: "I built a reproducible ML systems stack"
- Post to r/IndieHackers (if relevant)
- Use the weekly r/MachineLearning Self-Promotion Thread

**6:00pm PT — Twitter/X**
- Thread (5 tweets):
  - Tweet 1: Hook — "I spent 6 months building 5 ML systems to understand how frontier labs work"
  - Tweet 2: The transformer (tiny-jax-transformer) — "First, I reproduced Chinchilla scaling laws from scratch in JAX"
  - Tweet 3: The benchmark (local-inference-bench) — "Then I built a modular benchmarking framework"
  - Tweet 4: The optimizer (kernel-harness + post-training-toolkit) — "Then I built an agentic kernel optimizer"
  - Tweet 5: CTA — "All repos are open source. Colab notebook: [link]. Questions welcome."
- Pin to profile

#### Wednesday (Day +1)

**Morning:**
- "Day 1 recap" tweet with metrics (stars, forks)
- Share interesting HN comments
- Thank supporters

**All day:**
- Monitor GitHub issues
- Respond to issues within 4 hours
- Fix any quick bugs immediately

#### Thursday-Friday (Days +2-3)

- Post to r/LocalLLaMA (if LLM-relevant)
- Post to r/programming (technical deep dive)
- Monitor all platforms, engage with replies
- Ship quick improvements based on feedback

---

### Week 2: Secondary Distribution

| Day | Action | Platform |
|---|---|---|
| 9 | Publish technical blog post | Personal blog / Medium / dev.to |
| 9 | Submit to Papers With Code | paperswithcode.com |
| 10 | Email Import AI (jack@importai.substack.com) | Newsletter |
| 10 | Email The Batch (deeplearning.ai) | Newsletter |
| 11 | Submit to awesome-jax | GitHub PR |
| 12 | Submit to awesome-production-ML | GitHub PR |
| 13 | Monitor GitHub issues/PRs | GitHub |
| 14 | Community engagement | HN/Reddit/Twitter |

**Blog post topic:** "How I Reproduced Chinchilla Scaling Laws in 300 Lines of JAX"
- Technical depth with accessibility
- Include what went wrong
- Link to all 5 repos
- Set as canonical URL

---

### Week 3: Sustained Engagement

| Day | Action |
|---|---|
| 15-17 | Respond to all GitHub issues/PRs |
| 16 | Follow-up blog post: "Lessons from Open-Sourcing 5 ML Systems" |
| 17 | Submit to additional awesome lists (Efficient-ML, System-for-ML) |
| 18 | Share community contributions (if any PRs merged) |
| 19 | Engage with related projects (comment on vLLM, Ollama issues) |

---

### Week 4: Consolidation

| Day | Action |
|---|---|
| 21 | Ship improvements from Week 1-3 feedback |
| 23 | Publish "Week 1 Retrospective" — what worked, what flopped |
| 25 | Plan next phase (integration Colab, documentation site) |
| 28 | Set up monitoring for long-tail traffic |

---

## 4. Platform-Specific Guidelines

### Hacker News Show HN

**Critical rules:**
- Must be something you made that people can try
- Must be available to discuss in comments
- No asking friends to upvote
- New features (v1.3.1) aren't substantive enough
- Landing pages / fundraisers are NOT allowed

**Title formula that works:**
- "Show HN: I [built/made/wrote] [thing] to [solve problem]"
- Parentheticals help: "(written in JAX)", "(open source)", "(educational)"
- "I built" outperforms "We built"

**First-comment formula:**
1. What it is (1 sentence)
2. Why you built it (1 sentence)
3. What's unique about it (1 sentence)
4. How to try it (1 sentence)
5. Invite questions

### r/MachineLearning

**Strict requirements:**
- 300 combined karma + 60-day account age
- Use weekly [D] Self-Promotion Thread for launches
- Required tags: [R] Research, [P] Project, [D] Discussion, [N] News
- No pure promotional content without technical depth

**What works in main feed:**
- "I reproduced [paper] and here's what I learned"
- Include methodology, metrics, limitations
- Example: "[P] I Reproduced Chinchilla Scaling Laws in JAX — here's the repo and what I learned about numerical precision"

### Twitter/X

**Algorithm signals that boost engagement:**
- Reply engagement (respond to replies in first 6 hours)
- Media boost (include images/GIFs)
- Verified account boost
- Consistent niche (don't switch topics)

**Thread format:**
- 5 tweets, ~280 chars each
- Lead with the hook (problem statement)
- Show architecture/technical depth
- End with surprising data point
- Link to Colab in final tweet

---

## 5. Expected Metrics

### Cumulative Impact (Conservative Estimates)

| Week | Stars | Forks | Issues | Source |
|---|---|---|---|---|
| Week 1 | 2,000-5,000 | 100-250 | 5-15 | HN + Reddit + Twitter |
| Week 2 | +500-1,500 | +50-100 | +3-8 | Blog + Newsletters |
| Week 3 | +100-300 | +20-50 | +2-5 | Awesome lists |
| Week 4 | +50-100 | +10-20 | +1-3 | Long-tail |
| **Month 1 Total** | **2,650-6,900** | **180-420** | **11-31** | — |

**Note:** These are conservative estimates for a first-time launch. A strong launch can 2-3x these numbers.

### Key Metrics to Track

| Metric | Tool | Target |
|---|---|---|
| Stars/day | GitHub API | Peak Day 1-2 |
| Forks | GitHub API | 10-15% of stars |
| Issues/PRs | GitHub API | Community engagement signal |
| Referrer traffic | GitHub Insights | Which platform drives most |
| HN ranking | hn.algolia.com | Top 10 |
| Twitter impressions | Twitter Analytics | 10K+ for thread |

---

## 6. Content Calendar (Ongoing)

### Month 1: Launch
- Week 1: Show HN + Reddit + Twitter
- Week 2: Blog post + newsletters
- Week 3: Awesome lists + follow-up blog
- Week 4: Retrospective + improvements

### Month 2: Depth
- Blog post: "Paper-Faithful LoRA: What PEFT Hides"
- Blog post: "How I Built an Agentic Kernel Optimization Loop"
- Twitter thread on each repo
- Submit to additional awesome lists

### Month 3: Integration
- Publish Colab notebook
- Build documentation site
- Write: "A Complete ML Systems Stack in 5 Repos"
- Cross-promote on related projects

### Month 4: Community
- Contribute to vLLM or Ollama (benchmarking PR)
- Write arXiv preprint on scaling law reproduction
- Present at local ML meetup or online
- Continue blog cadence (1 post/month)

---

## 7. Risk Mitigation

| Risk | Mitigation |
|---|---|
| HN post flops | Prepare 3 title variants; post at optimal time; engage actively |
| Repos get criticized for being "toy" | Emphasize educational intent; show production-grade signals (tests, CI) |
| No community engagement | Start by engaging with related projects (vLLM, nanoGPT issues) |
| Blog posts get no traffic | Cross-post to Medium/dev.to with canonical URL; share on Twitter |
| Awesome list PRs rejected | Wait until 100+ stars; follow contribution guidelines exactly |

---

## 8. Success Criteria

**Month 1:**
- [ ] 2,000+ total stars across all 5 repos
- [ ] Front page of HN for 3+ hours
- [ ] 10+ meaningful GitHub issues/PRs
- [ ] 1 blog post with 1,000+ views

**Month 3:**
- [ ] 5,000+ total stars
- [ ] Featured in 2+ awesome lists
- [ ] 1 newsletter mention
- [ ] Colab notebook with 100+ runs

**Month 6:**
- [ ] 10,000+ total stars
- [ ] 1+ OSS contribution to major project
- [ ] 1 arXiv preprint
- [ ] 3+ blog posts with sustained traffic
