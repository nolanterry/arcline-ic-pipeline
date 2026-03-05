# The Arcline Product Flywheel
## Validated Idea → Revenue in <7 Days

---

## The Full Stack

### 🔍 Research & Validation
| Tool | Role |
|------|------|
| Clay | Market sizing, lead list building, ICP research |
| Google/Brave Search | Competitor analysis, keyword research |
| G2/Capterra | Competitor pricing, feature gaps, review mining |
| Reddit/ContractorTalk | Pain point discovery, voice-of-customer |

### 🎨 Design
| Tool | Role |
|------|------|
| Google Stitch | Prompt → production-ready UI wireframes + React/Tailwind code |
| Nano Banana 2 | AI image generation — hero images, product screenshots, social assets, icons |
| uipro-cli | Design intelligence injected into Claude Code — spacing, typography, color, accessibility, component patterns |
| 21st.dev (Magic MCP) | Community component library — natural language → polished shadcn/ui components |

### 🔧 Build
| Tool | Role |
|------|------|
| arcline-starter | Shared SaaS boilerplate — Clerk auth, Stripe billing, Neon DB, Drizzle ORM, Resend email, trial system |
| Claude Code | AI builds the full app from prompts (--dangerously-skip-permissions) |
| Next.js + Tailwind | Frontend framework (consistent across all products) |
| shadcn/ui | Component system (consistent across all products) |

### 🔐 Infrastructure
| Tool | Role |
|------|------|
| Clerk | Auth, user management, org support — shared across all products |
| Neon | Serverless Postgres — per-product database |
| Drizzle ORM | Type-safe DB layer — migrations, schema |
| Stripe | Billing, subscriptions, trials, customer portal |
| Resend | Transactional email (welcome, receipts, notifications) |
| Vercel | Deploy — git push → live in 30 seconds |

### 📣 Distribution
| Tool | Role |
|------|------|
| Instantly | Cold email outbound — domain warming, sequences, A/B testing |
| Clay | Lead enrichment — company data, contacts, technographics |
| HeyReach | LinkedIn outbound — connection requests, messages, sequences |
| GHL (GoHighLevel) | CRM, pipeline management, client communication |
| Reddit/Forums | Organic community distribution — value-first responses |
| G2/Capterra/ProductHunt | Review site listings — social proof + inbound |
| SEO (blog posts) | Long-tail organic traffic — compounds over time |

### 📊 Operations
| Tool | Role |
|------|------|
| Arcline Command Center | Portfolio status, metrics, roadmaps, decisions |
| GitHub | Source of truth for all code |
| Jarvis (OpenClaw) | Autonomous execution — builds, deploys, content, outbound prep |
| ClickUp | Service delivery orchestration (Scian) |
| Notion | Internal SOPs & resources |

---

## The Flywheel (7-Day Cycle)

### Day 0: Validate
**Input:** Market thesis or pain point observation
**Tools:** Google, G2, Reddit, Clay
**Output:** `ventures/{product}/product-scope.md`
- Market size + TAM
- Competitor analysis (features, pricing, gaps)
- The ONE workflow we're automating
- ICP definition
- Pricing model
- Kill criteria (0 paying in 30 days = dead)

### Day 1: Design + Scaffold
**Tools:** Stitch, Nano Banana 2, uipro-cli, arcline-starter
**Output:** Project scaffolded with design system

```bash
# Clone starter
git clone arcline-starter → {product}
cd {product}

# Inject design intelligence
uipro init --ai claude

# Generate designs in Stitch
# → Export color palette, layout references

# Generate assets with Nano Banana 2
# → Hero images, product screenshots, icons

# Configure .env
# → Clerk, Neon, Stripe placeholders
```

### Day 2-3: Build App
**Tools:** Claude Code, 21st.dev MCP, Stitch designs
**Output:** Working app with auth, billing, core workflow

```bash
claude --dangerously-skip-permissions \
  "Build {product}. [Product scope]. [Stitch designs]. 
   Use 21st.dev components. Follow uipro design rules.
   IMPLEMENT EVERYTHING."
```

- Phase 1: Core workflow (the ONE thing)
- Phase 2: Settings, billing, onboarding
- Phase 3: Polish, mobile responsiveness
- `npm run build` → fix errors → commit

### Day 4: Marketing Site
**Tools:** Claude Code, Nano Banana 2 assets, existing site templates
**Output:** 20+ page marketing site deployed

- Fork existing marketing site (fencecalc-site or firelog-site)
- Rebrand: copy, colors, product name, features
- 5 SEO blog posts targeting buyer keywords
- 3 comparison pages (vs competitors)
- Pricing, switch, referral pages
- Landing pages for paid traffic
- Deploy to Vercel

### Day 5: Distribution Prep
**Tools:** Instantly templates, Clay, Reddit playbook
**Output:** Full GTM ready to fire

- 3 cold email sequences (adapt from templates)
- Lead list via Clay (enriched contacts)
- Reddit/forum playbook (value-first templates)
- G2/Capterra submission copy
- Social proof assets

### Day 6: Deploy + Launch
**Tools:** Vercel, GitHub, Instantly, domain registrar
**Output:** Everything live

- Create GitHub repo, push code
- Deploy app + marketing site to Vercel
- Connect custom domain
- Start domain warming in Instantly
- Submit to review sites
- First Reddit/forum posts

### Day 7: First Outbound
**Tools:** Instantly, HeyReach, Reddit
**Output:** Leads contacted

- Push sequences live in Instantly
- LinkedIn touches via HeyReach
- Start organic community engagement
- Monitor responses

### Day 30: Kill or Scale Decision
- **0 paying customers → Kill.** No exceptions. Archive and move on.
- **1+ paying customers → Double down.** More outbound, more SEO, feature iteration.
- **Pattern recognition feeds next cycle.**

---

## The Compounding Effect

Each product makes the next one faster:

| Asset | Cycle 1 | Cycle 5 | Cycle 10 |
|-------|---------|---------|----------|
| Build time | 7 days | 3 days | 1 day |
| Starter template | Basic | Battle-tested | Production-grade |
| Design system | New | Mature | Bulletproof |
| Outbound templates | Written from scratch | Adapted | Plug and play |
| Marketing site | Built from scratch | Fork and rebrand | 2-hour job |
| Kill/scale judgment | Guessing | Pattern matching | Data-driven |
| SEO domain authority | 0 | Growing | Compounding |
| Component library | Default shadcn | Custom + 21st.dev | Proprietary design system |

---

## One-Time Setup (Already Done)

```bash
# uipro-cli ✅
npm install -g uipro-cli
uipro init --ai claude  # Done on arcline-starter

# 21st.dev Magic MCP ✅
npx @21st-dev/cli install claude
# → Needs API key from 21st.dev

# arcline-starter ✅
# → github.com/nolanterry/arcline-starter

# Google Stitch → stitch.withgoogle.com
# Nano Banana 2 → aistudio.google.com
# Both browser-based, no install needed
```

## Per-Product Setup (5 minutes)

```bash
git clone arcline-starter → {product}
cd {product}
uipro init --ai claude
cp .env.example .env  # Fill Clerk/Neon/Stripe keys
npm install
npm run dev
# → Working SaaS app with auth + billing in 5 minutes
```

---

## The Rule

**Every cycle must PRODUCE a live product.**
Not a plan. Not a doc. Not a prototype.
A deployed app with a marketing site, outbound sequences, and a 30-day kill timer.

If it can't be built in 7 days, it's scoped too big. Narrow the workflow.
