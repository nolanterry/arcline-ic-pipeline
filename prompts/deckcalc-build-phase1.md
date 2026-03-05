# DeckCalc — Claude Code Build Prompt (Phase 1: Fork & Core Logic)

## Context
We're forking the FenceCalc app (a Next.js fence contractor estimating tool) to create DeckCalc — the same concept but for deck contractors. The FenceCalc codebase is at ~/Projects/fencecalc.

## Instructions

IMPLEMENT EVERYTHING. Do not leave TODOs or placeholders.

### Step 1: Fork and Rebrand
1. Copy the entire fencecalc codebase to ~/Projects/deckcalc
2. Initialize a new git repo
3. Global find/replace in ALL files:
   - "FenceCalc" → "DeckCalc"
   - "fencecalc" → "deckcalc"
   - "fence" → "deck" (be careful with context — "fence contractor" → "deck contractor", etc.)
   - "thefencecalc.com" → "thedeckcalc.com"
   - Update the color scheme: primary green → warm brown/cedar (#8B4513 or similar earth tone)
   - Logo concept: 📐 or a deck icon instead of fence

### Step 2: Replace Material Database
Replace ALL fence materials with deck materials. Create a comprehensive material database:

**Decking Boards:**
- Trex Enhance Basics ($3.50/sqft)
- Trex Enhance Naturals ($4.50/sqft)
- Trex Transcend ($6.50/sqft)
- TimberTech Edge ($3.75/sqft)
- TimberTech Legacy ($5.00/sqft)
- TimberTech Vintage ($6.00/sqft)
- AZEK Harvest ($5.50/sqft)
- AZEK Arbor ($7.00/sqft)
- Pressure-Treated Pine ($1.75/sqft)
- Cedar ($3.50/sqft)
- Redwood ($5.00/sqft)
- Ipe ($8.00/sqft)

**Railing (per linear foot):**
- Composite railing ($25/lf)
- Aluminum railing ($30/lf)
- Cable railing ($45/lf)
- Glass panel railing ($60/lf)
- Wood railing ($15/lf)

**Substructure (auto-calculated):**
- Pressure-treated joists (2x8: $1.50/lf, 2x10: $2.00/lf, 2x12: $2.75/lf)
- Beams (doubled 2x10: $4.00/lf, doubled 2x12: $5.50/lf)
- Posts (6x6 PT: $3.50/lf)
- Concrete footings ($15 each)
- Ledger board ($2.50/lf)
- Joist hangers ($3 each)
- Post bases ($8 each)

**Fasteners:**
- Hidden fasteners ($0.75/sqft)
- Composite screws ($0.35/sqft)
- Structural screws ($0.15/sqft)

**Stairs (per step):**
- Composite treads ($45/step)
- Wood treads ($20/step)
- Stringers ($25/stringer)

### Step 3: Calculator Logic
Replace fence calculator with deck-specific math:

**Input fields:**
- Deck length (ft)
- Deck width (ft)
- Deck shape (rectangle, L-shape, wrap-around)
- Deck height from ground (ft)
- Decking material (dropdown from database)
- Board pattern (straight, diagonal, herringbone)
- Joist spacing (12", 16", 24" OC)
- Railing type + linear footage
- Number of stair steps
- Number of stair stringers (default 3)

**Calculations:**
- Decking sq ft = length × width (for rectangle) + waste factor (straight: 10%, diagonal: 15%, herringbone: 20%)
- Joist count = (length / joist_spacing_ft) + 1, joist length = width
- Beam count based on span tables (every 8ft for 2x8 joists, every 10ft for 2x10)
- Post count = beam_count × (width / 8ft max post spacing) + 1 per beam end
- Footing count = post count
- Railing posts = railing_lf / 6ft spacing + 1
- Fastener qty = sq ft × fastener_rate
- Total material cost = sum of all components
- Labor estimate = sq ft × $15-25/sqft (adjustable in settings)
- Total = materials + labor + margin (adjustable %)

### Step 4: Estimate Templates
Pre-built templates that auto-fill common configurations:
1. **Ground-Level Deck** — 12×16, PT pine, straight pattern, wood railing, no stairs
2. **Elevated Deck** — 14×20, composite (Trex Enhance), 4ft height, composite railing, 6 stairs
3. **Multi-Level Deck** — 20×24 main + 10×12 lower, composite (TimberTech), mixed heights, 2 stair sets
4. **Re-Deck (Surface Only)** — existing frame, new decking + railing only
5. **Pergola Add-On** — additional line items for pergola materials

### Step 5: PDF Template
Update the PDF estimate template:
- "Deck Estimate" header
- Material breakdown by category (decking, substructure, railing, stairs, hardware)
- Include Good/Better/Best comparison if tiered
- "Powered by DeckCalc" footer linking to thedeckcalc.com

### Step 6: Update .gitignore, .env.example
- Add proper .gitignore BEFORE first commit
- Create .env.example with all needed env vars (Clerk, Neon, Stripe placeholders)

### Step 7: Commit
- git add -A
- git commit -m "DeckCalc MVP: fork from FenceCalc with deck-specific materials, calculator, and templates"

Do NOT push to GitHub (I'll create the repo first).
