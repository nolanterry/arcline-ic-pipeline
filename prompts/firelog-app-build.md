# FireLog MVP — Full Build Prompt

Fork from FenceCalc codebase at ~/Projects/fencecalc. Build FireLog — mobile-first NFPA fire inspection reporting software for small fire protection companies.

## What This Is
FireLog replaces paper inspection checklists for fire protection contractors. They inspect fire extinguishers, sprinklers, fire alarms, and fire doors — all with legally mandated documentation requirements (NFPA codes). Currently they handwrite reports and photocopy them. We digitize the workflow with mobile forms → branded PDF reports → compliance tracking.

## Stack (same as FenceCalc)
- Next.js 16 (App Router, React 19, TypeScript)
- Tailwind CSS v4 + shadcn/ui
- Clerk for auth
- Neon Postgres via Drizzle ORM
- Vercel for deployment
- Dev server on port 3004

## Data Model (Drizzle schema)

### Keep from FenceCalc (rename where needed)
- `customers` → rename to `buildings` (id, userId, buildingName, address, city, state, zip, contactName, contactEmail, contactPhone, buildingType [commercial|residential|industrial|institutional], floors, squareFeet, notes, createdAt)
- `settings` → same (company info, billing, Stripe)
- `invoices` → same
- `activityLog` → same

### New Tables

**inspections** (replaces estimates)
- id, userId, buildingId (FK), inspectionNumber, status (draft|in_progress|completed|submitted|failed), inspectionType (fire_extinguisher|sprinkler|fire_alarm|fire_door|hood_suppression|standpipe|fire_pump), nfpaCode (text — "NFPA 10"|"NFPA 25"|"NFPA 72"|"NFPA 80"|"NFPA 96"), inspectorName, inspectionDate, nextInspectionDate, overallResult (pass|fail|pass_with_deficiencies), notes, signatureData, signedByName, signedAt, pdfGenerated (boolean), createdAt, updatedAt

**inspection_items** (replaces lineItems — individual checklist items)
- id, inspectionId (FK), sectionName (text — groups items by section), itemNumber (int), checklistItem (text — the question/check), result (pass|fail|na|not_inspected), deficiencyNotes (text, nullable), priority (low|medium|high|critical — for failed items), photoUrl (text, nullable), sortOrder, createdAt

**deficiencies** (standalone tracking)
- id, userId, inspectionId (FK), buildingId (FK), itemDescription (text), priority (low|medium|high|critical), status (open|in_progress|resolved|deferred), assignedTo (text, nullable), dueDate (timestamp, nullable), resolvedAt (timestamp, nullable), resolvedNotes (text, nullable), createdAt

**inspection_templates** (pre-built NFPA checklists)
- id, userId (nullable — null = system template), name, inspectionType, nfpaCode, sections (jsonb — array of { sectionName, items: [{ itemNumber, checklistItem }] }), isBuiltIn (boolean), createdAt

## Pre-Built NFPA Templates (Seed Data)

### NFPA 10 — Fire Extinguisher Inspection
Sections:
1. **General** — Accessible, visible, mounted properly, no obstructions, signage present
2. **Physical Condition** — No damage/corrosion, pin/tamper seal intact, pressure gauge in operable range, hose/nozzle condition, weight check
3. **Labels & Tags** — Current inspection tag, certification label, operating instructions legible
4. **Mounting** — Proper height, secure bracket, clearance from floor, cabinet condition (if applicable)

### NFPA 25 — Sprinkler System Inspection
Sections:
1. **Sprinkler Heads** — No damage/corrosion/paint/loading, proper orientation, adequate clearance (18" minimum), correct temperature rating
2. **Piping** — No leaks, proper hangers/supports, no mechanical damage, correct alignment
3. **Valves** — OS&Y valve open and supervised, PIV locked open, tamper switches functional
4. **Gauges** — System/supply gauges readable, proper pressure range
5. **FDC (Fire Department Connection)** — Accessible, caps in place, no damage, threads good condition, signage visible
6. **Alarm Devices** — Water flow alarm tested, supervisory signals tested, alarm panel clear
7. **Risers** — Riser room accessible, spare sprinkler cabinet stocked (minimum 6), wrench available

### NFPA 72 — Fire Alarm System Inspection
Sections:
1. **Control Panel** — No trouble signals, all zones normal, panel accessible, documentation current
2. **Initiating Devices** — Smoke detectors tested, heat detectors tested, pull stations tested, duct detectors tested
3. **Notification Appliances** — Horns/strobes tested, audibility adequate, visual coverage adequate
4. **Wiring** — No visible damage, junction boxes closed, conduit secured
5. **Emergency Communication** — Speakers tested (if applicable), intelligibility adequate
6. **Monitoring** — Central station communication tested, backup power tested

### NFPA 80 — Fire Door Inspection
Sections:
1. **Door Assembly** — No damage/holes/breaks, proper clearance (≤3/4" at bottom, ≤1/8" at top/sides), latching hardware functional
2. **Self-Closing** — Door closes and latches from full open position, closing speed appropriate, no obstructions
3. **Hardware** — Hinges intact (no missing pins), coordinator functional (pairs), astragal condition
4. **Glazing** — Fire-rated glass intact, glazing beads/clips secure, no cracks
5. **Labels** — Fire rating label legible, door/frame/hardware labels present
6. **Hold-Open Devices** — Connected to fire alarm, releases properly on alarm, detector operational

## Pages & Routes

**Dashboard** `/dashboard`
- Open deficiencies count (by priority)
- Inspections due this week/month
- Recent inspections
- Buildings overview
- Quick stat cards

**New Inspection** `/inspections/new`
- Select building (or add new)
- Select inspection type → auto-loads NFPA template
- Step through checklist items: pass/fail/NA per item
- Add deficiency notes + priority on failed items
- Add photos per item
- Overall result auto-calculated (any fail = fail, any fail but resolved = pass with deficiencies)
- Sign and complete

**Inspection Detail** `/inspections/[id]`
- Full checklist with results
- Deficiency summary
- Generate PDF button
- Status management

**Inspections List** `/inspections`
- Filter by building, type, status, date range
- Sort by date, building, type

**Buildings** `/buildings`
- Building list with next inspection dates
- Building detail: inspection history, open deficiencies, contacts

**Deficiencies** `/deficiencies`
- All open deficiencies across all buildings
- Filter by priority, status, building, due date
- Bulk update, assign, resolve

**Reports** `/reports`
- Inspections per month
- Pass/fail rates
- Deficiencies by priority
- Buildings needing attention
- Exportable

**Templates** `/templates`
- View/edit built-in templates
- Create custom templates

**Settings** `/settings`
- Company info, logo, billing (same as FenceCalc)

## PDF Report Template
Professional branded PDF generated for each completed inspection:
- Company header + logo
- Building info (name, address, contact)
- Inspection metadata (date, type, NFPA code, inspector, overall result)
- Checklist results table (item | result | notes)
- Deficiency summary with priority badges
- Photos (if attached)
- Signature block
- "Powered by FireLog" footer with link
- Next inspection date

## UI/UX
- Red/orange/charcoal brand colors (fire-appropriate)
- Mobile-first — inspectors use phones on-site
- Large touch targets for pass/fail buttons (field use with gloves)
- Offline capability (critical — basements, mechanical rooms have no signal)
- Camera integration for deficiency photos

## Pricing
- $79/mo, unlimited users, 14-day free trial (same as FenceCalc)
- Stripe billing (same infrastructure)

Build the complete app. Every page functional. Use server actions for mutations. This should feel like production SaaS that a fire protection company owner would pay for.
