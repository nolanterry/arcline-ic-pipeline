# FireLog — MVP Scope & Market Research

## The Opportunity

**Market:** ~19,845 fire protection businesses in the US (IBISWorld). $25.9B fire protection systems market (2024), growing 3.6% CAGR. Fire inspection software market alone projected at $1.86B by 2030.

**Problem:** Small fire protection companies (1-10 techs) are stuck between:
1. **Paper/Excel** — most common for shops under 5 techs. NFPA-compliant reports are hand-written or Word docs. AHJ submissions are manual. No deficiency tracking.
2. **Enterprise platforms** ($200-500+/mo) — Inspect Point, BuildOps, Simpro. Built for 15-50+ tech operations. Pricing is per-tech, annual contracts, upfront implementation fees. Overkill for a 3-person shop.

**Gap:** No affordable, simple fire inspection tool for the 1-5 tech shop that just needs:
- NFPA-compliant inspection forms (not a blank form builder)
- Professional PDF reports with their branding
- Deficiency tracking (pass/fail → proposal)
- Digital records (stop losing paper)

## Competitive Landscape

| Competitor | Pricing | Target | Weakness for Small Shops |
|---|---|---|---|
| **Inspect Point** | Custom (est. $150-300+/tech/mo) | 5-50+ tech enterprises | Annual contract, implementation fee, overkill for small |
| **Uptick** | Per-user/month (est. $100+/user) | Mid-market, Australian origin | Complex, enterprise-focused |
| **ZenFire** | Custom pricing | Mid-market fire cos | Contact sales = expensive |
| **Ember Software** | Custom pricing | Growing fire cos | Needs 3rd-party for AHJ submission |
| **FireNSpec** | Low-cost (est. $30-50/mo) | Small shops, extinguishers | Limited scope, basic |
| **SafetyCulture** | Free-$24/user/mo | General safety, not fire-specific | No NFPA templates, build from scratch |
| **GoAudits** | ~$10-30/user/mo | General audits | Not fire-specific |
| **Paper/Excel** | $0 | Everyone small | Not compliant, loses data, unprofessional |

**Key insight:** Inspect Point dominates the mid-to-large market (15,000+ users). But their "minimum 2 techs" + custom pricing + annual contracts signal they don't want small shops. The 1-5 tech segment is underserved.

## FireLog Positioning

**"NFPA-compliant inspection reports for small fire protection companies. $79/mo. No per-user fees."**

Same playbook as FenceCalc: undercut the incumbents by 3-5×, unlimited users, mobile-first, professional PDF output.

## MVP Features (2-Week Build)

### Must Have (Week 1)
1. **Pre-built NFPA inspection forms:**
   - NFPA 10 — Fire Extinguishers (annual + monthly)
   - NFPA 25 — Sprinkler Systems (quarterly + annual)
   - NFPA 72 — Fire Alarm Systems (annual)
   - NFPA 80 — Fire Doors (annual)
   These 4 cover ~80% of small shop inspection volume.

2. **Mobile-first inspection flow:**
   - Select customer → Select system/asset → Fill form → Pass/Fail per item
   - Photo capture at each inspection point
   - Offline mode (sync when back in range)

3. **Branded PDF reports:**
   - Company logo, license #, contact info
   - NFPA code references per item
   - Pass/Fail summary with deficiency details
   - Technician signature + date
   - "Powered by FireLog" footer (viral distribution to building managers)

4. **Customer & asset management:**
   - Customer list (building name, address, contact)
   - Assets per customer (10 extinguishers, 2 alarm panels, 1 sprinkler system)
   - Inspection history per asset
   - Next inspection due date (auto-calculated from NFPA frequency)

5. **Deficiency tracking:**
   - Auto-flagged from failed inspection items
   - Status: Open → Proposal Sent → Scheduled → Resolved
   - Simple proposal generator from deficiency list

### Nice to Have (Week 2)
6. **Scheduling calendar** — upcoming inspections, overdue alerts
7. **Email reports** — send PDF directly to building manager / AHJ
8. **QuickBooks sync** — invoice from completed inspections
9. **Barcode/QR scanning** — scan asset tags for fast lookup
10. **Dashboard** — inspections this month, pass rate, open deficiencies, revenue from deficiency work

### Not in MVP
- AHJ electronic submission (complex, varies by jurisdiction — add later)
- Inventory/parts tracking
- Multi-branch management
- Shop drawings or design tools
- Supplier integrations

## Pricing

| | FireLog | Inspect Point | Uptick |
|---|---|---|---|
| Monthly | $79/mo | ~$200-400+/mo | ~$100+/user/mo |
| Users | Unlimited | Per-tech | Per-user |
| Contract | Month-to-month | Annual | Annual |
| Trial | 14 days free | Demo required | Demo required |
| Setup fee | $0 | Yes | Yes |

**Annual discount:** $59/mo (billed annually) — consistent with FenceCalc.

## Target Customer

**Primary:** 1-5 technician fire protection companies doing inspections
- Currently on paper, Excel, or basic PDF templates
- Can't justify $200+/mo for enterprise software
- Need professional reports for AHJ submissions and customer trust
- Owner is also a technician (does inspections + runs the business)

**Secondary:** Solo fire protection consultants, building maintenance teams that do their own inspections

## Distribution Strategy

1. **SEO** — same playbook as FenceCalc: programmatic city pages, blog posts, comparison pages
   - "fire inspection software" (2,400 searches/mo)
   - "NFPA 25 inspection form" (1,600/mo)
   - "fire extinguisher inspection app" (1,300/mo)
   - "fire inspection report template" (900/mo)

2. **Facebook Groups** — fire protection contractor groups (smaller than fencing but tight-knit)
   - r/firealarms on Reddit is active

3. **NFPA conferences/associations** — local fire protection associations, NFPA conference booths (later)

4. **Viral PDF loop** — every report = brand impression to building managers, AHJs, and insurance companies

5. **AHJ partnerships** — if we can get AHJs to recommend FireLog for submissions (long-term moat)

## Technical Stack

Same as FenceCalc (shared platform thesis):
- Next.js + React 19
- Clerk (auth)
- Neon (Postgres)
- Drizzle ORM
- Tailwind v4 + shadcn/ui
- Vercel deployment
- Stripe billing

**Reusable from FenceCalc:** Auth flow, billing, user management, company settings, PDF generation engine, customer management base.

## Key Risks

1. **NFPA form accuracy** — forms must be code-compliant. Getting these wrong = liability. Need fire protection SME review before launch.
2. **Incumbent lock-in** — Inspect Point has 15K+ users and deep integrations. We're targeting the non-consumers, not their customers.
3. **Small TAM per product** — 19,845 businesses × maybe 40% are small enough = ~8,000 target customers. At $79/mo and 5% penetration = $380K ARR. Need to expand to adjacent trades (electrical inspection, elevator inspection) for scale.
4. **Regulatory complexity** — AHJ requirements vary by jurisdiction. Can't promise "AHJ-ready" without real validation.

## Validation Plan (30 Days)

- Week 1-2: Build MVP
- Week 3: Deploy, seed in r/firealarms and Facebook groups, direct outreach to 50 small fire protection companies
- Week 4: Measure signups, activation (first inspection completed), feedback
- **Kill criteria:** 0 paying customers after 30 days = kill

## Revenue Projections

**Conservative (Year 1):**
- Month 3: 10 paying customers → $790 MRR
- Month 6: 40 customers → $3,160 MRR
- Month 12: 100 customers → $7,900 MRR → $94,800 ARR

**Optimistic (Year 1):**
- Month 12: 250 customers → $19,750 MRR → $237,000 ARR

At $79/mo with near-zero marginal cost, even 50 customers is meaningful.

## Build Prompt Location

To be saved at: `ventures/prompts/firelog-app-build.md` (next task)

## Decision for Nolan

**Recommend: BUILD.** The gap is clear (small shops priced out of enterprise tools), the thesis matches (compliance-as-workflow for underserved trades), and 60-70% of the codebase is reusable from FenceCalc. 2-week build, 30-day kill/continue.
