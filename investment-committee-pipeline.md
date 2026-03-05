# Arcline Ventures — Investment Committee Pipeline

*March 5, 2026*

## Framework

Every opportunity is bucketed by **AI Pattern** (the underlying technology play) and scored on 5 criteria:

| Criteria | What It Measures | Scale |
|----------|-----------------|-------|
| **Pain** | How loud is the problem? Real complaints found? | 1-5 |
| **Moat** | How hard to copy once built? Data compounds? | 1-5 |
| **TAM** | Addressable market size (US SMB customers) | 1-5 |
| **Speed** | Can we ship MVP in 2-3 weeks? | 1-5 |
| **Revenue/Customer** | ARPU × retention potential | 1-5 |

**Minimum score to greenlight: 18/25**
**Kill threshold: below 15/25**

---

## LANE 1: Photo-to-Report
*Pattern: Capture photos → AI analyzes → structured professional output*
*Shared infrastructure: GPT-4o Vision + structured output + PDF generation*

| # | Product | Vertical | ARPU | Pain | Moat | TAM | Speed | Rev | Total | Status |
|---|---------|----------|------|------|------|-----|-------|-----|-------|--------|
| 1 | ClaimScribe AI | Restoration contractors | $249/mo | 5 | 3 | 3 | 5 | 4 | **20** | Spec'd + app built + site live |
| 2 | AutoBody AI | Collision repair shops | $299/mo | 5 | 3 | 4 | 4 | 5 | **21** | Spec'd + site live |
| 3 | RoofScope AI | Roofing contractors | $199/mo | 5 | 3 | 4 | 3 | 4 | **19** | Spec'd, site prompt ready |
| 4 | Home Inspector AI | Home inspectors | $149/mo | 4 | 2 | 2 | 4 | 3 | **15** | Concept only |
| 5 | FireLog v2 | Fire inspection | $49/mo | 3 | 2 | 3 | 4 | 2 | **14** | MVP built, low ARPU |

**Lane assessment:** Strong demand, fast to build, but **low moat** — any dev with GPT-4o Vision can replicate the core workflow. Moat only develops through data accumulation (thousands of damage analyses) and vertical-specific training data. Risk of commoditization within 12-18 months.

---

## LANE 2: Voice/Conversation AI
*Pattern: AI handles phone calls, coaches conversations, or dispatches from voice input*
*Shared infrastructure: Whisper/Deepgram + real-time voice synthesis + scheduling APIs*

| # | Product | Vertical | ARPU | Pain | Moat | TAM | Speed | Rev | Total | Status |
|---|---------|----------|------|------|------|-----|-------|-----|-------|--------|
| 6 | **TradesLine AI** | All trades (HVAC, plumbing, electrical, roofing) | $99/mo per line | 5 | 4 | 5 | 3 | 4 | **21** | Concept |
| 7 | SalesWhisper | Contractor sales teams | $199/mo | 3 | 4 | 3 | 2 | 3 | **15** | Concept |

### TradesLine AI — Deep Dive
AI receptionist that answers contractor phone lines 24/7. Customer calls → AI diagnoses the problem, quotes a ballpark, books the appointment on the contractor's calendar, dispatches nearest tech, sends confirmation text to customer.

- **Pain:** Contractors miss 40-60% of inbound calls. Every missed call is a lost job ($500-5,000). Ruby/Smith.ai charge $300-500/mo for human receptionists.
- **Moat:** Voice model gets trained on trade-specific conversations. After 100K calls, TradesLine knows how to handle "my AC is making a grinding noise" better than any human receptionist. Conversation data = unfair advantage.
- **TAM:** 500K+ trade businesses in US actively advertising (Google LSA, HomeAdvisor, Angi). Every one needs phone answering.
- **Speed:** Harder to build (real-time voice, telephony integration, scheduling). 4-6 week MVP.
- **Revenue:** $99/mo × 500K = $594M TAM. Even at $99/mo, high retention — if it books jobs, nobody cancels.
- **Competitors:** Smith.ai ($240-700/mo, human), Ruby ($235-640/mo, human), Answering365 ($200+/mo, human). AI alternatives emerging but none trade-specific.

**Lane assessment:** **Highest moat** of any lane. Voice data compounds, hard to replicate, sticky product (contractor changes phone routing = high switching cost). Harder to build but more defensible.

---

## LANE 3: Document/Contract AI
*Pattern: Feed in text documents → AI extracts, analyzes, flags, generates*
*Shared infrastructure: LLM document analysis + legal/regulatory knowledge bases*

| # | Product | Vertical | ARPU | Pain | Moat | TAM | Speed | Rev | Total | Status |
|---|---------|----------|------|------|------|-----|-------|-----|-------|--------|
| 8 | **SubSafe** | Subcontractors (all trades) | $49/mo | 4 | 3 | 5 | 5 | 2 | **19** | Concept |
| 9 | PermitFlow AI | All construction trades | $149/mo | 4 | 4 | 4 | 2 | 3 | **17** | Concept |
| 10 | RFP Responder | General contractors | $299/mo | 3 | 3 | 3 | 3 | 4 | **16** | Concept |

### SubSafe — Deep Dive
Paste a subcontractor agreement → AI red-flags dangerous clauses in 30 seconds. Pay-when-paid traps, unlimited indemnification, lien waiver gotchas, scope creep language, insurance requirements you can't meet.

- **Pain:** Subs sign contracts they don't understand because they can't afford $2K for a construction attorney. Horror stories are universal — every sub has been burned.
- **Moat:** Medium. Contract analysis knowledge base grows with each contract analyzed. Could build the largest database of construction contract clauses and their risk profiles.
- **TAM:** 2M+ subcontractors in US. At $49/mo = $1.2B TAM.
- **Speed:** Fast build — it's essentially structured LLM analysis with a clean UI. 2 weeks.
- **Revenue:** Low ARPU ($49/mo) but massive volume potential. Viral distribution — subs share with other subs.
- **Competitors:** ContractPodAi and Ironclad serve enterprises. Nothing serves SMB trade subs.

**Lane assessment:** Lower revenue per customer but **massive TAM and viral potential**. Every sub who avoids a bad contract tells 10 others. Could be a wedge into broader contractor financial tools.

---

## LANE 4: Agentic Workflow (Multi-Step Automation)
*Pattern: One trigger → AI orchestrates a chain of actions across systems*
*Shared infrastructure: Workflow engine + integrations + LLM orchestration*

| # | Product | Vertical | ARPU | Pain | Moat | TAM | Speed | Rev | Total | Status |
|---|---------|----------|------|------|------|-----|-------|-----|-------|--------|
| 11 | **BookkeeperAI** | All trades | $149/mo | 5 | 4 | 5 | 3 | 4 | **21** | Concept |
| 12 | Scian.io | B2B SaaS companies | $2,500/mo | 4 | 4 | 3 | 2 | 5 | **18** | Site live, product not built |
| 13 | JobFlow AI | All trades | $199/mo | 3 | 3 | 4 | 2 | 4 | **16** | Concept |

### BookkeeperAI — Deep Dive
Connect bank feed + snap receipt photos → AI categorizes every transaction, reconciles accounts, generates monthly P&L, flags tax deductions, preps quarterly estimates, exports to CPA.

- **Pain:** Contractors are notoriously terrible at bookkeeping. Most don't know their profit margins. They lose thousands in missed tax deductions. Shoebox of receipts at year-end is the industry standard.
- **Moat:** Financial data compounds. After 12 months, BookkeeperAI knows a contractor's spending patterns, seasonal cash flows, and can predict financial issues. Switching cost is extremely high (moving financial history).
- **TAM:** 3.7M construction businesses + 500K+ other trade businesses. At $149/mo = $750M+ TAM.
- **Speed:** Medium complexity — needs Plaid integration, receipt OCR, accounting logic. 4-5 week MVP.
- **Revenue:** $149/mo with near-zero churn (nobody switches bookkeeping systems). LTV could be $5K+.
- **Competitors:** Bench.co (sold for acquisition, $150-500/mo, human bookkeepers), QuickBooks (self-serve, most contractors can't use it properly), FreshBooks, Wave. None are AI-first for trades.

**Lane assessment:** **Highest retention** of any lane. Financial data = ultimate lock-in. Harder to build but once a contractor's books are in your system, they never leave.

---

## LANE 5: Predictive/Intelligence
*Pattern: Aggregate data → AI identifies patterns → actionable insights*
*Shared infrastructure: Data scraping + analytics + alerting*

| # | Product | Vertical | ARPU | Pain | Moat | TAM | Speed | Rev | Total | Status |
|---|---------|----------|------|------|------|-----|-------|-----|-------|--------|
| 14 | **PriceRadar** | All trades | $79/mo | 4 | 5 | 4 | 3 | 3 | **19** | Concept |
| 15 | CashFlowAI | All trades | $99/mo | 4 | 4 | 4 | 2 | 3 | **17** | Concept |

### PriceRadar — Deep Dive
Monitors competitor pricing in your market. Scrapes HomeAdvisor, Angi, Google LSA, Yelp quotes, and public bid data. Shows "You're 15% below market for 6ft cedar privacy fence in Dallas County."

- **Pain:** Contractors have ZERO pricing intelligence. They guess based on gut feel. Leave money on the table or lose jobs by overpricing. No contractor knows what competitors charge.
- **Moat:** **Highest moat of any product.** Pricing data across thousands of contractors and markets is extraordinarily hard to replicate. This becomes the "Bloomberg Terminal for trades."
- **TAM:** Every contractor who advertises online. 500K+ businesses.
- **Speed:** Medium — need scrapers, data normalization, market definitions. 4-5 week MVP.
- **Revenue:** Lower ARPU but could be bundled with any other product as an upsell.

**Lane assessment:** Hardest to replicate, most valuable data asset long-term, but harder to monetize standalone. Best as a **platform play** that feeds intelligence into other products.

---

## SCORING SUMMARY — Ranked by Total Score

| Rank | Product | Lane | Score | ARPU | Build Status |
|------|---------|------|-------|------|-------------|
| 1 | **AutoBody AI** | Photo | 21 | $299 | Spec'd + site live |
| 1 | **TradesLine AI** | Voice | 21 | $99 | Concept |
| 1 | **BookkeeperAI** | Agentic | 21 | $149 | Concept |
| 4 | **ClaimScribe AI** | Photo | 20 | $249 | App built + site live |
| 5 | **SubSafe** | Document | 19 | $49 | Concept |
| 5 | **PriceRadar** | Intelligence | 19 | $79 | Concept |
| 5 | **RoofScope AI** | Photo | 19 | $199 | Spec'd |
| 8 | **Scian.io** | Agentic | 18 | $2,500 | Site live |
| 9 | **PermitFlow AI** | Document | 17 | $149 | Concept |
| 9 | **CashFlowAI** | Intelligence | 17 | $99 | Concept |
| 11 | JobFlow AI | Agentic | 16 | $199 | Concept |
| 11 | RFP Responder | Document | 16 | $299 | Concept |
| 13 | HVAC LoadAI | Photo | 15* | $149 | Spec'd |
| 13 | Home Inspector AI | Photo | 15 | $149 | Concept |
| 13 | SalesWhisper | Voice | 15 | $199 | Concept |
| 16 | FireLog v2 | Photo | 14 | $49 | MVP built |

*HVAC LoadAI scored lower due to regulatory risk (PE stamp requirements)*

---

## INVESTMENT COMMITTEE QUESTIONS

For each candidate, the committee should decide:

1. **GREENLIGHT** — Build this weekend / this week
2. **SPEC** — Research more, build prompt, validate demand
3. **PARK** — Good idea, wrong time
4. **KILL** — Not worth pursuing

### Recommended Discussion Order

**Round 1 — Ship Now (apps/sites exist):**
- ClaimScribe AI (20) — App built, site live. Ship or kill?
- AutoBody AI (21) — Site live, spec done. Build app?
- FenceCalc — Live product. Keep investing or sunset?

**Round 2 — High-Conviction New Bets:**
- TradesLine AI (21) — Different lane, highest moat, huge TAM. Worth the harder build?
- BookkeeperAI (21) — Highest retention, massive TAM. Worth the complexity?
- SubSafe (19) — Fastest build, lowest ARPU, viral potential. Quick win?

**Round 3 — Portfolio Strategy:**
- How many lanes do we want to be in? (Focus on 1 lane or diversify?)
- Do we want all photo products (fast to ship, low moat) or mix in voice/agentic (slower, higher moat)?
- What's the 12-month portfolio target? (2 products at $50K MRR each? Or 5 products at $10K MRR each?)

---

## MY BIAS (For Transparency)

If I'm voting:
1. **GREENLIGHT ClaimScribe** — it's built, ship it, validate the photo-to-scope pattern
2. **GREENLIGHT one non-photo product** — either TradesLine (voice) or BookkeeperAI (agentic) to diversify the portfolio beyond photo analysis
3. **SPEC SubSafe** — fastest build, viral distribution, even at $49/mo the volume play is compelling
4. **PARK everything else** until products 1-2 have paying customers

The biggest strategic risk is building 5 photo-to-report products that all get commoditized simultaneously. Diversifying across lanes is insurance.
