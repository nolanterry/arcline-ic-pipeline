# FenceCalc App — Pricing & Trial Update Prompt

Paste this into Claude Code in `~/Projects/fencecalc`:

```
Make these changes to the FenceCalc app:

## 1. Update subscription pricing to $79/mo ($59/mo annual)

In `src/app/(dashboard)/subscription-gate.tsx`:
- Change Pro Monthly from $49/mo to $79/mo
- Change Pro Annual from $39/mo ($468/yr) to $59/mo ($708/yr)
- Update "Save $120/yr" to "Save $240/yr"
- Keep the same Stripe price IDs (those are set in Stripe dashboard, not code — I'll update them in Stripe separately)

## 2. Extend trial from 7 days to 14 days

In `src/lib/billing.ts`, in the `initializeTrial` function:
- Change `trialEndsAt.setDate(trialEndsAt.getDate() + 7)` to `+ 14`

In `src/app/(dashboard)/trial-banner.tsx`:
- Update any copy that says "7-day" to "14-day"

## 3. Add "Powered by FenceCalc" to PDF estimates

In `src/app/api/estimates/pdf/route.ts` (or wherever the PDF is generated):
- Add a subtle footer to every PDF: "Created with FenceCalc — fencecalc.co"
- Small, professional, gray text at the bottom of the last page

## 4. Update any marketing copy in the app

Search for "$49" or "49" in any user-facing text and update to "$79". Search for "$39" and update to "$59" for annual.

Commit with message: "Update pricing to $79/mo, extend trial to 14 days, add PDF footer"
```
