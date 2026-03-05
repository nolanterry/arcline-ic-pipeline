# FenceCalc — Good/Better/Best Tiered Estimates

Add a tiered proposal feature to the existing FenceCalc app. Contractors can present 2-3 options on a single estimate (e.g., Good: treated pine, Better: cedar, Best: vinyl) so customers see choices instead of a single price.

## Why This Matters
Contractors who present tiered options close at higher average job values. The customer anchors on the middle option and feels in control of the decision. This is the #1 feature request from fence contractors.

## What to Build

### Database Changes
Add to the `estimates` table:
- `proposalMode` text — "single" | "tiered" (default "single" for backward compat)

New table `estimate_tiers`:
- `id` text PK
- `estimateId` text FK → estimates.id
- `tierName` text — "Good" | "Better" | "Best" (or custom label)
- `tierOrder` integer — 1, 2, 3
- `fenceType` text
- `fenceHeight` numeric
- `fenceStyle` text (nullable)
- `woodGrade` text (nullable)
- `materialsCost` numeric
- `laborCost` numeric
- `subtotal` numeric
- `markupAmount` numeric
- `taxAmount` numeric
- `totalPrice` numeric
- `pricePerFoot` numeric
- `description` text (optional note for this tier, e.g. "Premium cedar, lifetime warranty")
- `isRecommended` boolean default false (highlights one tier as "Our Recommendation")
- `createdAt` timestamp

New table `tier_line_items`:
- `id` text PK
- `tierId` text FK → estimate_tiers.id
- `category` text
- `description` text
- `quantity` numeric
- `unit` text
- `unitPrice` numeric
- `totalPrice` numeric
- `sortOrder` integer

### Estimate Form Changes (src/app/(dashboard)/estimates/new/estimate-form.tsx)

Add a toggle at the top of the form: "Single Estimate" | "Tiered Proposal (Good/Better/Best)"

When "Tiered Proposal" is selected:
- Show tabs for each tier: Good | Better | Best
- Each tab has its own fence type, material, style selectors
- Each tab auto-calculates its own materials and pricing independently
- Allow adding/removing tiers (min 2, max 4)
- Allow renaming tier labels (default: Good/Better/Best)
- One tier can be marked "Recommended" (gets a badge)
- Shared fields across all tiers: customer info, address, fence line coords, linear footage, gates, corners, terrain

The linear footage, gates, corners, and terrain are the SAME across tiers (same fence line, different materials). Only the material type, style, grade, and therefore pricing differ.

### PDF Template Changes (src/lib/pdf-template.tsx)

For tiered proposals, the PDF should show:
- Same header (company info, customer info, estimate number)
- Same map/fence line image (if available)
- Instead of one price section, show a comparison table:

```
┌──────────────────┬──────────────┬──────────────┬──────────────┐
│                  │    Good      │   Better ★   │    Best      │
│                  │ Treated Pine │    Cedar     │    Vinyl     │
├──────────────────┼──────────────┼──────────────┼──────────────┤
│ Fence Type       │ Privacy 6ft  │ Privacy 6ft  │ Privacy 6ft  │
│ Material         │ Treated Pine │ Western Cedar│ Vinyl        │
│ Estimated Life   │ 10-15 years  │ 15-20 years  │ 25-30 years  │
│ Maintenance      │ Stain yearly │ Stain 2-3yr  │ None         │
├──────────────────┼──────────────┼──────────────┼──────────────┤
│ Materials        │ $2,100       │ $2,800       │ $3,600       │
│ Labor            │ $1,800       │ $1,800       │ $1,600       │
│ Total            │ $4,500       │ $5,200       │ $5,800       │
│ Per Foot         │ $30/ft       │ $34.67/ft    │ $38.67/ft    │
└──────────────────┴──────────────┴──────────────┴──────────────┘
                              ★ Our Recommendation
```

- Below the table, show full line item details for each tier in expandable sections
- Signature section applies to the SELECTED tier
- Same terms & conditions, notes, footer

### Customer-Facing Estimate Page (src/app/estimate/[token]/page.tsx)

When a customer views a tiered estimate via their link:
- Show the comparison table (responsive, works on mobile)
- Customer selects which tier they want
- Then signs and accepts that specific tier
- The accepted tier is recorded on the estimate

Add to estimates table:
- `acceptedTierId` text (nullable) FK → estimate_tiers.id

### Estimate Detail Page (src/app/(dashboard)/estimates/[id]/page.tsx)

When viewing a tiered estimate:
- Show the comparison table inline
- If accepted, highlight which tier was chosen
- Status buttons work the same way

### API Changes
- PDF generation route needs to handle tiered proposals
- Estimate acceptance route needs to record which tier was accepted
- Create/update estimate actions need to handle tiers + tier line items

## Important
- Existing single-estimate flow MUST continue to work unchanged
- Default mode is "single" — tiered is opt-in
- All existing estimates remain single-mode
- Do NOT break the mobile experience — tiered comparison must be responsive
- Use the same material calculation logic that already exists, just run it per tier
