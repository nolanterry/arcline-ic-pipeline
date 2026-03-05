# ClaimScribe AI — Deep Competitor Analysis

*Updated: March 5, 2026*

## The Opportunity

Restoration contractors create insurance claim scopes of work (line-item damage estimates) for every job. Today this requires:
1. Manual site inspection with photos/notes
2. Entering line items into Xactimate (complex, expensive software)
3. Back-and-forth with insurance adjusters on scope disagreements

**ClaimScribe AI thesis:** Photos + voice notes → AI generates Xactimate-compatible scope of work in minutes, not hours.

---

## Tier 1: The Incumbent — Xactimate (Verisk)

### Overview
- **What:** Industry-standard property claims estimating software (the "Excel of insurance claims")
- **Owner:** Verisk Analytics (publicly traded, $35B+ market cap)
- **Market share:** Used by 9 of top 10 insurance carriers + thousands of restoration contractors
- **Founded:** 1986 — nearly 40 years old

### Pricing (Confirmed 2026)
| Plan | Monthly | Annual | Notes |
|------|---------|--------|-------|
| Professional | ~$149/mo | ~$1,200/yr ($100/mo) | Desktop + Online + Mobile, cloud sync |
| Online Only | Lower tier | — | Browser-based, basic sketch + estimate |
| Enterprise | Custom | Custom | Multi-seat, admin dashboards, volume pricing |

**Add-ons:** XactContents (personal property), additional storage, XactScope (guided estimating), Sketch AR (LiDAR)

### Key Features
- Line-item estimating with regionally-updated pricing database (monthly updates)
- Floor plan sketching (Sketch, Sketch AR with LiDAR)
- ESX export format (carrier standard)
- XactScope: guided estimating workflow
- XactRebuild: mitigation-to-rebuild automation
- Desktop, web, and mobile platforms
- Integration with carrier claim systems

### Strengths
- **De facto standard** — carriers expect/require Xactimate-formatted estimates
- **Pricing database** — regional material/labor costs updated monthly
- **Network effect** — adjusters, contractors, carriers all speak "Xactimate"
- **Verisk backing** — deep insurance data + analytics moat

### Weaknesses
- **No AI.** Still 100% manual line-item entry and sketching
- **No photo-to-estimate.** Contractors must manually translate what they see into line items
- **No voice input.** No ability to narrate damage and auto-scope
- **Steep learning curve.** Certification courses exist because it's complex
- **Expensive for small shops.** $149/mo per seat adds up for 3-5 person crews
- **Legacy UX.** Desktop app feels dated

### Risk to ClaimScribe
- **HIGH long-term.** Verisk could add AI features (12-24 month window estimated)
- XactScope shows they're moving toward guided workflows but NOT AI generation
- Sketch AR (LiDAR) shows tech investment but only for measurements, not scope generation

### Our Positioning
**Don't replace Xactimate — be the AI layer on top.** Generate Xactimate-compatible ESX output. "AI co-pilot for Xactimate users."

---

## Tier 2: Documentation & Field Tools

### Encircle (getencircle.com)

**What:** Field documentation app for restoration contractors — photos, videos, notes, floor plans, moisture readings, e-signatures, and carrier-ready reports.

**Pricing:**
- 3 tiers based on **jobs per year** (not per-user)
- All plans: unlimited users, unlimited storage, mobile + web
- Estimated: $100-300/mo depending on job volume (not publicly listed, demo-gated)

**Key Stats:**
- Clients invoice **$500-1,500 MORE per claim** with better documentation
- Used across US, Canada, Australia, UK
- Strong in water damage/mitigation documentation

**Features:**
- Photo/video capture with auto-organization by room/area
- Moisture mapping
- Floor plan creation
- E-signatures (work authorizations)
- Carrier-ready PDF reports
- Offline capability

**Critical Gap:** Does NOT generate scopes of work or estimates. Documents damage thoroughly but stops there. Contractor still must manually enter everything into Xactimate.

**Our Angle:** ClaimScribe picks up exactly where Encircle stops. Turn documented damage INTO line-item scopes. Potential integration partner (import Encircle data → generate scope).

---

### Albi (albiware.com)

**What:** All-in-one restoration management software built by former restoration contractors.

**Pricing:** Starting at **$60/mo per user**, no contracts

**Features:**
- Job management + CRM
- Photo documentation
- Moisture mapping
- Reports + automation
- Asset tracking
- Financial tracking
- Zapier integrations

**Key Stat:** Claims to save **$1,500 per employee per month** in efficiency gains.

**Critical Gap:** Job management focus, not scope/estimate generation. No AI. No Xactimate integration.

**Our Angle:** Different category — Albi is operational software (like Jobber for restoration). ClaimScribe is scope generation. Complementary, not competitive.

---

### magicplan

**What:** Floor plan + photo documentation app (also serves restoration)

**Pricing:** $10-40/mo (consumer/prosumer pricing)

**Features:**
- LiDAR floor plan scanning
- Photo documentation
- Xactimate integration (sketch import)
- General purpose (real estate, restoration, renovation)

**Gap:** General purpose, not restoration-specific. No scope generation. No AI damage assessment.

---

## Tier 3: Computer Vision / AI (Insurance Carrier Side)

### Hover (hover.to)

**What:** Smartphone photos → 3D property models with accurate measurements

**Funding:** $200M+ raised (Series D, major VC-backed)

**Pricing:**
| Plan | Turnaround | Export Formats | Target |
|------|-----------|----------------|--------|
| Starter | 12 hours | PDF only | Small contractors |
| Pro | 4 hours | PDF, XLS, XML, JSON, ESX, SKP, DWG, DXF | Mid-market |
| Enterprise | 2 hours | All formats | Carriers, large contractors |
| Add-on: Expedited | 1 hour (roof), 90 min (full exterior) | — | All plans |

**Features:**
- Computer vision: photos → 3D exterior model
- Roof, siding, window measurements
- Interactive 3D walkthroughs
- Homeowner self-scan capability
- Export to Xactimate (ESX), CAD, and more

**Critical Gaps:**
- **Exterior only.** No interior damage assessment
- **Measurements, not scopes.** Tells you the roof is 2,400 sq ft, not that it needs 24 squares of architectural shingles replaced
- **Carrier-focused sales motion.** Enterprise pricing, not contractor self-serve
- **No damage detection.** Measures properties, doesn't identify or classify damage

**Our Angle:** We serve the CONTRACTOR side with INTERIOR damage scoping. Hover measures the outside; ClaimScribe scopes the damage inside. Different buyer, different workflow, different problem.

**Validation:** $200M+ raise proves insurance tech is investable. Their exterior focus leaves interior wide open.

---

### CoreLogic / Cotality (corelogic.com)

**What:** Property data + analytics platform for insurance carriers. Recently rebranding to "Cotality."

**Products:**
| Product | What It Does |
|---------|-------------|
| Claims Inspect | Mobile inspection app — offline field inspections, peril-specific forms, photo annotation |
| Claims Scope | Automated roof estimating — aerial CAD + auto material quantity calculation |
| Workspace | Claims workflow management — centralizes data, automates assignment, analytics |
| Claims Dispatch | Resource management — assigns right adjuster to right claim |

**Target:** Insurance carriers exclusively (enterprise contracts)

**Key Capabilities:**
- Aerial imagery → roof measurement + damage detection
- Guided inspection workflows by peril type (hail, wind, fire, water)
- Integration with carrier CMS systems
- Offline capability for catastrophe sites

**Critical Gaps:**
- **Enterprise only.** Not sold to individual contractors
- **Carrier workflow.** Built for adjusters, not restoration contractors
- **Roof-focused AI.** Claims Scope automates roof estimates but not interior
- **Not Xactimate-compatible output** for contractors — feeds into carrier systems

**Our Angle:** CoreLogic proves AI-driven scope generation works (for roofs, for carriers). ClaimScribe applies the same concept to interior damage, for contractors, with Xactimate-compatible output.

---

### Symbility (symbilitysolutions.com) — Now Part of CoreLogic

**What:** Alternative to Xactimate for claims estimating. Owned by CoreLogic since 2019.

**Products:**
- Claims Workspace: browser-based estimating
- Claims Estimate: mobile estimating
- CAPTURE: field documentation + sketching

**Features:**
- Own pricing database (alternative to Xactimate's)
- O&P included in line items
- Browser-based (no desktop install)
- Carrier-mandated for some insurers (mostly Canadian market)

**Market Position:** Distant #2 to Xactimate. Some carriers (especially in Canada) mandate Symbility instead of Xactimate.

**Our Angle:** Minor competitor. If we support ESX output, we cover 95%+ of the market. Symbility format support could be Phase 2.

---

## Tier 4: AI Claims Processing (Different Category)

### CLARA Analytics (claraanalytics.com)
- **What:** AI claims intelligence for casualty (not property) — document analysis + claims guidance
- **Target:** Carriers, MGAs, reinsurers, self-insured orgs
- **Not competitive:** Casualty claims (workers comp, liability), not property damage

### Adjust Square (adjustsquare.com)
- **What:** AI-powered personal property/contents estimating
- **Focus:** Automates contents claims (listing damaged personal belongings + values)
- **Interesting because:** Uses AI for claims, but contents (furniture, electronics) not structure (walls, roof, plumbing)
- **Our angle:** We do structural damage scoping; they do contents. Complementary.

### Klear.ai
- **What:** AI claims + risk management platform
- **Target:** Carriers and TPAs
- **Not competitive:** Enterprise platform, different buyer, different problem

---

## Tier 5: Human Estimating Services (AI Replaces These)

### Assistimate, ActionableXact, ClaimGenix, etc.
- **What:** Outsourced Xactimate estimating — contractors send photos/notes, humans write the scope
- **Pricing:** $50-200+ per estimate
- **Turnaround:** 24-48 hours
- **Why they matter:** **Prove demand.** Contractors already pay for scope-of-work generation. ClaimScribe automates this at 10x speed and 10x lower cost.

---

## Competitive Matrix

| Player | Target Buyer | AI? | Interior Damage? | Generates Scope? | Xactimate Compatible? | Price |
|--------|-------------|-----|------------------|-------------------|----------------------|-------|
| **Xactimate** | Contractors + Carriers | ❌ | Yes (manual) | Yes (manual) | ✅ (IS Xactimate) | ~$149/mo |
| **Encircle** | Contractors | Minimal | Yes (docs only) | ❌ | ❌ | ~$150-300/mo |
| **Albi** | Contractors | ❌ | Yes (docs only) | ❌ | ❌ | $60/mo+ |
| **Hover** | Carriers + Large contractors | ✅ CV | ❌ (exterior only) | ❌ (measurements only) | ✅ (ESX export) | Enterprise |
| **CoreLogic Scope** | Carriers | ✅ (roof) | ❌ (roof only) | Yes (roof only) | Carrier format | Enterprise |
| **Symbility** | Carriers (Canada) | ❌ | Yes (manual) | Yes (manual) | Own format | Enterprise |
| **Adjust Square** | Adjusters | ✅ | ❌ (contents only) | Yes (contents) | ❌ | Unknown |
| **Assistimate** | Contractors | ❌ (human) | Yes | Yes (human) | ✅ | $50-200/estimate |
| **ClaimScribe AI** | **Contractors** | **✅ AI + CV + Voice** | **✅** | **✅ (automated)** | **✅ (ESX output)** | **$199-299/mo** |

---

## Gap Analysis: Where Nobody Plays

```
                    Generates Scope?
                    YES                     NO
                ┌──────────────────┬──────────────────┐
    Interior    │                  │   Encircle        │
    Damage      │  ★ ClaimScribe   │   Albi            │
    (AI)        │  (OPEN SPACE)    │   magicplan       │
                ├──────────────────┼──────────────────┤
    Exterior    │  CoreLogic Scope │   Hover           │
    Only        │  (carriers only) │   (measurements)  │
    (AI)        │                  │                   │
                ├──────────────────┼──────────────────┤
    Manual      │  Xactimate       │                   │
    Entry       │  Symbility       │                   │
                │  Assistimate     │                   │
                └──────────────────┴──────────────────┘
```

**The entire upper-left quadrant is empty.** No one uses AI to generate interior damage scopes for contractors. This is the ClaimScribe opportunity.

---

## Pricing Strategy

| Competitor | Price | Model |
|-----------|-------|-------|
| Xactimate Professional | $149/mo | Per seat |
| Encircle | ~$150-300/mo | Per jobs/year |
| Albi | $60/mo+ | Per user |
| Assistimate | $50-200/estimate | Per estimate |
| Hover | Enterprise | Per property |

**ClaimScribe Recommendation: $199/mo** (unlimited users, unlimited scopes)
- **Above Xactimate** ($149) because we ADD value on top — justify as "Xactimate + ClaimScribe = complete workflow"
- **Below outsourced estimating** — contractor doing 10+ claims/month pays $500-2,000 for Assistimate. We're 10x cheaper.
- **ROI pitch:** If ClaimScribe helps you capture even 1 additional line item per claim ($200-500 avg), it pays for itself on the first job.

**Alternative: Per-scope pricing** at $29-49/scope for low-volume contractors (pay-as-you-go option)

---

## Key Strategic Insights

1. **The gap is real and large.** AI + interior damage + scope generation + contractor-focused = nobody does this. Validated by multiple angles.

2. **Don't fight Xactimate — ride it.** ESX export is table stakes. Position as "AI co-pilot for Xactimate" not "Xactimate replacement." Contractors still need Xactimate — they need ClaimScribe to fill it faster.

3. **Voice is the killer UX.** Contractors walk through damage sites narrating: "Master bedroom, north wall, water damage 8 feet up, class 2, need to remove 12 linear feet of baseboard, 64 sq ft of drywall..." Nobody converts this to line items automatically. Voice-to-scope is the wedge.

4. **Photo AI is the second wedge.** Take photos of damage → AI identifies damage type, affected materials, square footage estimates → generates line items. Combine with voice for highest accuracy.

5. **$500-1,500 per claim uplift** (Encircle's proven stat) = instant ROI. Better documentation = more complete scopes = more approved line items = more revenue per job. ClaimScribe makes scopes more thorough by catching items contractors forget.

6. **Outsourced estimating services prove demand at premium prices.** Assistimate charges $50-200 PER estimate for exactly what ClaimScribe automates. At 10-20 claims/month, a contractor pays $500-4,000/month for human estimating. ClaimScribe at $199/mo is a no-brainer.

7. **Hover's $200M+ raise validates insurance AI.** But they went exterior/carrier. Interior/contractor is wide open.

8. **Encircle is a potential integration partner, not a competitor.** Import Encircle documentation → ClaimScribe generates scope. Win-win. Could be a distribution channel.

---

## Risk Matrix

| Risk | Severity | Likelihood | Mitigation |
|------|----------|-----------|------------|
| Xactimate adds AI scope generation | HIGH | Medium (12-24mo) | Move fast, build switching costs, focus on voice UX they won't match |
| AI accuracy insufficient for insurance | HIGH | Medium | Human review workflow, "AI-assisted" not "AI-generated", iterative training |
| ESX format changes break compatibility | Medium | Low | Monitor Verisk updates, maintain format library |
| Contractors resist AI (trust issue) | Medium | Medium | "AI suggests, you approve" workflow, show accuracy metrics, free trial |
| Hover pivots to contractors | Medium | Low | They're enterprise-DNA, unlikely to go SMB |
| Encircle adds scope generation | Medium | Medium | Move first, deeper AI integration, voice UX moat |
| Legal liability for AI estimates | HIGH | Low | Human-in-the-loop required, disclaimers, insurance E&O coverage |

---

## Verdict: STRONG BUILD

**Market timing: NOW.** 12-24 month window before Verisk potentially adds AI to Xactimate.

**Competitive moat plan:**
1. Voice-to-scope workflow (unique, hard to replicate)
2. Photo AI damage classification (trainable on restoration-specific imagery)
3. ESX-native output (speak Xactimate's language)
4. Contractor community / feedback loop (better data = better AI = better scopes)

**Recommended next step:** Product spec + MVP feature list → build prompt → execute

---

*Analysis covers 12 competitors/products across 5 tiers. Data sourced from vendor sites, G2, Capterra, GetApp, SoftwareAdvice, and industry publications.*
