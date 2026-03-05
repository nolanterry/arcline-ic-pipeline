# HVAC LoadAI Marketing Site Build Prompt

## Project Overview
Build a complete marketing website for **HVAC LoadAI** - an AI-powered Manual J load calculation and equipment sizing tool for HVAC contractors. Follow the established Arcline pattern for structure, styling, and functionality.

## Site Architecture

### Core Pages
1. **Landing Page** (`/`) - Hero, features, pricing, CTA
2. **Features** (`/features`) - Detailed feature breakdown
3. **Pricing** (`/pricing`) - Plans and pricing tiers
4. **About** (`/about`) - Company story and mission
5. **Contact** (`/contact`) - Contact form and support info
6. **Blog** (`/blog`) - SEO content hub
7. **Login/Signup** (`/login`, `/signup`) - User authentication

### Tech Stack (Arcline Pattern)
- **Framework:** Next.js 14 with TypeScript
- **Styling:** Tailwind CSS with custom HVAC industry color scheme
- **Components:** React components with shadcn/ui base
- **Icons:** Lucide React for consistency
- **Fonts:** Inter for clean, professional look
- **Deployment:** Static site optimized for fast loading

## Brand & Design System

### Color Palette
```css
:root {
  /* Primary - Professional Blue (trust, technology) */
  --primary: 216 100% 50%;        /* #0080ff */
  --primary-dark: 216 100% 40%;   /* #0066cc */
  
  /* Accent - HVAC Orange (energy, heat) */
  --accent: 25 95% 53%;           /* #ff6b1a */
  --accent-light: 25 95% 63%;     /* #ff8547 */
  
  /* Neutral - Professional Grays */
  --background: 0 0% 98%;         /* #fafafa */
  --foreground: 222 20% 20%;      /* #2d3748 */
  --muted: 210 40% 96%;          /* #f1f5f9 */
  --border: 214 32% 91%;         /* #e2e8f0 */
}
```

### Typography Scale
- **Hero Heading:** text-6xl font-bold (60px)
- **Section Heading:** text-4xl font-bold (36px)
- **Feature Heading:** text-2xl font-semibold (24px)
- **Body Large:** text-lg (18px)
- **Body:** text-base (16px)
- **Small:** text-sm (14px)

## Landing Page Structure

### 1. Hero Section
```typescript
// Key messaging
headline: "Manual J Load Calculations in 6 Minutes, Not 6 Hours"
subheadline: "AI-powered HVAC load calculations and equipment sizing that generates professional proposals instantly. No more Wrightsoft frustrations."

// CTA buttons
primary_cta: "Start Free Trial"
secondary_cta: "Watch Demo"

// Trust indicators
- "ACCA Manual J 8th Edition Compliant"
- "118,000+ Contractors Trust AI Solutions"
- "10x Faster Than Traditional Methods"

// Hero visual: Split screen showing old vs new workflow
left_side: "Traditional: 3 hours of manual data entry in clunky software"
right_side: "LoadAI: Take photo → AI analysis → Professional proposal"
```

### 2. Problem Section
```typescript
section_title: "HVAC Load Calculations Are Broken"

problems: [
  {
    icon: "Clock",
    title: "Takes Forever", 
    description: "Manual J calculations take 1-3 hours per project in outdated software"
  },
  {
    icon: "DollarSign",
    title: "Overpriced Tools",
    description: "Wrightsoft doubled pricing to $200+/month for software that 'hasn't changed since 1981'"
  },
  {
    icon: "AlertTriangle", 
    title: "Compliance Risk",
    description: "Many contractors skip required calculations due to tool complexity, risking permits and rebates"
  }
]

// Real user quotes section
quote_1: "I am a technical person but fuck Wrightsoft" - Reddit r/HVAC
quote_2: "Price has doubled and all they want to do is sell a subscription" - HVAC contractor
quote_3: "I built my own app because nothing good exists" - Small contractor
```

### 3. Solution Demo
```typescript
section_title: "The AI Solution Contractors Actually Want"

workflow_steps: [
  {
    step: 1,
    title: "Enter Address OR Upload Photos",
    description: "AI instantly pulls climate data and analyzes building envelope from photos",
    visual: "Address input field + photo upload interface"
  },
  {
    step: 2, 
    title: "AI Calculates Manual J Load",
    description: "Automated room-by-room analysis following ACCA Manual J 8th Edition standards",
    visual: "AI processing animation with load calculation results"
  },
  {
    step: 3,
    title: "Get Professional Proposal",
    description: "Equipment recommendations, energy savings, and branded PDF ready to send",
    visual: "Professional proposal preview with pricing tiers"
  }
]

// Time comparison
traditional_time: "3 hours of manual work"
loadai_time: "6 minutes from start to proposal"
time_savings: "10x faster workflow"
```

### 4. Key Features
```typescript
features: [
  {
    icon: "Brain",
    title: "Computer Vision Analysis", 
    description: "Upload photos and AI extracts building envelope data, insulation levels, window count, and equipment specs automatically"
  },
  {
    icon: "MapPin",
    title: "Instant Climate Data",
    description: "Enter any US address and get ASHRAE design conditions, climate zones, and local building codes instantly"
  },
  {
    icon: "Calculator",
    title: "ACCA Manual J Compliance",
    description: "Room-by-room heating and cooling load calculations that meet all building code and utility rebate requirements"
  },
  {
    icon: "Zap",
    title: "Equipment Recommendations",
    description: "AHRI-rated equipment database with good/better/best options optimized for calculated loads"
  },
  {
    icon: "FileText",
    title: "Professional Proposals", 
    description: "Branded PDF proposals with equipment specs, energy savings, installation timeline, and multi-tier pricing"
  },
  {
    icon: "Smartphone",
    title: "Works Everywhere",
    description: "Web-based platform works on any device - no Windows-only software or complex installations"
  }
]
```

### 5. Social Proof
```typescript
// Customer logos (when available)
customer_logos: ["Local HVAC contractor logos", "Regional chains", "Equipment suppliers"]

// Testimonials
testimonials: [
  {
    text: "LoadAI cut our proposal time from 3 hours to 6 minutes. Game changer for winning competitive bids.",
    author: "Mike Johnson",
    title: "Owner, Johnson HVAC Services",
    location: "Denver, CO"
  },
  // Add more testimonials as they come in
]

// Stats
stats: [
  { number: "10x", label: "Faster Than Traditional Tools" },
  { number: "95%", label: "Manual J Accuracy Rate" },
  { number: "6 min", label: "Average Time to Proposal" },
  { number: "100%", label: "ACCA Compliant Reports" }
]
```

### 6. Pricing Section
```typescript
pricing_plans: [
  {
    name: "Contractor",
    price: "$149",
    period: "/month",
    description: "Perfect for individual contractors and small teams",
    features: [
      "50 Manual J projects included",
      "Unlimited address lookups",
      "AI photo analysis", 
      "Professional PDF proposals",
      "Equipment recommendations",
      "ACCA compliant reports",
      "Email support"
    ],
    cta: "Start Free Trial",
    popular: true
  },
  {
    name: "Team", 
    price: "$299",
    period: "/month",
    description: "For growing HVAC businesses with multiple technicians",
    features: [
      "150 Manual J projects included",
      "Everything in Contractor",
      "Multi-user accounts",
      "Custom branding",
      "Priority support",
      "API access"
    ],
    cta: "Contact Sales"
  }
]

// Value proposition
annual_savings: "Save $2,000+ annually vs Wrightsoft"
roi_calculation: "ROI in first month for busy contractors"
```

### 7. FAQ Section
```typescript
faqs: [
  {
    q: "How accurate are the AI load calculations?",
    a: "Our AI achieves 95%+ accuracy compared to manual Manual J calculations and is fully ACCA Manual J 8th Edition compliant. All reports meet building code and utility rebate requirements."
  },
  {
    q: "Can I use this on my phone in the field?", 
    a: "Yes! LoadAI is web-based and works on any device. Take photos on your phone, generate calculations, and send proposals right from the job site."
  },
  {
    q: "What about existing Wrightsoft users?",
    a: "Many contractors switch to LoadAI for the speed and modern interface. We offer free migration assistance and can import your existing project data."
  },
  {
    q: "Do the reports satisfy permit requirements?",
    a: "Absolutely. Our Manual J reports are ACCA certified and accepted by permit offices nationwide. We stay current with all local building codes."
  },
  {
    q: "Is there a free trial?",
    a: "Yes! Try LoadAI free for 14 days with full access to all features. No credit card required to start."
  }
]
```

## Blog Content Strategy (5 SEO Posts)

### Post 1: "Manual J Calculator: Complete Guide for HVAC Contractors (2026)"
**Target Keyword:** "manual j calculator" (2,400 monthly searches)
**URL:** `/blog/manual-j-calculator-guide-hvac-contractors`

**Content Structure:**
- What is Manual J and why it's required
- Traditional calculation methods vs software
- How AI-powered calculators work
- Step-by-step calculation process
- Common mistakes and how to avoid them
- Tool comparison and recommendations

### Post 2: "Best HVAC Load Calculation Software: Wrightsoft vs CoolCalc vs AI Tools"
**Target Keyword:** "hvac load calculation software" (1,800 monthly searches)  
**URL:** `/blog/best-hvac-load-calculation-software-2026`

**Content Structure:**
- Market overview and tool categories
- Detailed comparison matrix
- Pros and cons of each option
- Pricing analysis
- User reviews and feedback
- Future trends (AI adoption)

### Post 3: "HVAC Proposal Software: Win More Deals with Professional Estimates"
**Target Keyword:** "hvac proposal software" (1,200 monthly searches)
**URL:** `/blog/hvac-proposal-software-professional-estimates`

**Content Structure:**
- Elements of winning HVAC proposals
- Software features that matter
- Integration with load calculations
- Before/after examples
- ROI of professional proposals
- Implementation best practices

### Post 4: "Wrightsoft Alternative: Modern HVAC Design Tools for 2026"
**Target Keyword:** "wrightsoft alternative" (720 monthly searches)
**URL:** `/blog/wrightsoft-alternative-modern-hvac-design-tools`

**Content Structure:**
- Why contractors are leaving Wrightsoft
- Key features to look for in alternatives
- Modern tool comparison
- Migration considerations
- Cost-benefit analysis
- Success stories from switchers

### Post 5: "Manual J Requirements by State: Building Code Compliance Guide"
**Target Keyword:** "manual j requirements" (900 monthly searches)
**URL:** `/blog/manual-j-requirements-building-code-compliance-guide`

**Content Structure:**
- Federal and state requirements overview
- City-specific mandates
- Permit office compliance
- Utility rebate requirements
- Enforcement trends
- Compliance best practices

## Technical Implementation Notes

### Performance Optimization
```typescript
// Core Web Vitals targets
LCP: < 2.5s  // Largest Contentful Paint
FID: < 100ms // First Input Delay  
CLS: < 0.1   // Cumulative Layout Shift

// Image optimization
- Use Next.js Image component with proper sizing
- WebP format with fallbacks
- Lazy loading for below-fold content
- CDN delivery for static assets
```

### SEO Configuration
```typescript
// Meta tags template
<title>HVAC LoadAI - AI-Powered Manual J Load Calculations</title>
<meta name="description" content="Generate ACCA-compliant Manual J load calculations in 6 minutes with AI. Professional HVAC proposals, equipment sizing, and energy analysis. Free trial." />

// Schema markup
- Organization schema
- Product schema for software
- Review schema for testimonials
- FAQ schema for Q&A section

// Internal linking strategy
- Blog posts link to features and pricing
- Feature pages cross-reference related capabilities
- Pricing page links to relevant blog content
```

### Conversion Optimization
```typescript
// A/B testing elements
- Hero headline variations
- CTA button colors and text
- Pricing presentation format
- Social proof positioning

// Lead capture
- Exit-intent popups with demo offers
- Progressive profiling in signup forms
- Retargeting pixels for remarketing
- Email capture for content downloads
```

### Analytics & Tracking
```typescript
// Essential metrics
- Page views and traffic sources
- Conversion rates (trial signup, demo requests)
- User flow through site
- Blog engagement and shares
- Feature page performance

// Tools integration
- Google Analytics 4
- Google Search Console  
- Hotjar for heatmaps
- Intercom for chat support
```

## Content Guidelines

### Voice & Tone
- **Professional but approachable** - contractors appreciate straight talk
- **Problem-focused** - lead with pain points they recognize
- **Solution-oriented** - always tie features back to business benefits
- **No jargon** - technical terms explained simply
- **Confident** - position as the modern solution

### Key Messaging
- **Speed:** "6 minutes vs 6 hours"
- **Simplicity:** "No training required" 
- **Accuracy:** "ACCA compliant"
- **Modernity:** "Built for 2026, not 1981"
- **Value:** "10x ROI in month 1"

### Call-to-Action Strategy
- **Primary CTA:** "Start Free Trial" (no credit card required)
- **Secondary CTA:** "Watch Demo" (video demonstration)
- **Tertiary CTA:** "Download Guide" (lead magnet)

Build this as a complete, production-ready marketing site that positions HVAC LoadAI as the modern alternative to legacy tools like Wrightsoft, with clear value propositions for HVAC contractors and strong SEO optimization for relevant industry keywords.