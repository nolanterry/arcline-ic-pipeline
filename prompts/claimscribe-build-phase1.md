# ClaimScribe AI — Claude Code Build Prompt (Phase 1 MVP)

## CONTEXT
You are building ClaimScribe AI — a mobile-first web app where restoration contractors photograph damage, record voice notes, and get AI-generated insurance claim scopes of work. This is the MVP (Phase 1).

## IMPORTANT RULES
- IMPLEMENT EVERYTHING below. Do not stub, skip, or leave TODOs.
- Use the Arcline starter template patterns (Next.js 14 App Router + Tailwind + shadcn/ui + Clerk + Neon + Drizzle + Stripe).
- Mobile-first responsive design. Contractors use this on-site from phones.
- All AI calls use OpenAI API (GPT-4o for vision + structured output, Whisper for transcription).
- Add .gitignore BEFORE first commit.

## TECH STACK
- Next.js 14 (App Router)
- TypeScript
- Tailwind CSS + shadcn/ui components
- Clerk (auth)
- Neon PostgreSQL + Drizzle ORM
- Stripe (subscriptions)
- OpenAI API (GPT-4o + Whisper)
- Vercel Blob (photo storage)
- React-PDF (@react-pdf/renderer) for PDF generation
- Vercel (hosting)

## DATABASE SCHEMA (Drizzle)

### users
- id (uuid, PK)
- clerkId (text, unique)
- email (text)
- companyName (text, nullable)
- plan (enum: 'trial', 'starter', 'pro')
- scopesUsedThisMonth (integer, default 0)
- trialScopesRemaining (integer, default 3)
- stripeCustomerId (text, nullable)
- stripeSubscriptionId (text, nullable)
- createdAt (timestamp)

### projects
- id (uuid, PK)
- userId (uuid, FK → users)
- name (text) — e.g. "Smith Residence - Water Damage"
- address (text, nullable)
- claimNumber (text, nullable)
- insuranceCompany (text, nullable)
- status (enum: 'draft', 'scoping', 'review', 'complete')
- damageType (enum: 'water', 'fire', 'smoke', 'mold', 'storm', 'other')
- createdAt (timestamp)
- updatedAt (timestamp)

### rooms
- id (uuid, PK)
- projectId (uuid, FK → projects)
- name (text) — e.g. "Master Bathroom"
- order (integer)

### photos
- id (uuid, PK)
- roomId (uuid, FK → rooms)
- url (text) — Vercel Blob URL
- aiAnalysis (jsonb, nullable) — GPT-4o vision output
- createdAt (timestamp)

### voiceNotes
- id (uuid, PK)
- roomId (uuid, FK → rooms)
- audioUrl (text) — Vercel Blob URL
- transcript (text, nullable) — Whisper output
- duration (integer) — seconds
- createdAt (timestamp)

### scopeItems
- id (uuid, PK)
- projectId (uuid, FK → projects)
- roomId (uuid, FK → rooms, nullable)
- category (text) — "Water Damage", "Demolition", "Reconstruction", etc.
- description (text) — "Remove and replace vinyl flooring"
- xactCode (text, nullable) — Xactimate line code suggestion
- quantity (decimal)
- unit (text) — "SF", "LF", "EA", "SY"
- unitPrice (decimal, nullable)
- totalPrice (decimal, nullable)
- confidence (decimal) — AI confidence 0-1
- source (enum: 'ai', 'manual') — who created it
- sourcePhotos (text[], nullable) — photo IDs that generated this item
- sourceTranscript (text, nullable) — transcript snippet
- isApproved (boolean, default false)
- createdAt (timestamp)

## APP ROUTES

### Public
- `/` — Landing page (hero + features + pricing + CTA)
- `/sign-in` — Clerk sign-in
- `/sign-up` — Clerk sign-up
- `/pricing` — Pricing page

### Protected (require auth)
- `/dashboard` — Project list with status badges, "New Project" button, scope count usage
- `/projects/new` — Create project form (name, address, claim #, insurance company, damage type)
- `/projects/[id]` — Project detail: rooms list, overall status, "Generate Scope" button
- `/projects/[id]/rooms/[roomId]` — Room detail: photo grid, voice notes, per-room scope items
- `/projects/[id]/scope` — Full scope review: all line items by room, edit/add/delete, approve items, confidence indicators
- `/projects/[id]/export` — PDF preview + download button
- `/settings` — Account, subscription management, company info
- `/api/webhooks/stripe` — Stripe webhook handler
- `/api/webhooks/clerk` — Clerk webhook handler

## CORE FEATURES TO BUILD

### 1. Project Creation Flow
- Form: project name, address (optional), claim number (optional), insurance company (dropdown of top 20 + "Other"), damage type (select)
- After creation → redirect to project detail page
- Auto-create first room "General" 

### 2. Room Management
- Add rooms with name (suggest common names: Kitchen, Master Bedroom, Bathroom, Living Room, Hallway, Garage, Basement, Attic, Exterior)
- Reorder rooms via drag (use @dnd-kit/sortable)
- Delete rooms (with confirmation)

### 3. Photo Capture & Upload
- Camera capture (use native `<input type="file" accept="image/*" capture="environment">` for mobile)
- Gallery upload (multi-select)
- Photo grid view per room with thumbnails
- Delete individual photos
- Upload to Vercel Blob, store URL in DB
- Show AI analysis status badge on each photo (pending/analyzed/error)

### 4. Voice Recording
- In-browser audio recording (use MediaRecorder API)
- Record button with timer, stop to save
- Upload audio to Vercel Blob
- Auto-transcribe via Whisper API (server action)
- Show transcript below each recording
- Delete recordings

### 5. AI Scope Generation (THE CORE)
- "Generate Scope" button on project detail page
- Server action that:
  1. Collects all photos for the project (with room context)
  2. Collects all voice transcripts for the project
  3. Sends photos to GPT-4o Vision with this system prompt:

```
You are an expert restoration contractor and insurance claims estimator. Analyze these damage photos and identify:
1. Type of damage (water, fire, smoke, mold, structural)
2. Affected materials (drywall, flooring type, trim, ceiling, insulation, etc.)
3. Severity (surface damage, partial replacement needed, full replacement needed)
4. Estimated affected area in square feet (approximate from visual)
5. Any secondary damage visible (e.g., water stain on ceiling suggests leak above)

For each identified damage area, provide suggested Xactimate line items with codes.
Return structured JSON.
```

  4. Combines photo analysis + voice transcripts into a second GPT-4o call with structured output:

```
You are generating an insurance claim scope of work. Using the photo analysis and contractor's voice notes below, create a comprehensive list of line items organized by room.

For each item include:
- room (string)
- category (Demolition, Water Mitigation, Reconstruction, Flooring, Painting, Cleaning, Contents, Equipment)
- description (plain English, professional tone)
- xactCode (suggested Xactimate code, e.g., "DRY 5/8" for 5/8" drywall)
- quantity (number)
- unit (SF, LF, EA, SY, HR)
- confidence (0.0-1.0 how confident you are in this item)

Be thorough. Restoration contractors lose revenue by missing items. Include:
- Demo/removal of damaged materials
- Drying equipment if water damage
- Antimicrobial treatment if mold/water
- Reconstruction of removed materials
- Painting/finishing
- Cleaning of affected areas
- Content manipulation (moving furniture)

Do NOT include items not supported by the photos or voice notes.
```

  5. Parse structured output → insert scopeItems into DB
  6. Redirect to scope review page

- Show loading state during generation (streaming progress if possible)
- Check scope usage limits (trial: 3 free, starter: 25/mo, pro: unlimited)

### 6. Scope Review & Edit
- Full line-item table grouped by room
- Each item shows: description, xactCode, quantity, unit, price (if available), confidence badge
- Confidence color coding: green (>0.8), yellow (0.5-0.8), red (<0.5)
- Inline edit any field
- Add new line items manually
- Delete items
- "Approve" checkbox per item (bulk approve all button)
- Summary footer: total items, total estimated value, rooms covered

### 7. PDF Export
- Professional PDF scope of work using @react-pdf/renderer
- Header: company name, contractor info, project address, claim number, insurance company, date
- Body: line items grouped by room, with quantities and descriptions
- Photo appendix: key photos embedded (max 2 per room to keep PDF reasonable)
- Footer: "Generated with ClaimScribe AI — claimscribe.com"
- Download as PDF button

### 8. Dashboard
- Project cards with: name, damage type icon, status badge, date, room count, item count
- Filter by status
- Search by project name
- "New Project" prominent CTA
- Scope usage indicator (X of 25 scopes used this month)

### 9. Subscription & Billing
- Stripe Checkout for plan selection
- Two plans: Starter ($199/mo, 25 scopes), Pro ($299/mo, unlimited)
- 14-day free trial with 3 free scopes
- Billing portal link in settings
- Webhook handles: checkout.session.completed, customer.subscription.updated, customer.subscription.deleted, invoice.payment_failed

### 10. Landing Page
- Hero: "Walk the Site. Talk Through the Damage. Get Your Scope in Minutes."
- Subhead: "AI-powered insurance claim scoping for restoration contractors"
- 3-step visual: 📸 Capture → 🎤 Narrate → 📋 Scope
- Feature grid (6 cards): AI Damage Analysis, Voice-to-Scope, Room-by-Room Organization, Professional PDFs, Xactimate Codes, 5-Minute Scopes
- Social proof section (placeholder testimonials for now)
- Pricing section
- FAQ accordion
- CTA: "Start Your Free Trial"
- Mobile-first, dark professional theme (restoration industry aesthetic)

## STYLING
- Dark theme with blue accents (#2563eb primary)
- Professional, clean, construction-industry appropriate
- Large touch targets for mobile (min 44px)
- shadcn/ui components throughout
- Lucide icons
- framer-motion for subtle transitions (page transitions, card hover)

## ENV VARS NEEDED
```
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=
CLERK_SECRET_KEY=
DATABASE_URL=
OPENAI_API_KEY=
STRIPE_SECRET_KEY=
STRIPE_WEBHOOK_SECRET=
NEXT_PUBLIC_STRIPE_STARTER_PRICE_ID=
NEXT_PUBLIC_STRIPE_PRO_PRICE_ID=
BLOB_READ_WRITE_TOKEN=
```

## FILE STRUCTURE
```
src/
  app/
    (marketing)/
      page.tsx          — Landing page
      pricing/page.tsx  — Pricing page
    (auth)/
      sign-in/[[...sign-in]]/page.tsx
      sign-up/[[...sign-up]]/page.tsx
    (app)/
      dashboard/page.tsx
      projects/
        new/page.tsx
        [id]/
          page.tsx        — Project detail
          scope/page.tsx  — Scope review
          export/page.tsx — PDF export
          rooms/
            [roomId]/page.tsx
      settings/page.tsx
    api/
      webhooks/
        stripe/route.ts
        clerk/route.ts
      ai/
        analyze-photos/route.ts
        transcribe/route.ts
        generate-scope/route.ts
  components/
    ui/               — shadcn components
    project-card.tsx
    room-card.tsx
    photo-grid.tsx
    voice-recorder.tsx
    scope-table.tsx
    scope-item-row.tsx
    confidence-badge.tsx
    pdf-document.tsx
    usage-indicator.tsx
    landing/
      hero.tsx
      features.tsx
      pricing-section.tsx
      faq.tsx
  lib/
    db/
      schema.ts       — Drizzle schema
      index.ts        — DB connection
    ai/
      analyze.ts      — Photo analysis
      transcribe.ts   — Voice transcription
      generate-scope.ts — Scope generation
    stripe.ts
    utils.ts
  actions/
    projects.ts
    rooms.ts
    photos.ts
    voice-notes.ts
    scope.ts
    billing.ts
```

## FINAL CHECKLIST
- [ ] All routes working with proper auth guards
- [ ] Photo upload → Vercel Blob → display working
- [ ] Voice recording → upload → Whisper transcription working
- [ ] AI scope generation produces realistic line items
- [ ] Scope review with inline editing working
- [ ] PDF export generates professional document
- [ ] Stripe subscription flow working
- [ ] Landing page polished and mobile-responsive
- [ ] Dashboard shows accurate project/scope data
- [ ] No TypeScript errors, no console errors
- [ ] .gitignore includes .env*, node_modules, .next
- [ ] git init + initial commit with all files
