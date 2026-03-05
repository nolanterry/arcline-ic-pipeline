# ShieldAI App — Full Build Prompt

Paste into Claude Code in a new project directory (e.g. `~/Projects/shieldai`):

```
Build ShieldAI — an AI tool approval workflow platform for financial services compliance teams. This is a SaaS product where compliance officers, CISOs, and GCs at banks, PE firms, hedge funds, RIAs, and insurance companies can evaluate, approve, and monitor every AI tool their employees want to use.

## Stack
- Next.js 16 (App Router, React 19, TypeScript)
- Tailwind CSS v4 + shadcn/ui components
- Clerk for auth (use placeholder env vars, I'll add real keys)
- Neon Postgres via Drizzle ORM
- Vercel for deployment
- Dev server on port 3003

## Core Product: AI Tool Approval Workflow System

### Data Model (Drizzle schema)

**organizations** — multi-tenant, one per firm
- id, name, slug, industry (PE | banking | hedge_fund | RIA | insurance | fintech), plan (starter | professional | enterprise), createdAt

**users** — Clerk-managed, linked to org
- id, clerkId, orgId, email, name, role (admin | reviewer | requester), department, createdAt

**compliance_frameworks** — SOC 2, SOX, GLBA, FINRA, SEC, EU AI Act, custom
- id, orgId, name, slug, isBuiltIn, isActive, controls (jsonb — array of control items), createdAt

**ai_tool_requests** — the core entity
- id, orgId, requesterId, toolName, vendorName, vendorUrl, useCase (text), dataClassification (public | internal | client | mnpi), clientExposure (boolean), regulatoryScope (text), businessJustification (text), urgency (low | medium | high), status (pending | in_review | approved | denied | conditional | withdrawn), riskTier (auto-calculated: low | medium | high | critical), riskScore (0-100), assignedReviewers (jsonb), currentStep, createdAt, updatedAt, resolvedAt

**reviews** — individual reviewer decisions
- id, requestId, reviewerId, decision (approve | deny | condition | escalate | request_info), rationale (text), conditions (text, nullable), reviewedAt

**ai_tool_registry** — approved tools = living registry
- id, orgId, toolName, vendorName, vendorUrl, approvedRequestId, owner (userId), dataAccess (jsonb), certifications (jsonb — SOC2, ISO27001, etc), renewalDate, status (active | sunset | under_review), approvedAt, lastReviewedAt

**audit_log** — every action, immutable
- id, orgId, userId, action (request_submitted | review_started | approved | denied | condition_added | escalated | info_requested | tool_added_to_registry | tool_sunset | export_generated), targetType, targetId, metadata (jsonb), timestamp

**workflow_templates** — configurable per org
- id, orgId, name, riskTier, steps (jsonb — ordered array of {role, action, parallel}), autoApprove (boolean), createdAt

### Pages & Routes

**Dashboard** `/dashboard` — Pending reviews count, recent requests, risk distribution chart, approval velocity, quick stats
**Request Portal** `/requests/new` — Multi-step form: Tool Info → Use Case & Data → Business Justification → Review & Submit. Auto-calculate risk tier on submit.
**Request Detail** `/requests/[id]` — Full request, risk score breakdown, workflow timeline, reviewer actions (approve/deny/condition/escalate)
**My Requests** `/requests` — Filterable table by status, risk tier, date range
**AI Tool Registry** `/registry` — Searchable table of approved tools, sunset action
**Compliance Frameworks** `/frameworks` — Toggle frameworks on/off, view controls, add custom
**Workflow Builder** `/workflows` — Configure review steps per risk tier, drag-and-drop ordering
**Audit Trail** `/audit` — Searchable log, export CSV/PDF, "SEC Exam Export" button
**Reports** `/reports` — Approval velocity, tools by risk tier, department adoption, exportable charts
**Settings** `/settings` — Org settings, user management, notifications, API keys

### Risk Scoring Engine (`src/lib/risk-engine.ts`)
- MNPI data → automatic critical
- Client data + no SOC 2 → high
- Client data + SOC 2 → medium
- Internal data only → low
- Client exposure → bump one tier
- Regulatory scope (reporting/recommendations) → bump one tier
- Unknown/new vendor → +20 to score

### Seed Data
- 6 compliance frameworks (SOC 2, SOX, GLBA, FINRA, SEC AI Guidance, EU AI Act) with 5-10 controls each
- 4 workflow templates (one per risk tier)
- Sample tools: ChatGPT (approved with conditions), GitHub Copilot (approved), Perplexity (under review), Custom AI vendor (denied)
- Sample audit log entries

### UI/UX
- Dark navy + indigo brand colors (professional, finance-appropriate)
- shadcn/ui throughout
- Mobile-responsive but desktop-primary
- Status badges: green/red/yellow/blue/gray. Risk tier badges: green/yellow/orange/red.
- Toast notifications, breadcrumbs, command palette (Cmd+K)

### Auth & Multi-tenancy
- Clerk handles auth + org switching + invitations
- Every query scoped to orgId
- Roles: admin (full), reviewer (review + registry), requester (submit + view own)
- Middleware: protect /dashboard routes, redirect unauthenticated to /sign-in

Build the complete app. Every page functional with real data flow. Use server actions for mutations. Make it feel like production SaaS that a CCO at a PE firm would use.
```
