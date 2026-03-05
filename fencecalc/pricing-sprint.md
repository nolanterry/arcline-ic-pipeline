# FenceCalc Pricing Sprint — March 2026

## Competitive Landscape (Current)

| Software | Pricing | Model | Notes |
|----------|---------|-------|-------|
| **Fence Cloud (CFS)** | $220-545/mo | Per-tier (users) | Price INCREASE Jan 2026. Essential $220 (1-3 users), Pro $345 (4-10), Ultimate $545 (11-16). Annual saves 2 months. |
| **FieldFuze** | $0/mo | Payment processing (2.9%) | Free everything. Monetizes via Stripe-like payment take rate. Unlimited users. New entrant, aggressive SEO. |
| **Jobber** | $39-599/mo | Per-tier | Core $39 (1 user), Connect $119 (5 users), Grow $239 (15 users). General field service, not fence-specific. |
| **Housecall Pro** | $49-229/mo | Per-tier | Good marketing features. Overkill for most fence contractors. |
| **ArcSite** | ~$120-160/mo | Per-user | Drawing-focused. Best on iPad. Not fence-specific. No CRM. |
| **JobNimbus** | $25-110/user/mo | Per-user | Roofing-first, expanding to fencing. $300-1000+/mo for teams. |
| **ServiceTitan** | $398+/mo + per-user | Enterprise | $25K-35K Year 1 for 10 employees. Way too expensive. |
| **FencePro.ai** | Unlisted (demo required) | Unknown | Satellite mapping. New, small. |
| **ConGenius** | Free tier exists | Unknown | Estimating + proposals only. |
| **Fence Estimator Pro** | $29/mo | Flat | Estimates only. No scheduling/CRM/invoicing. |
| **FenceCalc (current)** | $49/mo or $39/mo annual | Single Pro tier | 7-day trial. Hard gate after trial. |

---

## Key Insights

### 1. The market is bifurcating
- **Premium/legacy:** Fence Cloud ($220-545), ServiceTitan ($398+), JobNimbus ($300+)
- **Free/payment-funded:** FieldFuze ($0), FieldBin ($0)
- **Mid-market gap:** $29-49/mo is a dead zone — cheap enough to feel disposable, expensive enough to create friction

### 2. FieldFuze is the real threat
- Free with unlimited users
- 2.9% payment processing (same as Stripe standard)
- Aggressive SEO play (comparison pages for every competitor)
- They're explicitly targeting fence contractors
- **Their weakness:** generic field service tool, not fence-specific estimating. No satellite measurement. No material takeoff engine.

### 3. Fence Cloud RAISED prices in Jan 2026
- They're going upstream, not down
- Creates even more room below them
- Their users are vocally unhappy about pricing on Reddit/forums

### 4. Solo contractors vs. small teams
- Solo contractors (1-2 people): ~60% of fence businesses. Price-sensitive. Currently using Excel/paper.
- Small teams (3-10 people): ~30%. Willing to pay for efficiency. Currently using Fence Cloud or Jobber.
- Mid-size (10+): ~10%. Need Fence Cloud/ServiceTitan. Not our target yet.

---

## Pricing Recommendation

### ❌ What NOT to do
- **Don't compete on "free"** — FieldFuze owns that position. Racing to $0 kills the business.
- **Don't do per-user pricing** — fence contractors hate it. They add a crew member and suddenly pay $25-110 more/mo.
- **Don't have 3+ tiers** — contractors don't comparison-shop tiers. They want one price that includes everything.

### ✅ Recommended Pricing Structure

**One plan. All features. Flat price. Generous trial.**

#### FenceCalc Pro — $79/mo ($59/mo annual)

- Unlimited estimates
- Unlimited users (this is the killer — Fence Cloud charges $220 for 3 users)
- Satellite measurement
- Material takeoff calculator
- PDF proposals with e-signatures
- Client portal & CRM
- Online payments (Stripe Connect)
- Job tracking & scheduling
- Offline mode
- CRM integrations (HubSpot, GHL, Jobber, Housecall Pro)
- QuickBooks sync

**Annual: $708/yr ($59/mo) — save $240/yr**

#### Why $79/mo specifically:

1. **3x cheaper than Fence Cloud** ($79 vs $220) — massive wedge, easy pitch
2. **More than FieldFuze** ($79 vs $0) — but includes fence-specific features they don't have (satellite measurement, material takeoffs, offline mode)
3. **Psychologically above "cheap"** — $49 feels like a toy. $79 feels like a real tool.
4. **One job pays for a year** — average fence job is $3,500-5,000. This is obvious ROI.
5. **Unlimited users** — this is the atomic bomb against Fence Cloud. Their users pay $345/mo for 10 users. You pay $79 for unlimited.

#### Why NOT $49 (current price):

- $49/mo = $588/yr. That's only $240 more than a "free" tool. Not enough value gap to justify switching from FieldFuze.
- $49 signals "basic" to contractors who are used to paying $220+ for Fence Cloud
- You're actually leaving money on the table — your feature set (satellite, GPS walk-the-line, CRM integrations, QuickBooks, Stripe Connect) is $200+/mo worth of functionality

#### Why NOT $99+:

- At $99/mo you're in Jobber/Housecall territory and they have brand recognition
- $99 creates enough friction that contractors "think about it" instead of buying
- The goal right now is adoption velocity, not revenue maximization

---

## Trial Strategy

### Current: 7-day trial → hard gate
**Problem:** 7 days isn't enough for a contractor to use it on a real job. Fence jobs take 1-2 weeks from estimate to install. They sign up, poke around, forget, and churn before ever using it for real.

### Recommended: 14-day trial + 5 free estimates forever

**The "5 Free Estimates" Model:**
- Sign up → 14-day full access trial
- After trial: 5 free estimates per month, forever
- Need more? $79/mo for unlimited everything

**Why this wins:**
1. **Eliminates the "I'll try it later" problem** — there's no urgency to decide during trial. They can keep using it on real jobs.
2. **Every free estimate = a branded PDF going to a homeowner** — viral distribution. "Powered by FenceCalc" on every proposal.
3. **Natural upgrade trigger** — a contractor doing 5+ estimates/month is making $15K-25K/month. $79 is nothing.
4. **Kills FieldFuze's free advantage** — "FenceCalc is also free for up to 5 estimates/month, and it has satellite measurement"
5. **Creates a usage-based path to revenue** — not a time-based cliff

### Alternative: 30-day trial (simpler)
If the freemium model is too complex to implement now, just extend to 30 days. Gets them through at least 2-3 real jobs before they have to decide.

---

## Distribution-Aligned Pricing Plays

### 1. "Switch from Fence Cloud" Landing Page
- Dedicated `/switch` page: "Switching from Fence Cloud? Get 3 months free."
- 90-day free trial for anyone currently on Fence Cloud
- They're raising prices — their users are angry. Catch them mid-churn.

### 2. Referral Program
- "Give $20, Get $20" — every contractor who refers another gets a $20 credit
- Contractors talk to other contractors constantly (supplier runs, trade shows, Facebook groups)
- Low CAC channel

### 3. "Powered by FenceCalc" PDF Footer
- Every estimate PDF includes a small footer: "Created with FenceCalc — fencecalc.co"
- Free tier users = free distribution. Every estimate they send markets FenceCalc to the homeowner (who might be getting 3 quotes from 3 different contractors)

### 4. Supplier Partnerships
- Fence material suppliers (84 Lumber, Merchants Metals, SWI) see every contractor
- Offer co-branded version: "Powered by FenceCalc + [Supplier]"
- Supplier gets customer data, you get distribution. Win-win.

---

## Marketing Site Pricing Page Update

Current marketing site shows: $49 (Starter) / $99 (Pro) / $199 (Business)
App currently shows: $49/mo or $39/mo annual (single Pro tier)

**These don't match.** Needs to be unified.

### Recommended marketing page:

**Single plan, prominent:**
- **FenceCalc Pro — $79/mo** (or $59/mo billed annually)
- Everything included. Unlimited users. No per-seat fees.
- 14-day free trial, no credit card required
- Comparison row vs Fence Cloud ($220/mo for 3 users)

**Savings calculator widget:**
- "How many estimates do you send per month?" → shows time saved + ROI
- "Your current tool costs $___/mo" → shows annual savings

---

## Summary: What to Change

| Item | Current | Recommended |
|------|---------|-------------|
| Price | $49/mo, $39/mo annual | **$79/mo, $59/mo annual** |
| Tiers | Single "Pro" | Single "Pro" (keep it simple) |
| Trial | 7 days | **14 days (or freemium: 5 estimates/mo free forever)** |
| Users | Unlimited | Unlimited (emphasize this vs Fence Cloud) |
| Marketing site | 3 fake tiers ($49/$99/$199) | **Single plan, real price** |
| Positioning | "Cheaper than Fence Cloud" | **"Everything Fence Cloud does, 3x cheaper, unlimited users"** |

---

## Revenue Projections at $79/mo

| Users | MRR | ARR |
|-------|-----|-----|
| 25 | $1,975 | $23,700 |
| 50 | $3,950 | $47,400 |
| 100 | $7,900 | $94,800 |
| 250 | $19,750 | $237,000 |
| 500 | $39,500 | $474,000 |

100 paying contractors = ~$95K ARR. That's the first milestone.
There are 50,000+ fence contractors in the US. You need 0.2% market share.
