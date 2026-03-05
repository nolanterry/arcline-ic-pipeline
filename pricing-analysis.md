# Arcline Portfolio — Pricing Analysis

## FenceCalc

### Competitor Pricing
| Product | Price | Model |
|---------|-------|-------|
| Fence Cloud | $175-545/mo | Per-tier (Essential/Pro/Enterprise) |
| mySalesman | $175/mo | Flat |
| ArcSite | $120-160/mo | Per-user |
| Jobber | $39-599/mo | Per-tier (user limits: 1/5/15/unlimited) |
| Housecall Pro | $49-229/mo | Per-tier (1/5/unlimited users) |
| FieldFuze | $0/mo + 2.9% payments | Payment processing monetization |
| ServiceTitan | $245-399+/mo | Annual contract, per-user |

### Analysis
- Fence-specific tools (Fence Cloud, mySalesman) cluster at **$175/mo**
- Generic field service (Jobber, HCP) start cheap but scale to $229-599
- FieldFuze is free but 2.9% on payments = expensive at volume ($50K/mo payments = $1,450)

### Recommendation: **$79/mo → KEEP**
- Massive undercut vs fence-specific ($175+). Clear value story.
- Better than Jobber/HCP at the unlimited-users tier ($229-599/mo)
- $79 × unlimited users is the killer positioning
- Annual: $59/mo ($708/yr) — save $240
- Could test $99/mo in 6 months after establishing user base

---

## ShieldAI

### Competitor Pricing (AI Governance / GRC)
| Product | Price | Model |
|---------|-------|-------|
| Vanta | $10,000+/yr (~$833/mo) | Annual contract |
| Drata | $7,500+/yr (~$625/mo) | Annual contract |
| Sprinto | $4,000+/yr (~$333/mo) | Annual contract |
| Secureframe | $8,000+/yr (~$667/mo) | Annual contract |
| Risk Cognizance | Custom | Enterprise |
| OneTrust | $15,000+/yr | Enterprise |

### Analysis
- Full GRC platforms are **$4,000-15,000+/year** — but they're SOC2/ISO automation platforms, not AI tool approval workflows
- ShieldAI is more niche — specifically AI tool approval for financial services
- Closest comparables are internal AI governance tools, which are mostly custom-built or bolt-ons to existing GRC
- Finance buyers (PE, hedge funds, RIAs) have budget. $79/mo feels like a toy. $149-299/mo signals "serious but accessible"
- The SEC/FINRA compliance angle commands premium pricing

### Recommendation: **$199/mo (Starter) / $499/mo (Professional) / Enterprise custom**

**Starter ($199/mo):**
- Up to 25 AI tool requests/month
- 5 users
- Core workflow (request → review → approve/deny)
- SOC2 + SEC compliance templates
- PDF audit trail export

**Professional ($499/mo):**
- Unlimited AI tool requests
- Unlimited users
- All compliance frameworks (SOC2, SOX, GLBA, FINRA, SEC, EU AI Act)
- Automated risk scoring
- Slack/Teams integration
- API access
- Custom workflows per risk tier

**Enterprise (custom):**
- Multi-entity support
- SSO/SAML
- Dedicated support
- Custom integrations

**Why higher:** Finance = high willingness to pay. Compliance = non-discretionary. $199/mo is still 75% cheaper than Vanta/Drata. Solves a new, urgent problem (AI governance) that existing GRC tools don't address specifically.

---

## FireLog

### Competitor Pricing
| Product | Price | Model |
|---------|-------|-------|
| Inspect Point | $25-100+/user/mo (estimated) | Per-user, tiered (Silver/Gold/Platinum) |
| Uptick | ~$100+/user/mo | Per-user |
| ZenFire | Custom | Mid-market |
| SafetyCulture (iAuditor) | $24/user/mo | Per-user (not fire-specific) |
| GoAudits | ~$25-50/user/mo | Per-user |
| BuildOps | $200+/mo | Multi-trade platform |
| FiReNSpec | $29/user/mo | Per-user (extinguisher focused) |

### Analysis
- Fire-specific tools (Inspect Point, Uptick) are **per-user pricing** at $25-100+/user
- For a 5-tech shop: Inspect Point ≈ $125-500+/mo, Uptick ≈ $500+/mo
- Generic inspection tools (SafetyCulture, GoAudits) are cheaper ($24-50/user) but not fire-specific
- FiReNSpec is cheapest fire-specific at $29/user but limited to extinguishers only
- Small shops (1-5 techs) are extremely price sensitive — $79/mo flat is aggressive

### Recommendation: **$49/mo → LOWER from $79**

**Why lower:**
- Fire protection shops are smaller and more price-sensitive than fence contractors
- At $49/mo unlimited users, a 5-tech shop saves $3,000-6,000/yr vs Inspect Point
- The value story is even more dramatic: "$49/mo vs $100/user/mo = save $5,000/yr"
- Lower price = faster adoption in a market still dominated by paper
- $49 removes all friction — it's an impulse buy for a business owner
- Annual: $39/mo ($468/yr)

**Alternative: $59/mo** — splits the difference, still massively undercuts per-user competitors

---

## Summary — Recommended Pricing

| Product | Current | Recommended | Annual |
|---------|---------|-------------|--------|
| FenceCalc | $79/mo | **$79/mo** ✅ keep | $59/mo |
| ShieldAI | $79/mo | **$199/$499/mo** tiered | $149/$399/mo |
| FireLog | $79/mo | **$49/mo** ↓ lower | $39/mo |

### Revenue Math at Scale
- FenceCalc: 400 customers × $79/mo = **$31,600 MRR** ($379K ARR)
- ShieldAI: 50 Starter + 20 Pro = ($9,950 + $9,980) = **$19,930 MRR** ($239K ARR)
- FireLog: 600 customers × $49/mo = **$29,400 MRR** ($353K ARR)
- **Combined: $80,930 MRR ($971K ARR)**

### Time to $3.6M ARR Target
Need ~4,500 total customers across portfolio at blended ~$67/mo average
