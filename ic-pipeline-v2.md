# Arcline Ventures — Investment Committee Pipeline v2

*March 5, 2026*

---

## Scoring Criteria (1-5 each, 25 max)

| Criteria | What It Measures |
|----------|-----------------|
| **Pain** | How loud, how urgent, how much do they hate the status quo? |
| **Moat** | Data compounds? Switching cost? Hard to replicate? |
| **TAM** | US SMB customers × willingness to pay |
| **Speed** | Can we ship MVP in 2-3 weeks? |
| **ARPU** | Revenue per customer × retention |

**Greenlight: 18+** | **Spec more: 15-17** | **Kill: <15**

---

## LANE A: Estimation & Scoping Tools
*Product scope: Turn inputs into professional cost estimates/scopes of work*
*End user: Estimators, shop owners, field techs*

| # | Product | Industry | End User | Input → Output | ARPU | Pain | Moat | TAM | Speed | ARPU | **Total** |
|---|---------|----------|----------|----------------|------|------|------|-----|-------|------|-----------|
| A1 | **AutoBody AI** | Collision repair | Shop owner / estimator | Vehicle photos → repair estimate | $299 | 5 | 3 | 4 | 4 | 5 | **21** |
| A2 | **ClaimScribe AI** | Restoration | Contractor / estimator | Damage photos + voice → insurance scope | $249 | 5 | 3 | 3 | 5 | 4 | **20** |
| A3 | **RoofScope AI** | Roofing | Contractor / estimator | Roof photos → damage estimate + claim scope | $199 | 5 | 3 | 4 | 3 | 4 | **19** |
| A4 | **FenceCalc** | Fencing | Contractor | Manual input → fence estimate | $79 | 3 | 1 | 3 | 5 | 2 | **14** |
| A5 | HVAC LoadAI | HVAC | Contractor / engineer | Address + photos → Manual J + equipment sizing | $149 | 5 | 3 | 5 | 2 | 3 | **18** |

**Lane thesis:** Every trade needs estimates. Incumbents are expensive, manual, and hate their users. AI generates the estimate from raw inputs (photos, voice, address).

**Lane risk:** Photo-to-estimate is a commodity play once GPT Vision is widespread. Low moat unless we accumulate vertical-specific training data at scale.

**Lane verdict:** Pick 1-2 max. Don't build 5 estimating tools.

---

## LANE B: Compliance & Inspection
*Product scope: Automate legally mandated inspections and generate compliance documentation*
*End user: Field technicians, inspectors, compliance managers*

| # | Product | Industry | End User | Input → Output | ARPU | Pain | Moat | TAM | Speed | ARPU | **Total** |
|---|---------|----------|----------|----------------|------|------|------|-----|-------|------|-----------|
| B1 | **ShieldAI v2** | Finance / Enterprise | Compliance officer | Tool URL → AI security assessment + monitoring | $349 | 4 | 4 | 3 | 3 | 4 | **18** |
| B2 | FireLog v2 | Fire protection | Field tech | Equipment photos → NFPA deficiency report | $49 | 3 | 2 | 3 | 4 | 2 | **14** |
| B3 | Home Inspector AI | Real estate | Home inspector | Property photos → narrative inspection report | $149 | 4 | 2 | 2 | 4 | 3 | **15** |

**Lane thesis:** Regulated industries with mandatory documentation = recurring pain, recurring revenue. Inspections happen on schedule — monthly, quarterly, annually. Built-in retention.

**Lane risk:** Smaller markets per vertical. Compliance requirements differ by jurisdiction. Liability exposure if AI misses something.

**Lane verdict:** ShieldAI v2 is the only one scoring above threshold IF it becomes a real AI product (auto-assessment + monitoring). FireLog and Home Inspector need more pain evidence or higher ARPU to justify.

---

## LANE C: Business Operations & Finance
*Product scope: Run the back office — bookkeeping, pricing, cash flow, proposals*
*End user: Business owner, office manager*

| # | Product | Industry | End User | Input → Output | ARPU | Pain | Moat | TAM | Speed | ARPU | **Total** |
|---|---------|----------|----------|----------------|------|------|------|-----|-------|------|-----------|
| C1 | **BookkeeperAI** | All trades | Business owner | Bank feed + receipts → P&L, tax prep, forecasts | $149 | 5 | 5 | 5 | 3 | 4 | **22** |
| C2 | **PriceRadar** | All trades | Business owner | Market data → competitive pricing intelligence | $79 | 4 | 5 | 4 | 3 | 3 | **19** |
| C3 | CashFlowAI | All trades | Business owner | Pipeline + accounting → cash flow forecast | $99 | 4 | 4 | 4 | 2 | 3 | **17** |
| C4 | SubSafe | Construction | Subcontractor | Paste contract → red-flagged clauses | $49 | 4 | 3 | 5 | 5 | 2 | **19** |

**Lane thesis:** Trades businesses are run on gut feel. No pricing data, terrible bookkeeping, no cash flow visibility, signing contracts they don't read. These tools make the business smarter, not just faster.

**Lane risk:** Horizontal plays (all trades) are harder to market than vertical-specific. "Bookkeeping for contractors" competes with QuickBooks marketing budget.

**Lane verdict:** **BookkeeperAI is the sleeper hit.** Highest moat score in the entire pipeline (financial data lock-in). PriceRadar and SubSafe are strong complements. This lane serves EVERY trade — not locked to one vertical.

---

## LANE D: Customer Acquisition & Communication
*Product scope: Get more customers, answer more calls, close more jobs*
*End user: Business owner, sales/front desk*

| # | Product | Industry | End User | Input → Output | ARPU | Pain | Moat | TAM | Speed | ARPU | **Total** |
|---|---------|----------|----------|----------------|------|------|------|-----|-------|------|-----------|
| D1 | **TradesLine AI** | All trades | Business owner | Inbound call → AI answers, books job, dispatches | $99 | 5 | 4 | 5 | 3 | 4 | **21** |
| D2 | **Scian.io** | B2B SaaS | Marketing/growth team | Feature → full GTM campaign | $2,500 | 4 | 4 | 3 | 2 | 5 | **18** |
| D3 | RFP Responder | General contractors | Estimating team | RFP document → complete bid proposal | $299 | 3 | 3 | 3 | 3 | 4 | **16** |

**Lane thesis:** Revenue is the constraint. Contractors don't lose jobs because of bad work — they lose jobs because they don't answer the phone, can't quote fast enough, or don't follow up. These tools fix the revenue leak.

**Lane risk:** TradesLine requires telephony infrastructure (Twilio/Vonage). Scian is a bigger build with longer sales cycles.

**Lane verdict:** **TradesLine AI is the most exciting product in the entire pipeline.** Universal pain (missed calls), massive TAM (every trade), high moat (voice data), and $99/mo is impulse-buy pricing for a business owner losing $500+ per missed call.

---

## LANE E: Workflow Automation
*Product scope: One action triggers an automated chain of downstream tasks*
*End user: Operations manager, business owner*

| # | Product | Industry | End User | Input → Output | ARPU | Pain | Moat | TAM | Speed | ARPU | **Total** |
|---|---------|----------|----------|----------------|------|------|------|-----|-------|------|-----------|
| E1 | PermitFlow AI | All construction | Contractor / office staff | Project details → permit app + submission + tracking | $149 | 4 | 4 | 4 | 2 | 3 | **17** |
| E2 | JobFlow AI | All trades | Operations manager | Accepted estimate → material order + crew schedule + comms | $199 | 3 | 3 | 4 | 2 | 4 | **16** |

**Lane thesis:** Contractors waste hours on admin tasks that should be automated. One trigger should cascade into 10 actions.

**Lane risk:** Integration-heavy (suppliers, calendars, communication platforms). Harder to build, harder to sell ("workflow automation" is abstract).

**Lane verdict:** PermitFlow is interesting but jurisdiction-specific complexity is brutal. Park this lane until other products have revenue.

---

## THE BOARD — All Products Ranked

| Rank | Product | Lane | Industry | End User | Score | ARPU | Status |
|------|---------|------|----------|----------|-------|------|--------|
| 🥇 | **BookkeeperAI** | C - Operations | All trades | Owner | **22** | $149 | Concept |
| 🥈 | **AutoBody AI** | A - Estimation | Collision | Estimator | **21** | $299 | Spec'd + site live |
| 🥈 | **TradesLine AI** | D - Acquisition | All trades | Owner | **21** | $99 | Concept |
| 4 | **ClaimScribe AI** | A - Estimation | Restoration | Estimator | **20** | $249 | App built + site live |
| 5 | **SubSafe** | C - Operations | Construction | Subcontractor | **19** | $49 | Concept |
| 5 | **PriceRadar** | C - Operations | All trades | Owner | **19** | $79 | Concept |
| 5 | **RoofScope AI** | A - Estimation | Roofing | Estimator | **19** | $199 | Spec'd |
| 8 | **HVAC LoadAI** | A - Estimation | HVAC | Contractor | **18** | $149 | Spec'd |
| 8 | **ShieldAI v2** | B - Compliance | Finance | Compliance | **18** | $349 | MVP exists |
| 8 | **Scian.io** | D - Acquisition | B2B SaaS | Growth | **18** | $2,500 | Site live |
| 11 | PermitFlow AI | E - Workflow | Construction | Office | 17 | $149 | Concept |
| 11 | CashFlowAI | C - Operations | All trades | Owner | 17 | $99 | Concept |
| 13 | RFP Responder | D - Acquisition | Construction | Estimating | 16 | $299 | Concept |
| 13 | JobFlow AI | E - Workflow | All trades | Ops | 16 | $199 | Concept |
| 15 | Home Inspector AI | B - Compliance | Real estate | Inspector | 15 | $149 | Concept |
| 16 | FenceCalc | A - Estimation | Fencing | Contractor | 14 | $79 | **Live** |
| 17 | FireLog v2 | B - Compliance | Fire | Tech | 14 | $49 | MVP built |

---

## IC DECISION FRAMEWORK

### Question 1: How many products do we ship in 2026?
- **Aggressive:** 4-5 products, validate fast, kill fast
- **Focused:** 2 products, go deep, get to $50K MRR each
- **Hybrid:** 1 proven + 1 swing (different lane)

### Question 2: Do we stay in one lane or diversify?
- **Single lane (Estimation):** ClaimScribe + AutoBody. Shared codebase, fast to ship, but commoditization risk.
- **Cross-lane:** One estimation product + one operations/acquisition product. Slower but more defensible portfolio.

### Question 3: What do we do with the live products?
- **FenceCalc** (14/25) — Below kill threshold. Live but no AI, no moat, $79/mo. Decision: keep as cash flow or sunset?
- **FireLog** (14/25) — Below kill threshold. MVP built but low ARPU, small market. Kill or upgrade to v2?
- **ShieldAI** (18/25) — At threshold IF we build the AI auto-assessment. Otherwise it's a form app.

### Question 4: What's the weekend sprint?
Options:
- **A)** Ship ClaimScribe (already built, just needs keys) + start AutoBody app build
- **B)** Ship ClaimScribe + build TradesLine AI MVP (diversify lanes)
- **C)** Ship ClaimScribe + build BookkeeperAI MVP (highest moat)
- **D)** Skip ClaimScribe, build TradesLine + BookkeeperAI (ignore photo lane entirely)
