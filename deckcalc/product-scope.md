# DeckCalc — Product Scope & Competitor Analysis

**Status:** Scoped, ready to build
**Date:** 2026-03-04
**Origin:** Fork of FenceCalc codebase for deck contractors

---

## Market Thesis

Deck contractors face the same estimating problem fence contractors do: slow quoting loses jobs. The first contractor to send a professional estimate wins 70%+ of the time.

**Industry size:** ~120,000 deck/outdoor living contractors in the US
**TAM at $79/mo:** ~$114M ARR
**Realistic target:** 500 customers × $79/mo = $474K ARR

---

## Competitive Landscape

### Direct Competitors

| Tool | Price | Deck-Specific? | Notes |
|------|-------|----------------|-------|
| **FieldRate** | $49/mo | ✅ Yes | Primary competitor. iPad + Web. Pre-loaded Trex/TimberTech/AZEK pricing. Good-better-best proposals. Mobile-first. Clean product. |
| **DeckMetriX** | Custom (likely $99-199/mo) | ✅ Yes | Visual deck builder + financing integration. Targets high-end builders ($40K-100K+ projects). Heavy on presentations. |
| **Bolster** | ~$200+/mo | Partial | Remodeling-focused, has deck module. Overkill for deck-only shops. |
| **ArcSite** | ~$39-99/mo | Partial | Drawing + estimating. Not deck-specific but good for visual proposals. General contractor tool. |
| **PlanSwift** | ~$1,650 perpetual | ❌ No | Desktop takeoff tool. Powerful but not mobile, not deck-specific. |
| **STACK** | ~$2,500/mo (enterprise) | ❌ No | Way too expensive for small deck contractors. |
| **DeckTools** | $500-1,500 perpetual | ✅ Yes | Legacy software, dated UX. Design + estimating. Not cloud/mobile. |
| **Houzz Pro** | $65-149/mo | ❌ No | General contractor management. Has estimating but not deck-focused. |

### Key Insight
FieldRate is the only serious competitor at the affordable, deck-specific level. They're at $49/mo, mobile-first, and well-positioned. But they're iPad-focused (not phone-optimized) and lack some features we can exploit.

### DeckCalc Advantages (vs FieldRate)
1. **Phone-first** — works great on any phone, not just iPad
2. **Good/Better/Best tiered estimates** — already built in FenceCalc codebase
3. **Customer-facing quote page** with e-signature acceptance
4. **Automated Google review requests** after project completion
5. **Embeddable "Get a Quick Quote" widget** for contractor websites
6. **$79/mo pricing** — premium positioning vs FieldRate's $49/mo, justified by more features
7. **PDF estimates with contractor branding** + "Powered by DeckCalc" footer

---

## MVP Features (Fork from FenceCalc)

### Already Built (Inherit from FenceCalc)
- [ ] User auth (Clerk)
- [ ] Dashboard with job pipeline
- [ ] Material calculator (swap fence → deck materials)
- [ ] Good/Better/Best tiered estimates
- [ ] Professional PDF estimates with logo
- [ ] Customer-facing quote page + e-signature
- [ ] Automated Google review requests
- [ ] Embeddable quick quote widget
- [ ] Subscription billing (Stripe, $79/mo or $59/mo annual)
- [ ] 14-day free trial
- [ ] Settings (business info, materials, pricing)

### Deck-Specific Changes Needed
- [ ] **Material database swap:** Replace fence materials with deck materials
  - Composite: Trex (Enhance, Select, Transcend), TimberTech (Edge, Legacy, Vintage), AZEK (Harvest, Arbor)
  - Wood: Pressure-treated pine, cedar, redwood, ipe, mahogany
  - Railing: Composite, aluminum, cable, glass, wood
  - Hardware: Hidden fasteners, screws, joist hangers, post bases
  - Substructure: Joists, beams, posts, ledger boards, concrete footings
- [ ] **Calculator logic:** Deck-specific calculations
  - Square footage → decking boards (with waste factor by pattern: straight 10%, diagonal 15%, herringbone 20%)
  - Joist spacing (12", 16", 24" OC) and beam sizing
  - Stair calculations (rise/run, stringer count, tread boards)
  - Railing linear footage + post count
  - Footing count based on beam spans
  - Fastener quantity per sq ft
- [ ] **Estimate templates:** Pre-built for common deck types
  - Ground-level deck
  - Elevated deck with stairs
  - Multi-level deck
  - Pergola add-on
  - Deck + railing only (re-deck)
- [ ] **UI copy/branding:** Replace all "fence" references with "deck"

### Nice-to-Have (Post-MVP)
- [ ] Supplier catalog integration (Trex/TimberTech API if available)
- [ ] Project photo gallery per job
- [ ] Simple deck sketch tool (dimensions + shape)
- [ ] Permit cost calculator by zip code
- [ ] Material comparison view (composite vs wood cost over 10 years)

---

## Build Plan

**Estimated effort:** 3-5 days (fork + customize)
**Approach:** Fork FenceCalc repo → swap materials/calculations → rebrand → deploy

### Phase 1: Fork & Rebrand (Day 1)
- Fork fencecalc repo to `deckcalc`
- Global find/replace: FenceCalc → DeckCalc, fence → deck
- Update branding (colors, logo concept, marketing copy)
- New Clerk app + Neon DB + Stripe prices

### Phase 2: Deck-Specific Logic (Days 2-3)
- Replace material database with deck materials
- Rewrite calculator for deck math (sq ft, joists, stairs, railing, footings)
- Add deck-specific estimate templates
- Update PDF template for deck estimates

### Phase 3: Marketing Site (Day 4)
- Fork fencecalc-site → deckcalc-site
- Rewrite copy for deck contractors
- 5 SEO blog posts targeting deck estimating keywords
- Comparison pages: vs FieldRate, vs DeckMetriX, vs Bolster

### Phase 4: Launch (Day 5)
- Deploy app to Vercel
- Deploy marketing site
- Set up domain (thedeckcalc.com or deckcalc.pro)
- Create cold outbound sequences (adapt FenceCalc templates)

---

## SEO Keywords (Target)
- "deck estimating software" (primary)
- "deck contractor software"
- "deck quote app"
- "deck material calculator"
- "deck cost estimator for contractors"
- "best deck builder software 2026"
- "deck proposal software"
- "Trex estimating tool"

---

## Pricing
- **$79/mo** (monthly) / **$59/mo** (annual) — same as FenceCalc
- Premium vs FieldRate ($49/mo) justified by: tiered estimates, e-signatures, review automation, embeddable widget
- 14-day free trial, no credit card required

---

## Revenue Projection
- Month 3: 20 customers × $79 = $1,580 MRR
- Month 6: 75 customers × $79 = $5,925 MRR
- Month 12: 200 customers × $79 = $15,800 MRR
- Month 24: 500 customers × $79 = $39,500 MRR

## Kill Criteria
- 0 paying customers after 30 days of launch = kill
- No organic search traffic growth after 60 days = reassess
