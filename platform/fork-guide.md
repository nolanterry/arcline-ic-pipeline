# Arcline Platform — Fork Guide

How to launch a new vertical product from the FenceCalc codebase in <1 week.

## Shared Infrastructure (Copy As-Is)
These files/modules work across any vertical with zero changes:

### Auth & Billing
- `src/middleware.ts` — Clerk auth middleware
- `src/lib/billing.ts` — Stripe subscription checkout, portal, trial init
- `src/lib/subscription-gate.ts` — Access control (trial/active/expired)
- `src/app/(dashboard)/subscription-gate.tsx` — Paywall UI (update pricing)
- `src/app/(dashboard)/trial-banner.tsx` — Trial countdown banner
- `src/app/api/billing/` — Checkout + portal + webhook routes
- `src/app/sign-in/` and `src/app/sign-up/` — Clerk auth pages

### Settings & Account
- `src/lib/db/schema.ts` — Settings table (strip fence-specific fields)
- `src/app/(dashboard)/settings/` — Company info, billing, payment schedule
- `src/lib/actions/settings.ts` — Save settings actions

### PDF Engine
- `src/lib/pdf-template.tsx` — React-PDF template (customize for vertical)
- `src/app/api/estimates/pdf/route.ts` — PDF generation API route

### Customer-Facing Pages
- `src/app/estimate/[token]/` — Customer view, e-sign, accept/decline
- `src/app/api/estimate/[token]/accept/route.ts` — Acceptance API
- `src/components/signature-pad.tsx` — E-signature component

### Payments
- `src/lib/stripe.ts` — Stripe client init
- `src/app/api/billing/webhook/route.ts` — Stripe webhook handler

### UI Components
- `src/components/ui/` — All shadcn/ui components
- `src/components/logo.tsx` — Replace logo
- `src/app/(dashboard)/layout.tsx` — Dashboard shell (sidebar, nav)

### Email
- `src/lib/email.ts` — Resend email templates

## What Changes Per Vertical

### Database Schema
- Keep: customers, settings, invoices, activity_log, photos
- Replace: `estimates` → vertical-specific (e.g., `inspections` for FireLog)
- Replace: `lineItems` → vertical-specific (e.g., `inspection_items`)
- Remove: `estimateTiers`, `tierLineItems`, `pricingData`

### Core Business Logic
- Replace: Material calculation engine (`src/lib/materials.ts` or equivalent)
- Replace: Estimate form (`src/app/(dashboard)/estimates/new/`)
- Replace: PDF template content (keep structure, change fields)
- Replace: Dashboard widgets (keep layout, change metrics)

### Branding
- Update: `src/components/logo.tsx`
- Update: `src/app/layout.tsx` (meta tags, title)
- Update: `tailwind.config.ts` (brand colors)
- Update: `public/` (favicon, OG images)

## Fork Checklist

```bash
# 1. Clone FenceCalc
cp -r ~/Projects/fencecalc ~/Projects/[new-product]
cd ~/Projects/[new-product]

# 2. Remove git history
rm -rf .git && git init

# 3. Update package.json
# - name, description, version

# 4. Update .env.local
# - New Clerk app keys
# - New Neon database
# - New Stripe keys

# 5. Run schema changes
# - Edit src/lib/db/schema.ts
# - Generate migration: npx drizzle-kit generate
# - Push: npx drizzle-kit push

# 6. Update branding
# - Logo, colors, meta tags, favicon

# 7. Replace business logic
# - Material calc → vertical-specific calc
# - Estimate form → vertical-specific form
# - PDF template → vertical-specific template

# 8. Deploy
# - Create Vercel project
# - Connect env vars
# - Push to GitHub
# - Auto-deploy
```

## Estimated Time Per Fork
- **Day 1:** Clone, rebrand, schema changes, deploy skeleton
- **Day 2-3:** Replace core business logic (calculator, form, PDF)
- **Day 4-5:** Polish, test, seed data, marketing site
- **Total: 5 days from code to live product**

## Next Products to Fork
1. **FireLog** — NFPA fire inspection reports ($79/mo)
2. **DeckCalc** — Deck estimating software ($49-79/mo, validated by FieldRate)
3. **BackflowBoss** — Backflow test reports ($79/mo)
4. **SepticPro** — Septic inspection documentation ($79/mo)
