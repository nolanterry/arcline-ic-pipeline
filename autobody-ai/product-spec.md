# AutoBody AI — Product Spec & MVP

*Generated: March 5, 2026*

## One-Liner

Photos + damage description → AI-generated collision repair estimates in minutes, not hours, at $299/month instead of $3,000+.

## Problem

Auto body shops are trapped in an expensive oligopoly paying $3,000-5,000/month for estimating software literally owned by insurance companies and designed against their interests. The process:

1. **Insurance Hostage Situation**: CCC, Mitchell, and Audatex are owned by insurance companies who set shop rates, control workflows, and prioritize insurer profits over shop margins
2. **Estimator Bottleneck**: Creating detailed estimates requires skilled estimators spending 1-3 hours per job manually entering line items, labor times, and part numbers
3. **Complex, Clunky Software**: Reddit feedback consistently shows shops "hate the price" and find interfaces "complex and cumbersome"
4. **Forced Integration**: Shops must use insurer-preferred platforms to get DRP assignments, creating vendor lock-in
5. **Missing Revenue**: Manual estimation often misses 10-20% of billable line items, costing shops $500-2,000 per repair

**Pain points from research:**
- "Most shops pay $2000+ for CCC management system. I hate the price but love everything it has to offer"
- "My shop is looking to switch off of Mitchell on to CCC but we are hearing that it can cost upwards of $3,000 per month"
- "CCC1 sucks but everybody uses it... You need to find all the labor with ccc1 while Audatex finds the labor for you"
- Small shops switching to cheaper alternatives: "We use My True Estimate, cus it's pretty cheap and we really don't use all the services that CCC One offers"

## Solution

**AutoBody AI** = mobile-first app where shop staff:
1. **Photo + Voice** — Take 10-20 photos of damage, record 60-second voice description
2. **AI Estimates** — Computer vision analyzes damage + transcription → generates detailed line-item estimates with OEM part numbers, labor times, and material costs
3. **Review & Export** — Estimator reviews/edits AI-generated estimate, exports to CCC/Mitchell-compatible formats or professional PDF

**Key insight**: We're not replacing CCC/Mitchell entirely — we're dramatically reducing the manual data entry time, then exporting compatible formats they can import or cross-reference.

## Target User

- **Primary:** Independent collision repair shops (1-50 employees)
  - 15,000+ collision shops in the US
  - Average 30-100 estimates/month
  - Currently paying $1,000-3,000/month for incumbent solutions
- **Secondary:** Multi-location groups, franchise owners
- **NOT targeting:** Insurance carriers (that's Tractable's lane), DRP-only mega-shops (too locked in)

## MVP Feature List (Phase 1 — 3-week build)

### Core Workflow
- [ ] **Damage photo capture** — guided photo intake (front, rear, sides, damage closeups)
- [ ] **Voice damage description** — 60-second voice memo per damage area with auto-transcription (Whisper)
- [ ] **Vehicle identification** — VIN scan/decode → year/make/model/trim detection
- [ ] **AI damage assessment** — computer vision identifies damage types, severity, affected parts
- [ ] **Estimate generation** — AI creates line-item estimate with:
  - Damaged part identification and OEM part numbers
  - Labor time calculations based on industry standards (I-CAR procedures)
  - Paint/material time estimates (primer, base, clear coat)
  - Repair vs replace recommendations
  - Total cost calculation with regional pricing
- [ ] **Review interface** — line-item editor with add/remove/edit functionality
- [ ] **PDF export** — professional estimate document with photos embedded
- [ ] **Data export** — CSV/JSON formats for import into CCC ONE/Mitchell
- [ ] **Job dashboard** — list of all estimates with status tracking

### Auth & Billing
- [ ] Clerk authentication 
- [ ] Stripe subscription ($299/mo Pro, $499/mo Enterprise)
- [ ] 14-day free trial (5 free estimates)

### NOT in MVP
- ❌ Direct CCC/Mitchell API integration (Phase 2)
- ❌ Parts supplier integration
- ❌ Insurance company submission
- ❌ Multi-location management
- ❌ Customer communication portal
- ❌ Inventory management
- ❌ Scheduling/workflow management

## Tech Stack

- **Frontend:** Next.js 14 + Tailwind + shadcn/ui (Arcline starter template)
- **Auth:** Clerk
- **Database:** Neon (PostgreSQL) + Drizzle ORM
- **Payments:** Stripe
- **AI — Vision:** GPT-4o (damage analysis + part identification)
- **AI — Voice:** Whisper API (damage description transcription)
- **AI — Estimation:** GPT-4o with structured output (line item generation)
- **Data:** NAPA/LKQ parts database API, Mitchell/Audatex labor time data (licensed)
- **Storage:** Vercel Blob (photos)
- **PDF:** React-PDF
- **Hosting:** Vercel

## AI Pipeline (Core IP)

```
[VIN Scan] → Vehicle Database → vehicle_specs.json
   ↓
[Damage Photos] → GPT-4o Vision → damage_analysis.json
   ↓  
[Voice Description] → Whisper → damage_transcript.txt
   ↓
[vehicle_specs + damage_analysis + transcript] → GPT-4o (structured output) → estimate_lines[]
   ↓
estimate_lines[] → Parts Database API → enriched_estimate_lines[]
   ↓
enriched_estimate_lines[] → Review UI → final_estimate
   ↓
final_estimate → PDF/Export Generator → deliverable_estimate
```

### Estimate Line Schema
```json
{
  "vehicleInfo": {
    "vin": "1HGBH41JXMN109186",
    "year": 2021,
    "make": "Honda", 
    "model": "Civic",
    "trim": "Sport"
  },
  "damageAreas": [
    {
      "location": "Front Bumper",
      "damageType": "Impact/Crush",
      "severity": "Major",
      "recommendation": "Replace",
      "confidence": 0.92,
      "sourcePhotos": ["front_01.jpg", "front_02.jpg"]
    }
  ],
  "estimateLines": [
    {
      "category": "Parts",
      "description": "Front bumper cover",
      "partNumber": "04711-TBA-A00ZZ",
      "partType": "OEM",
      "quantity": 1,
      "unitPrice": 387.50,
      "totalPrice": 387.50,
      "supplier": "Honda"
    },
    {
      "category": "Labor", 
      "description": "R&I front bumper cover",
      "laborCode": "FB001",
      "laborHours": 2.1,
      "laborRate": 85.00,
      "totalPrice": 178.50,
      "procedure": "I-CAR standard"
    },
    {
      "category": "Paint",
      "description": "Paint bumper cover",
      "paintCode": "NH731P",
      "paintType": "3-Stage",
      "paintHours": 1.8,
      "materialCost": 45.00,
      "laborCost": 153.00,
      "totalPrice": 198.00
    }
  ]
}
```

## Pricing

| Plan | Price | Includes |
|------|-------|----------|
| Pro | $299/mo | 100 estimates/mo, 3 users, PDF export, data export |
| Enterprise | $499/mo | Unlimited estimates, 10 users, API access, priority support |
| Volume | Custom | 500+ estimates/mo, white-label, dedicated success manager |

**ROI pitch:** Average shop saves 2 hours per estimate. At $85/hr loaded cost, that's $170 saved per estimate. Tool pays for itself with 2 estimates per month.

## Success Metrics (First 90 Days)

- 200 trial signups
- 25 paying customers ($299/mo avg = $7,475 MRR)
- <10 min average time from photos to draft estimate
- >85% line item accuracy vs manual CCC/Mitchell estimates  
- NPS >50

## Competitive Positioning

**Tagline:** "Estimate smarter, not harder. Break free from $3K/month insurance software."

**Not competing with:**
- CCC/Mitchell directly (we export to them, don't replace)
- Tractable (they serve insurers, we serve shops)
- Parts suppliers (we integrate with them)

**Competing with:**
- Manual CCC/Mitchell data entry (3 hours → 10 minutes)
- Expensive incumbent pricing ($3,000/mo → $299/mo)
- Insurance-owned software bias (independent platform)

**Key differentiators:**
1. **Shop-first design** — Built for shops, not insurers
2. **Radical cost reduction** — 90% cheaper than incumbents
3. **AI-first workflow** — Photos + voice → complete estimate
4. **Export compatibility** — Works with existing shop workflows
5. **No vendor lock-in** — Own your estimate data

## Distribution Strategy

1. **Facebook groups** — I-CAR groups, collision repair communities (60K+ active members)
2. **Industry forums** — BodyShopBusiness.com, AutoBodyNews, Reddit r/Autobody
3. **Trade shows** — NACE Automechanika, SEMA, regional shop association events
4. **Cold outbound** — Scraped shop directories, LinkedIn targeting estimators/owners
5. **Content/SEO** — "How to reduce estimating costs", "CCC alternatives", "AI collision estimation"
6. **Referral program** — $500 credit for successful shop referrals
7. **Industry partnerships** — I-CAR training centers, equipment suppliers

## Phase 2 Roadmap (6-12 months)

- **Direct integrations** — CCC ONE API, Mitchell Cloud API
- **Parts optimization** — Real-time aftermarket vs OEM pricing comparison
- **Supplement automation** — AI identifies missed items from photos/voice
- **Mobile scanning** — Live damage assessment via smartphone camera
- **Historical analysis** — Shop-specific accuracy improvement over time
- **Team collaboration** — Estimator review workflows, approval chains
- **Customer portal** — Photo sharing, estimate approval from vehicle owners
- **Insurance submission** — Direct estimate delivery to major carriers

---

## Build Decision

**Ready for development.** Recommend immediate build based on:

1. **Massive market pain** — Shops literally complaining about $3K/mo costs on Reddit
2. **Clear value prop** — 90% cost reduction + 80% time savings
3. **AI timing advantage** — GPT-4o vision now accurate enough for damage assessment
4. **No direct AI competitors** — Tractable serves insurers, incumbents adding AI but keeping high prices
5. **Export strategy reduces friction** — Don't need to replace CCC/Mitchell entirely
6. **15,000+ target shops** — Massive TAM with clear pain points
7. **Climate change tailwinds** — More severe weather = more collision repairs