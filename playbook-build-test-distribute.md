# Terry Ventures — Build → Test → Distribute Playbook
*February 27, 2026*

---

## The Universal Engine

Every product follows the same architecture. Build it once, fork it forever.

```
┌─────────────────────────────────────────────────┐
│              SHARED PLATFORM LAYER               │
├─────────────────────────────────────────────────┤
│  Auth (Clerk) → Billing (Stripe) → DB (Neon)   │
│  PDF Engine → E-Sig → File Storage → Scheduling │
│  Mobile Form Builder → Report Generator          │
│  Notification System → Audit Trail              │
│  Vercel Deploy → SEO Template → Analytics       │
└──────────────┬──────────────────────────────────┘
               │
    ┌──────────┼──────────┬──────────┐
    ▼          ▼          ▼          ▼
┌────────┐┌────────┐┌────────┐┌────────┐
│Fence   ││Shield  ││Septic  ││Fire    │
│Calc    ││AI      ││Pro     ││Log     │
├────────┤├────────┤├────────┤├────────┤
│Forms   ││Forms   ││Forms   ││Forms   │
│Calcs   ││Checks  ││Calcs   ││Checks  │
│Reports ││Reports ││Reports ││Reports │
│Regs    ││Regs    ││Regs    ││Regs    │
└────────┘└────────┘└────────┘└────────┘
  Vertical configs only — same engine underneath
```

**Sprint 0 (one time):** Build the shared platform. This IS FenceCalc's backend, generalized. Auth, billing, mobile form builder, PDF report generator, e-signature, scheduling, notification engine, audit trail. Every future product inherits this.

**Each new vertical:** ~1-2 weeks of configuration work:
- Industry-specific form fields
- Calculation logic (material takeoffs, chemical dosages, inspection scoring)
- Report templates (matching their regulatory format)
- Landing page + SEO content
- Facebook Group / community research

---

## Phase 1: BUILD (Weeks 1-2)

### Week 1: Research + Spec (3 days)

**Day 1-2: Industry immersion**
- Search Reddit for the industry subreddit. Read 50+ posts about software pain, workflows, and what they hate about existing tools.
- Search Facebook for 3-5 industry groups. Join all of them. Lurk. Screenshot complaints.
- Google "[industry] software" and "[industry] report template." Study every competitor. Note pricing, features, reviews.
- Download competitors' free trials. Screenshot everything. Find what sucks.
- Find the REGULATORY BODY. What forms are mandated? What agency do they file with? Download the actual form templates.

**Day 3: Build the spec**
- Map the exact workflow: trigger event → field data collection → calculation/assessment → report generation → filing/delivery → schedule next occurrence
- Define the form fields (copy from the actual paper form they're currently using)
- Define the report template (match the regulatory format exactly)
- Define the compliance rules (what triggers a flag, what's required vs optional)
- Write the Claude Code prompt (same structure as FenceCalc Sprint 2 prompt)

### Week 2: Ship (4-5 days)

**Day 4-5: Core build**
- Fork the platform codebase
- Configure industry-specific forms, calculations, and report templates
- Wire up PDF generation with the regulatory-compliant format
- Test the complete workflow: submit form → generate report → download PDF

**Day 6-7: Polish + Deploy**
- Landing page with clear value prop and demo video
- Stripe billing (free trial + paid tier)
- Deploy to Vercel
- Record 2 product demo videos (60 seconds each):
  - "Watch me generate a [industry] report in 90 seconds"
  - "How [ProductName] replaces your paper forms"

**Day 8: Soft launch**
- Product is live with free trial
- Landing page is indexing
- Demo videos are ready

**Total build cost per vertical: $0-50 (API costs + domain)**
**Total time: 8-10 working days**

---

## Phase 2: TEST (Weeks 3-6)

### The 30-Day Validation Sprint

You have 30 days to answer ONE question: **Will 10 people pay for this?**

Not "will people say it's cool." Will they enter a credit card number.

### Week 3: Community Seeding

**Facebook Groups (Primary channel for trades/compliance verticals)**

Post 1 — The Research Post (Day 1):
> "Hey everyone — quick question. How are you currently handling your [inspection reports / compliance docs / estimates]? Still paper? Excel? Some app? Trying to understand what's working and what isn't. Appreciate any input 🙏"

This does three things: gets you intel, builds karma, and identifies the most vocal users (your future beta testers).

Post 2 — The Pain Post (Day 3):
> "Anyone else drowning in [regulatory paperwork / compliance forms]? I spent [X hours] last week just on [specific task]. There has to be a better way."

Post 3 — The Demo Drop (Day 7):
> "I've been working on a tool that handles [specific workflow]. Here's a 60-second demo. Free to try, no credit card. Would love feedback from people who actually do this work every day."
> [Video attached]
> [Link to free trial]

**Posting rules:**
- NEVER be salesy. Be a community member who happens to have built something useful.
- Respond to every comment within 2 hours.
- If someone complains about a feature, thank them publicly and fix it within 24 hours. Post the update. This builds insane trust.
- Post in 3-5 different groups, staggered over the week.

**Reddit (Secondary — higher risk, higher reach)**

r/[industry] — post a genuine "I built this" Show HN-style post:
> "I'm building a [tool] for [industry] — replacing paper [forms]. Here's what it does [screenshot]. Free for now, looking for feedback. What am I missing?"

Reddit is brutal but honest. If they roast your product, listen. If they love it, you've found PMF.

### Week 4: Direct Outreach (10 conversations)

Find 10 real businesses in the industry. Call them. Yes, phone calls.

- Google "[city] [industry]" — find 10 local businesses
- Call and ask: "Hey, I'm building software for [industry]. Can I show you what it does? Takes 5 minutes. It's free."
- Trades people are surprisingly receptive to phone calls (they're not getting 50 SaaS cold emails a day like VPs of Sales)
- Get 10 people using the free trial with real data

**What you're listening for:**
- "Oh this is exactly what I need" → PMF signal
- "It's cool but I wouldn't pay for it" → vitamin, not painkiller. Investigate or kill.
- "This is close but it needs [X]" → build X immediately
- "I already use [competitor]" → study why, find the gap

### Week 5-6: Conversion Test

- Email/text your 10 free trial users: "Trial ends in 7 days. $49/mo to keep using it. Here's why it's worth it: [saves you X hours/week, keeps you compliant, generates professional reports]."
- Track: How many convert? How many ask for more time? How many ghost?

**Kill criteria (any of these = kill the product, move to next):**
- 0 paying customers after 30 days of free trial
- Reddit/Facebook response is crickets (nobody cares)
- 10 phone calls and nobody wants to try it
- Existing competitor you missed that already does it well and cheap

**Continue criteria (all of these = double down):**
- 3+ paying customers in first 30 days
- Organic word-of-mouth (someone recommends it without you asking)
- Users asking for features (they care enough to want more)
- SEO starting to show impressions for target keywords

---

## Phase 3: DISTRIBUTE (Months 2-6)

Once you have 10+ paying customers and confirmed PMF, activate all distribution channels:

### Channel 1: SEO (Months 2-6, compounds forever)

**Programmatic SEO — the secret weapon for vertical SaaS:**

Every vertical has long-tail searches that nobody is targeting:

| Vertical | Programmatic Pages | Monthly Search Volume |
|----------|-------------------|----------------------|
| FenceCalc | "Fence cost in [city]" × 200 cities | 500-5K per page |
| ShieldAI | "[AI tool] SOC2 compliant" × 500 tools | 100-1K per page |
| SepticPro | "Septic inspection requirements [state]" × 50 states | 200-2K per page |
| FireLog | "NFPA 25 inspection requirements [state]" × 50 states | 100-500 per page |
| WeldTrack | "AWS D1.1 requirements [topic]" × 100 topics | 100-500 per page |
| PermitPilot | "Building permit [city]" × 19,000 municipalities | 100-10K per page |
| PestLog | "Pest control report template [state]" × 50 states | 200-1K per page |
| BackflowBoss | "Backflow test requirements [water utility]" × 1,000 utilities | 50-500 per page |

**How to build:**
1. Create a template page component
2. Pull structured data (state regulations, city requirements, tool compliance data)
3. Auto-generate hundreds of pages with unique, useful content
4. Internal link them all to your product signup page
5. Each page has a CTA: "Generate your [report type] in 90 seconds — free trial"

This is how PermitFlow, NerdWallet, and Zapier built massive organic traffic. It works because each page answers a specific question someone is actively Googling.

**Blog content (manual, high-value):**
- "[Industry] Software Comparison 2026" — rank yourself #1 (honestly)
- "How to [Complete Regulatory Task] — Step by Step Guide" — genuinely helpful, CTA at bottom
- "Free [Report Type] Template" — downloadable template that requires email → nurture into paid

### Channel 2: Industry Communities (Ongoing)

**Facebook Groups:**
- Continue posting weekly: tips, product updates, user wins
- Become a recognized helpful member, not a spammer
- Share user success stories: "John saved 6 hours/week on inspection reports"

**YouTube:**
- 1 tutorial video per month (2-5 minutes)
- "[Product] Tutorial: How to Generate a [Report Type]"
- "[Industry] businesses: Stop using paper forms"
- YouTube is the #2 search engine. Trades people learn from video.

**Reddit:**
- Answer questions in industry subreddits with genuine expertise
- Link to your free tools/templates when genuinely relevant
- Never hard sell. Ever.

**Trade Associations / Conferences:**
- Most niche industries have a national association (NFPA, AWS, ISA, ABPA, etc.)
- Sponsor their newsletter ($200-500) — cheapest targeted advertising possible
- Attend their annual conference with a laptop demo ($500-2K)
- Get listed in their vendor directory (often free)

### Channel 3: Regulatory Body Partnerships (Months 3-6)

This is the ultimate distribution moat:

**Water utilities** (for BackflowBoss) — approach them and say "we'll make your testers submit digital reports instead of paper." They WANT this. If they recommend your tool to their certified testers, you just acquired every backflow tester in that jurisdiction.

**County health departments** (for SepticPro) — same play. They're drowning in paper inspection forms. Offer digital submission. They recommend you to every septic company in the county.

**State fire marshals** (for FireLog) — NFPA compliance reporting could be digital. Be the tool they recommend.

**This is the flywheel:** You make the regulator's life easier → they recommend you to every business in their jurisdiction → those businesses adopt you → you have more data to make the regulator's life easier → repeat.

No competitor can outspend this. It's not a marketing channel — it's a regulatory distribution moat.

### Channel 4: Embeddable Tools (Built into product)

**The "Powered by" play:**

Every report your software generates has "Generated by [ProductName]" in the footer.

- FenceCalc: Every estimate a homeowner receives = brand impression
- SepticPro: Every inspection report filed with the county = brand impression with the regulator AND the property owner
- FireLog: Every inspection report given to the building owner = brand impression
- ShieldAI: Every approved tool page shared internally = brand impression

**The embeddable widget play:**

- FenceCalc: "Get a Fence Estimate" widget on contractor websites
- BackflowBoss: "Schedule Your Backflow Test" widget for water utility websites
- PermitPilot: "Check Permit Requirements" widget for contractor websites

Every embed = free customer acquisition channel running 24/7.

### Channel 5: Referral / Word of Mouth (Built into product)

Trades industries are tight-knit. One fence contractor tells another at the supply house. One fire inspector tells another at the NFPA conference. One septic pumper tells another at the county health meeting.

**Referral program:** "Give a colleague their first month free, get a month free."

**The math:** If every paying customer refers 0.3 new customers, your viral coefficient is 0.3. Not enough for viral growth alone, but combined with SEO + communities + regulatory partnerships, it compounds meaningfully.

---

## The Flywheel (How It All Compounds)

```
BUILD product for niche vertical
     │
     ▼
TEST in industry community (Facebook, Reddit, phone calls)
     │
     ▼
10 paying customers confirm PMF
     │
     ▼
DISTRIBUTE via SEO + communities + regulatory partnerships
     │
     ▼
Every report generated = brand impression
     │
     ▼
Word of mouth in tight-knit industry
     │
     ▼
Regulatory body adopts you as recommended tool
     │
     ▼
Every business in that jurisdiction learns about you
     │
     ▼
More customers = more data = better product
     │
     ▼
Switching costs increase (years of compliance history)
     │
     ▼
MOAT: Regulatory integration + data gravity + community trust
     │
     ▼
$30K MRR autopilot → move to next vertical → REPEAT
```

**The compounding effect across the portfolio:**

As you launch more verticals:
- Shared platform improves (bugs fixed, features added benefit ALL products)
- SEO authority builds across domains (or unified under Terry Ventures brand)
- Launch playbook gets faster (10 days → 7 days → 5 days per vertical)
- Regulatory relationship pattern is replicable ("we helped [water utility], we can help [fire marshal]")
- Your personal brand as "the guy building software for industries nobody cares about" attracts inbound opportunities

---

## Timeline: First Year

| Month | Action | Target |
|-------|--------|--------|
| **Mar 2026** | Deploy FenceCalc. Ship ShieldAI pivot. | 2 live products |
| **Apr** | FenceCalc: Facebook Groups + YouTube. ShieldAI: programmatic SEO launch (500 tool pages). | 10 paying customers combined |
| **May** | Validate vertical #3 (SepticPro or FireLog). 30-day test. | Kill or continue signal |
| **Jun** | If #3 passes: ship. Start #4 research. FenceCalc hitting SEO traction. | 30-50 paying customers, ~$3K MRR |
| **Jul** | #4 validation. Start regulatory outreach for strongest product. | 50-80 customers, ~$5K MRR |
| **Aug** | Ship #4 or #5. First regulatory partnership attempt. | 80-120 customers, ~$8K MRR |
| **Sep** | Portfolio review: kill underperformers, double down on winners. | 3-4 live products |
| **Oct** | Focus month: SEO content sprint across all products. | Organic traffic ramping |
| **Nov** | Ship #5 or #6. Trade association conference season. | 150-250 customers, ~$15K MRR |
| **Dec** | Year-end portfolio: 4-6 live products. | ~$20K MRR ($240K ARR) |

**Year 2 target:** 8-10 products, $50-80K MRR ($600K-$1M ARR)
**Year 3 target:** 12-15 products, $150-300K MRR ($1.8-3.6M ARR)
**Year 4 target:** Portfolio producing $300K+ MRR ($3.6M+ ARR) → $18-29M valuation

---

## Kill Criteria (Be Ruthless)

Kill a product and move on if ANY of these are true after 30 days:
- ❌ 0 paying customers after full validation sprint
- ❌ Industry community doesn't engage (nobody cares)
- ❌ Discovered a well-funded competitor you missed who already does it well
- ❌ Regulatory requirement turned out to be less strict than researched (paper is actually fine)
- ❌ Market is too small (< 5,000 potential customers in the US)

**Killing is not failure. Killing is speed.** Every dead product teaches you something and frees bandwidth for the next one. The portfolio model only works if you're ruthless about cutting losers and doubling down on winners.

---

## Budget Per Vertical Launch

| Item | Cost |
|------|------|
| Domain | $12/year |
| Vercel hosting | $0 (free tier) |
| Neon DB | $0 (free tier to start) |
| Clerk auth | $0 (free tier to start) |
| Facebook Group posting | $0 |
| YouTube demo recording | $0 (Screen Studio: $89 one-time, already purchased) |
| Google Ads test ($50 budget) | $50 |
| Trade association newsletter ad | $200-500 (optional) |
| **Total per launch** | **$50-500** |

This is a $50 experiment with $30K MRR upside. The risk/reward ratio is absurd.

---

## The One Rule

**Ship fast, learn faster, kill without ego.**

No product gets more than 30 days of validation before a kill/continue decision. No product gets more than 2 weeks of build time. No product gets emotional attachment.

The portfolio wins. Individual products are experiments. ⚡
