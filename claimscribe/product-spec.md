# ClaimScribe AI — Product Spec & MVP

*Generated: March 5, 2026*

## One-Liner

Photos + voice → AI-generated insurance claim scope of work in minutes, not hours.

## Problem

Restoration contractors spend 2-4 hours per job creating Xactimate-formatted scopes of work for insurance claims. The process:
1. Walk the damage site, take 50-200 photos
2. Write notes (often on paper or scattered voice memos)
3. Sit at a desk, open Xactimate, manually enter every line item
4. Miss items → insurance underpays → revenue leakage
5. Re-inspect or argue with adjuster → more wasted time

**Pain points:**
- Xactimate is hard to learn (weeks of training)
- Average contractor misses 15-30% of billable line items per scope
- Each missed item = $50-500 in lost revenue
- Small contractors can't afford $350/mo Xactimate + training time
- Outsourced estimating (Assistimate) costs $50-200/estimate and takes 24-48 hours

## Solution

**ClaimScribe AI** = mobile-first app where contractors:
1. **Walk & Talk** — Take photos room-by-room, narrate damage via voice
2. **AI Scopes** — AI analyzes photos (computer vision) + transcribes voice → generates categorized line items with Xactimate codes
3. **Review & Send** — Contractor reviews AI-generated scope, edits as needed, exports Xactimate-compatible file or professional PDF

## Target User

- **Primary:** Restoration contractors (water, fire, mold, storm damage)
  - 25,000+ companies in the US
  - 1-20 employees typical
  - Do 5-50 claims/month
- **Secondary:** Independent insurance adjusters, public adjusters
- **NOT targeting:** Insurance carriers (that's Hover's lane)

## MVP Feature List (Phase 1 — 2-week build)

### Core Workflow
- [ ] **Photo capture** — room-by-room organized photo intake (camera + gallery upload)
- [ ] **Voice recording** — per-room voice memo with auto-transcription (Whisper/Deepgram)
- [ ] **AI scope generation** — photos + transcript → categorized damage line items
  - Room identification (kitchen, bathroom, hallway, etc.)
  - Damage type classification (water, fire, smoke, mold, structural)
  - Material identification from photos (drywall, hardwood, carpet, tile, etc.)
  - Suggested Xactimate line item codes (XactCode mapping)
  - Square footage estimation from photos (approximate, contractor confirms)
- [ ] **Scope review UI** — line-item editor with add/remove/edit, organized by room
- [ ] **PDF export** — professional scope of work document with photos embedded
- [ ] **Project dashboard** — list of all jobs with status (draft, review, sent, approved)

### Auth & Billing
- [ ] Clerk authentication (same as all Arcline products)
- [ ] Stripe subscription ($199/mo Starter, $299/mo Pro)
- [ ] 14-day free trial (3 free scopes)

### NOT in MVP
- ❌ Xactimate ESX file export (Phase 2 — requires format reverse-engineering)
- ❌ Direct Xactimate integration/API
- ❌ Team management / multi-user
- ❌ Adjuster collaboration portal
- ❌ Moisture mapping / equipment tracking
- ❌ Contents inventory (Encircle territory)
- ❌ CRM / job management

## Tech Stack

- **Frontend:** Next.js 14 + Tailwind + shadcn/ui (Arcline starter template)
- **Auth:** Clerk
- **Database:** Neon (PostgreSQL) + Drizzle ORM
- **Payments:** Stripe
- **AI — Vision:** OpenAI GPT-4o (photo analysis + damage classification)
- **AI — Voice:** Whisper API or Deepgram (transcription)
- **AI — Scope:** GPT-4o with structured output (line item generation)
- **Storage:** Vercel Blob or S3 (photos)
- **Hosting:** Vercel
- **PDF:** React-PDF or similar

## AI Pipeline (Core IP)

```
[Photos] → GPT-4o Vision → damage_analysis.json
   ↓
[Voice] → Whisper → transcript.txt
   ↓
[damage_analysis + transcript] → GPT-4o (structured output) → scope_items[]
   ↓
scope_items[] → Review UI → approved_scope
   ↓
approved_scope → PDF Generator → professional_document.pdf
```

### Scope Item Schema
```json
{
  "room": "Master Bathroom",
  "category": "Water Damage",
  "items": [
    {
      "description": "Remove and replace vinyl flooring",
      "xactCode": "FLR VNYL",
      "quantity": 85,
      "unit": "SF",
      "estimatedCost": 425.00,
      "confidence": 0.87,
      "sourcePhotos": ["photo_12.jpg", "photo_13.jpg"],
      "sourceTranscript": "bathroom floor is completely buckled, vinyl lifting everywhere..."
    }
  ]
}
```

## Pricing

| Plan | Price | Includes |
|------|-------|----------|
| Starter | $199/mo | 25 scopes/mo, 1 user, PDF export |
| Pro | $299/mo | Unlimited scopes, 5 users, priority AI, ESX export (Phase 2) |
| Enterprise | Custom | API access, white-label, dedicated support |

**ROI pitch:** One missed line item per claim = $50-500. ClaimScribe catches 15-30% more items than manual scoping. Tool pays for itself on the first claim of the month.

## Success Metrics (First 90 Days)

- 100 signups (free trial)
- 20 paying customers ($199/mo avg = $3,980 MRR)
- <5 min average time from photos to draft scope
- >80% line item accuracy vs professional Xactimate estimate
- NPS >40

## Competitive Positioning

**Tagline:** "Walk the site. Talk through the damage. Get your scope in minutes."

**Not competing with:**
- Xactimate (we complement it — generate their input)
- Encircle (they document, we estimate)
- Hover (they serve carriers, we serve contractors)

**Competing with:**
- Manual Xactimate data entry (3 hours → 5 minutes)
- Outsourced estimating services ($200/estimate → $8/estimate at scale)
- Missed revenue from incomplete scopes

## Distribution Strategy

1. **Facebook groups** — Restoration contractors are VERY active (RIA, IICRC groups)
2. **Cold outbound** — Scraped contractor lists, target owner/estimator role
3. **Content/SEO** — "How to write a restoration scope of work", "Xactimate tips", "insurance claim estimate template"
4. **Conference presence** — Restoration Industry Association (RIA) convention
5. **Xactimate training communities** — Partner with Xactimate trainers as referral channel

## Phase 2 Roadmap

- Xactimate ESX file export (critical for adoption)
- XactConnect integration (submit scopes directly to carriers)
- Team management + role-based access
- Historical scope library (reference past jobs for similar damage)
- AI accuracy improvement via contractor feedback loop
- Contents inventory module
- Moisture mapping integration (connect to Delmhorst/Tramex meters)

---

## Build Decision

**Ready for Nolan's review.** Recommend greenlight based on:
1. Zero competitors in the AI scope generation space for contractors
2. Clear pain point validated by outsourced estimating services market
3. $199-299/mo price justified by immediate ROI ($500+ recovered per claim)
4. Builds on Arcline starter template (2-week build)
5. 25K+ target companies in US alone
6. Growing market (climate change → more storm damage → more restoration work)
