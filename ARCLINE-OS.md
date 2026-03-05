# Arcline OS — The Studio Playbook

A repeatable 90-180 day operating system for taking a vertical SaaS product from idea to $30K MRR. Built from Zero to One, SaaS Playbook, Traction (EOS), and hard lessons from building FenceCalc, ShieldAI, and FireLog.

---

## The Core Belief

> "Every regulated industry has a $200/mo incumbent that hasn't innovated since 2012, serving customers who hate them but have no alternative."

We find those industries, build a 10× better product at 1/3 the price, and win through speed.

---

## PHASE 0: SCOUT (Days 0-7)
*"Is this worth 90 days of our life?"*

### The Filter (all 5 must be YES)

| # | Question | Why It Matters |
|---|----------|---------------|
| 1 | Is documentation legally mandated? | Customer MUST buy something. Not optional. |
| 2 | Is the current workflow paper-based or Excel? | Means the bar to "10× better" is incredibly low. |
| 3 | Are incumbents charging $150+/mo? | Room for us at $49-99/mo with better margins than they have. |
| 4 | Are there 10,000+ businesses in the US? | Enough TAM to hit $30K MRR (600 customers × $50). |
| 5 | Can we fork our codebase and ship MVP in ≤14 days? | If it takes 6 months, the unit economics don't work at our scale. |

### Scout Deliverables (1 week max)

1. **Market Snapshot** (1 page)
   - TAM: number of businesses, industry size
   - Incumbents: who, what they charge, where they're weak
   - Regulation: which laws/codes mandate documentation
   - Customer profile: who buys, what they search, where they hang out

2. **Competitive Teardown** (1 page)
   - Sign up for every competitor (free trials, demos, screenshots)
   - Document: pricing, UX quality, mobile experience, review sentiment
   - Find the gap: what do users complain about? (G2 reviews, Reddit, Facebook groups)

3. **10 Customer Conversations** (or proxies)
   - Reddit threads, Facebook group posts, forum discussions
   - What language do they use? What's their #1 pain?
   - If you can get 3 real phone calls, even better

4. **Kill/Build Decision**
   - Score against the 5 filters
   - If any filter is NO → kill immediately, no sunk cost
   - If all YES → green light, move to Phase 1

### Framework: Zero to One — "What important truth do very few people agree with you on?"

Our contrarian truth for every product: **"The best software for [niche] doesn't need to do everything. It needs to do the one painful workflow 10× faster than paper, and nothing else."**

Don't build a platform. Build a painkiller.

---

## PHASE 1: BUILD (Days 7-21)
*"Ship something a real customer would pay for."*

### Week 1: Foundation (Days 7-14)

**Day 7-8: Fork & Brand**
- Fork from Arcline platform codebase (Clerk + Neon + Stripe + PDF)
- New Clerk app, new Neon DB, new Stripe account
- Brand: name, logo, colors, domain
- Deploy skeleton to Vercel (proves the stack works)

**Day 9-11: Core Workflow**
- Build THE ONE THING that replaces paper
- FenceCalc → material takeoff calculator
- FireLog → NFPA inspection checklist
- ShieldAI → AI tool approval form
- This is the "would you pay $49/mo for this?" feature

**Day 12-14: Complete Loop**
- Input → Processing → PDF Output
- Customer-facing page (share results)
- E-signature if applicable
- Settings page (company info, logo)

### Week 2: Polish & Ship (Days 14-21)

**Day 14-16: Marketing Site**
- One-page marketing site (hero, features, pricing, CTA)
- 3-5 SEO blog posts targeting primary keywords
- 2-3 comparison pages vs competitors

**Day 17-19: Billing & Onboarding**
- Stripe subscription (monthly + annual)
- 14-day free trial (no credit card)
- Onboarding flow (first-run experience)
- Intercom or similar for support

**Day 20-21: QA & Launch Prep**
- Mobile testing (the customer uses their phone)
- Offline mode if applicable
- Error handling, edge cases
- Seed demo data for screenshots/demos

### Build Principles (from Software as a Science)

1. **Measure build velocity, not features.** Track: days from commit to deploy, bugs per sprint, customer-facing changes per week.
2. **Optimize for learning speed.** Every feature is a hypothesis. Ship it, measure adoption, iterate or kill.
3. **Technical debt is fine for 90 days.** Don't over-architect. You might kill this product in 30 days. Build fast, refactor if it survives.
4. **One repo, one deploy target, one database.** Complexity kills speed. No microservices, no multi-region, no premature scaling.

---

## PHASE 2: TRACTION (Days 21-60)
*"Find 10 people who will pay you money."*

### The Traction Framework (adapted from EOS + Traction by Weinberg/Mares)

You need **one traction channel** that works. Not five. Test three, double down on the winner.

### Channel Testing Sprint (Days 21-35)

Test these three simultaneously. Each gets 5 days of focused effort:

**Channel A: Cold Outbound (Instantly)**
- Scrape 500-1,000 leads from Google Maps / Outscraper
- 3 email sequences, 3 emails each
- Plain text, founder voice, specific to their pain
- Success metric: 2-3% positive reply rate, 5+ demo requests

**Channel B: SEO + Content**
- 10 blog posts targeting long-tail keywords
- 5 comparison pages (vs every competitor)
- 1 "Best [Category] Software 2026" listicle
- Success metric: 100+ organic visits/month within 60 days

**Channel C: Community Seeding**
- Join 5-10 Facebook groups, Reddit subs, forums where customers hang out
- Answer questions, be helpful, mention product where natural
- Success metric: 3+ inbound leads from community in 14 days

### Days 35-45: Double Down

- Which channel produced the most qualified leads?
- Kill the other two. Pour all energy into the winner.
- If none worked → you have a positioning problem, not a distribution problem. Revisit your messaging.

### Days 45-60: Close First 10

- Personal outreach to every trial signup
- Offer to do their first [inspection/estimate/report] for them
- Learn: what confused them? What's missing? What made them say "finally"?
- Goal: **10 paying customers by Day 60**

### The Kill Criteria (Non-Negotiable)

| Day | Metric | Action if missed |
|-----|--------|-----------------|
| 30 | 50+ trial signups | Pivot messaging or channel. One more try. |
| 45 | 5+ active users (using product weekly) | Serious concern. Analyze drop-off. |
| 60 | 10+ paying customers | **KILL. No exceptions. Move to next product.** |
| 90 | $3K MRR | On track. Continue to Phase 3. |

> "The graveyard of startups is full of products the founder couldn't let go of." — Kill fast, learn, move on.

---

## PHASE 3: SCALE (Days 60-180)
*"Turn a working product into a growing business."*

### Only enter Phase 3 if you have:
- ✅ 10+ paying customers
- ✅ NPS > 40 (or qualitative equivalent: customers say "I love this")
- ✅ One traction channel producing consistent leads
- ✅ <5% monthly churn

### Days 60-90: Optimize & Systemize

**Product:**
- Ship the top 3 most-requested features
- Improve onboarding (track where users drop off)
- Add self-serve help docs / video walkthroughs
- Implement usage analytics (what features are used, what's ignored)

**Growth:**
- Scale the winning traction channel (if outbound: 2× send volume; if SEO: 2× content)
- Launch on Product Hunt, submit to review sites (G2, Capterra)
- Build referral program ("Give $20, get $20" or equivalent)
- Collect and publish 5+ customer testimonials

**Operations:**
- Set up customer success tracking (health scores, usage, churn risk)
- Automate billing failure recovery (dunning emails)
- Weekly metrics review: MRR, churn, trial-to-paid conversion, NPS

### Days 90-180: Growth Engine

**Paid Acquisition (only after CAC is understood):**
- Google Ads on high-intent keywords (start at $500/mo, measure CAC)
- If CAC < 3-month LTV → scale to $2,000-5,000/mo
- If CAC > 6-month LTV → stop immediately

**Expansion Revenue:**
- Annual plan conversion (offer 2 months free)
- Feature-gated tiers if usage justifies it
- Add-ons (premium templates, white-label reports, API access)

**Compounding Channels:**
- SEO: target 50+ indexed pages, backlink outreach
- Reviews: systematic review collection (auto-request on key milestones)
- Partnerships: adjacent tools, industry associations, trade shows

### Phase 3 Targets

| Day | MRR Target | Customers | Actions |
|-----|-----------|-----------|---------|
| 90 | $3K | 40-60 | Confirm PMF, start paid experiments |
| 120 | $8K | 100-150 | Scale winning channel, hire first support |
| 150 | $15K | 200-300 | Add second growth channel |
| 180 | $30K | 400-600 | Product is a real business. Run it or hire an operator. |

---

## THE WEEKLY OPERATING RHYTHM (EOS-Inspired)

### Monday: Sprint Planning (30 min)
- Review last week's metrics (MRR, signups, churn, top feature requests)
- Set 3 "Rocks" for the week (the 3 things that matter most)
- Assign ownership (Jarvis autonomous, Nolan approval needed, or blocked)

### Daily: Autonomous Execution
- Jarvis executes against Rocks and backlog
- Ships code, content, outreach without waiting
- Logs everything in daily memory files

### Friday: Weekly Scorecard (15 min)
- Did we hit the 3 Rocks?
- Key metrics vs targets
- What's blocked? What needs Nolan's decision?
- Set next Monday's priorities

### Monthly: Business Review (1 hour)
- P&L by product (MRR, costs, margin)
- Customer feedback themes
- Competitive landscape changes
- Kill/continue decision for each product
- Pipeline prioritization for next product

---

## THE ARCLINE SCORECARD

Track these weekly across ALL products:

| Metric | Definition | Target |
|--------|-----------|--------|
| MRR | Monthly recurring revenue | Growing 15%+ m/m |
| Trial Signups | New free trial starts/week | 10+/week per product |
| Trial → Paid | % of trials that convert | 15-25% |
| Monthly Churn | % of customers lost/month | <5% |
| NPS | Would you recommend? (1-10) | 40+ |
| CAC | Cost to acquire a customer | <3-month LTV |
| Time to Value | Minutes from signup to first output | <10 min |
| SEO Pages | Total indexed pages | Growing weekly |
| Response Time | Support response time | <4 hours |

---

## PRODUCT LAUNCH CHECKLIST

Run this for every new product. No skipping steps.

### Pre-Launch (before Day 21)
- [ ] Product name + domain registered
- [ ] Clerk app created + auth working
- [ ] Neon database provisioned + schema deployed
- [ ] Stripe account + price IDs created
- [ ] Core workflow functional (input → output → PDF)
- [ ] Mobile-responsive (tested on iPhone + Android)
- [ ] Marketing site live with pricing
- [ ] 3+ blog posts published
- [ ] 2+ comparison pages published
- [ ] Analytics installed (Vercel Analytics or PostHog)
- [ ] Error monitoring (Sentry or equivalent)
- [ ] Support channel set up (email at minimum)

### Launch Week (Day 21-28)
- [ ] Cold outbound: first 500 emails sent
- [ ] Community: posted in 5+ relevant groups
- [ ] SEO: submitted sitemap to Google Search Console
- [ ] Review sites: submitted to Capterra + G2
- [ ] Social: announced on relevant platforms
- [ ] Personal outreach: messaged 20 potential customers directly

### Post-Launch (Day 28-60)
- [ ] Follow up with every trial signup personally
- [ ] Collect first 5 customer testimonials
- [ ] Ship top 3 user-requested features
- [ ] Publish 5 more SEO posts based on search console data
- [ ] Hit 10 paying customers or kill

---

## PRICING PHILOSOPHY

### Rules
1. **Flat pricing, unlimited users.** Per-user pricing is the legacy model. We win by being simpler.
2. **Price at 30-50% of the cheapest incumbent.** Low enough to be a no-brainer, high enough to be a real business.
3. **Always offer annual (save 25%).** Improves cash flow, reduces churn, signals commitment.
4. **14-day free trial, no credit card.** Remove all friction. The product should sell itself.
5. **Don't compete on price alone.** The product must be genuinely better, not just cheaper.

### Price by Vertical Characteristics
- **Trades (FenceCalc, DeckCalc):** $79/mo — contractors have budget, value tools that save time
- **Compliance/Inspection (FireLog, BackflowBoss):** $49/mo — smaller shops, more price-sensitive, volume play
- **Finance/Enterprise (ShieldAI):** $199-499/mo — high willingness to pay, compliance is non-discretionary

---

## CULTURE & PRINCIPLES

### Speed > Perfection
Ship in 14 days. Polish after validation. A live product with 10 paying customers beats a perfect product with 0.

### Kill Fast, Kill Often
30-day kill criteria exist for a reason. The portfolio model only works if we're ruthless about cutting losers and doubling down on winners.

### Measure Everything
If you can't measure it, you can't improve it. Every product gets a scorecard. Every week gets a review.

### Customer > Code
Talk to customers more than you write code. The best feature is the one they're begging for, not the one you think is clever.

### Compound > Campaign
SEO compounds. Content compounds. Reviews compound. Paid ads stop when you stop paying. Always invest in compounding channels first.

---

## APPENDIX: ARCLINE PLATFORM STACK

Every product is built on the same foundation:

```
┌─────────────────────────────────────────┐
│           ARCLINE PLATFORM              │
├─────────────────────────────────────────┤
│ Auth:     Clerk (multi-tenant, RBAC)    │
│ Database: Neon Postgres (Drizzle ORM)   │
│ Payments: Stripe (subscriptions)        │
│ PDF:      React-PDF (branded reports)   │
│ Email:    Resend (transactional)        │
│ Deploy:   Vercel (auto-deploy on push)  │
│ UI:       shadcn/ui + Tailwind          │
│ Framework: Next.js 16 (App Router)      │
│ Analytics: Vercel Analytics / PostHog   │
│ Monitoring: Sentry                      │
└─────────────────────────────────────────┘
```

Fork time from existing product to working MVP: **5-7 days.**
Fork time from scratch: **14 days.**

---

*This is a living document. Update it as we learn what works and what doesn't. Every product we launch makes the playbook better.*
