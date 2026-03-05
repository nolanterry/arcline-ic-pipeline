# RoofScope AI Marketing Site Build Prompt

## Project Overview
Build a complete marketing website for RoofScope AI - an AI-powered roof damage assessment and estimation platform for roofing contractors. The site should convert contractors currently paying $5,000/month for AccuLynx to switch to our $199/month solution.

## Tech Stack Requirements
Use the same pattern as ClaimScribe site:
- **Next.js 14** with App Router and TypeScript
- **Tailwind CSS** for styling
- **shadcn/ui** component library
- **Framer Motion** for animations
- **Lucide React** for icons
- **Responsive design** (mobile-first)

## Design Theme
**Dark Professional Roofing Aesthetic**:
- **Primary colors**: Charcoal gray (#1F2937), steel blue (#374151)
- **Accent colors**: Construction orange (#EA580C), safety yellow (#EAB308)  
- **Background**: Dark gradients with construction/roofing imagery
- **Typography**: Modern, bold fonts that convey reliability
- **Visual style**: Industrial, professional, trustworthy

## Site Structure & Content

### 🏠 Homepage (`/`)

#### Hero Section
**Headline**: "From Drone Photos to Insurance Claims in Minutes"
**Subheadline**: "AI-powered roof damage assessment and estimation that saves 80% vs AccuLynx while delivering estimates in 30 minutes, not 4 hours."

**Hero CTA Buttons**:
- Primary: "Start 14-Day Free Trial" 
- Secondary: "Watch Demo"

**Hero Visual**: Split-screen animation showing:
- Left: Drone photo of damaged roof
- Right: Generated estimate PDF with damage annotations

#### Problem Section
**Headline**: "Roofing Software Shouldn't Cost $5,000/Month"

**Pain Points** (3-column grid):
1. **Expensive & Clunky**
   - "AccuLynx costs $60-120/user/month"
   - "Poor mobile experience"
   - "Hidden fees for every feature"

2. **Slow & Manual**  
   - "4+ hours per estimate"
   - "Multiple site visits required"
   - "Error-prone calculations"

3. **Insurance Headaches**
   - "Complex claim documentation"
   - "Adjuster approval delays"
   - "Manual photo organization"

#### Solution Section  
**Headline**: "AI-First Roofing Platform Built for Storm Contractors"

**Features** (animated cards):
1. **📸 AI Damage Detection**
   - "Upload drone photos, get instant damage analysis"
   - "Identifies missing shingles, hail damage, wind uplift"

2. **📐 Automated Measurements**
   - "Precise square footage from aerial imagery"
   - "Pitch calculations and material takeoffs"

3. **💰 Insurance-Ready Estimates** 
   - "Xactimate-compatible scopes in 30 minutes"
   - "Photo evidence mapped to line items"

4. **📱 Mobile-First Design**
   - "Actually works on job sites"
   - "Offline photo capture"

#### Social Proof Section
**Headline**: "Trusted by Storm Contractors Nationwide"

**Testimonials**:
```
"RoofScope cut our estimate time from 4 hours to 30 minutes. The AI damage detection is incredibly accurate."
- Mike Johnson, Johnson Roofing (Texas)

"We're saving $4,000/month vs AccuLynx and getting better insurance approvals."
- Sarah Davis, Storm Guard Roofing (Florida)

"Finally, roofing software that actually works on my phone."
- Carlos Rodriguez, Peak Roofing (Colorado)
```

#### Pricing Section
**Headline**: "Simple, Transparent Pricing"

**Pricing Comparison Table**:
| Feature | AccuLynx | RoofScope AI |
|---------|----------|--------------|
| Monthly Cost | $5,000+ | $199 |
| Per User Fees | $60-120 | Unlimited |
| AI Damage Detection | ❌ | ✅ |
| Mobile App Quality | Poor | Excellent |
| Setup Time | Months | Minutes |

**Pricing CTA**: "Start Free Trial - No Credit Card Required"

#### CTA Section
**Headline**: "Ready to Save $4,000/Month?"
**Button**: "Get Started Free"

### 📋 Features Page (`/features`)

#### Detailed Feature Breakdown
1. **🧠 AI-Powered Damage Detection**
   - Computer vision analysis using GPT-4o Vision
   - Identifies 15+ damage types automatically
   - Confidence scoring for each damage area
   - Before/after comparison capabilities

2. **📐 Precision Roof Measurement**  
   - Automated square footage calculation
   - Pitch detection from aerial angles
   - Waste factor calculations
   - Material quantity takeoffs

3. **💼 Insurance Claim Generation**
   - Xactimate-compatible formatting  
   - Automated damage narratives
   - Photo evidence mapping
   - Supplemental estimate support

4. **📱 Field-Optimized Mobile App**
   - Works offline for photo capture
   - GPS job organization
   - Real-time sync between field/office
   - Large buttons for gloved hands

5. **⚡ 30-Minute Estimates**
   - Upload photos → AI analysis → PDF export
   - Regional pricing integration
   - Branded estimate templates
   - Terms & conditions inclusion

### 💰 Pricing Page (`/pricing`)

#### Main Pricing Plan
**Professional Plan: $199/month**
- Unlimited users
- Unlimited estimates  
- AI damage detection
- Automated measurements
- Insurance-ready PDFs
- Mobile app access
- Email support
- 14-day free trial

#### ROI Calculator
Interactive calculator showing:
- Current software cost input
- Hours saved per estimate
- Monthly job volume
- **Results**: "Save $X,XXX per month"

### 🏢 About Page (`/about`)

#### Company Story
- Founded by construction tech veterans
- Built specifically for storm damage contractors  
- AI-first approach vs legacy software
- Commitment to mobile-first design

#### Team Section
- Founder profiles with industry experience
- Technical expertise in AI/computer vision
- Roofing industry knowledge

### 📞 Contact Page (`/contact`)

#### Contact Form
- Name, company, phone, email
- Current software used
- Number of employees
- Monthly job volume

#### Demo Booking
- Calendar integration for demo scheduling
- "Talk to a Roofing Expert" CTA

## Blog Structure (`/blog`)

### 5 SEO-Optimized Articles

#### 1. `/blog/acculynx-alternative-2025`
**Title**: "Best AccuLynx Alternative in 2025: Save 80% on Roofing Software"
**Meta Description**: "Discover why roofing contractors are switching from AccuLynx to AI-powered alternatives. Compare features, pricing, and user experiences."

**Content Outline**:
- Why contractors are leaving AccuLynx
- Feature comparison table
- Pricing analysis ($5,000 vs $199)
- User testimonials and reviews
- Migration guide

#### 2. `/blog/ai-roofing-software-guide`
**Title**: "AI in Roofing: Complete Guide for Contractors (2025)"  
**Meta Description**: "How AI is transforming roofing estimates. Learn about damage detection, automated measurements, and insurance claim generation."

**Content Outline**:
- Current state of roofing technology
- AI applications in roofing
- ROI of AI-powered tools
- Implementation best practices
- Future trends

#### 3. `/blog/roofing-estimate-software-comparison`
**Title**: "Roofing Estimate Software Comparison: 7 Best Tools for 2025"
**Meta Description**: "Compare the top roofing estimation software. Features, pricing, pros/cons of AccuLynx, JobNimbus, RoofSnap, and AI alternatives."

**Content Outline**:
- Comprehensive feature matrix
- Pricing breakdown by tool
- User review analysis
- Recommendation by company size
- Decision framework

#### 4. `/blog/insurance-claim-roof-estimates`
**Title**: "Insurance Claim Roof Estimates: Best Practices for Contractors"
**Meta Description**: "Master insurance roof claims with proper documentation, Xactimate formatting, and adjuster-approved estimation methods."

**Content Outline**:
- Insurance claim process overview
- Required documentation
- Common adjuster objections
- Photo organization best practices
- Xactimate tips and tricks

#### 5. `/blog/roofing-software-roi-calculator`
**Title**: "Roofing Software ROI Calculator: Is Your CRM Worth the Cost?"
**Meta Description**: "Calculate the true cost of your roofing software. Factor in user fees, add-ons, and time savings to find your real ROI."

**Content Outline**:
- Hidden costs in roofing software
- Time savings calculation methods
- Interactive ROI calculator
- Case studies with real numbers
- Decision criteria for switching

## Technical Implementation Requirements

### Core Pages Setup
```typescript
// app/page.tsx - Homepage
export default function HomePage() {
  return (
    <>
      <HeroSection />
      <ProblemSection />
      <SolutionSection />
      <SocialProofSection />
      <PricingSection />
      <CTASection />
    </>
  )
}

// app/features/page.tsx - Features
// app/pricing/page.tsx - Pricing  
// app/about/page.tsx - About
// app/contact/page.tsx - Contact
// app/blog/page.tsx - Blog listing
```

### Key Components Needed
```typescript
// components/ui/ (shadcn/ui)
- Button, Card, Input, Textarea
- Dialog, Sheet, Tabs
- Badge, Avatar

// components/marketing/
- HeroSection, FeatureCard, TestimonialCard  
- PricingTable, ComparisonTable
- ContactForm, DemoBooking
- BlogCard, NewsletterSignup

// components/animated/
- CounterAnimation, FadeInSection
- SlideUpReveal, ImageComparison
```

### Animation Requirements
Use Framer Motion for:
- **Hero animations**: Split-screen photo→PDF transition
- **Feature reveals**: Cards slide up on scroll
- **Number counters**: Pricing savings animations  
- **Hover effects**: Button interactions, card elevations
- **Page transitions**: Smooth routing between pages

### Mobile Optimization
- **Touch-friendly**: Large buttons, adequate spacing
- **Performance**: Optimized images, lazy loading
- **Readability**: Appropriate font sizes, contrast
- **Navigation**: Collapsible mobile menu

### SEO Requirements
```typescript
// app/layout.tsx
export const metadata: Metadata = {
  title: 'RoofScope AI - AI-Powered Roofing Software',
  description: 'Transform drone photos into insurance claims in minutes. Save 80% vs AccuLynx with AI damage detection and automated estimates.',
  keywords: 'roofing software, AccuLynx alternative, AI roofing, roof estimates'
}

// Individual page metadata
// Structured data for local business
// Open Graph tags for social sharing
```

### Call-to-Action Strategy
**Primary CTA**: "Start 14-Day Free Trial"
**Secondary CTA**: "Watch Demo"  
**Tertiary CTA**: "Talk to Expert"

Place CTAs:
- Above fold (hero section)
- After each major section
- Floating button on mobile
- Exit-intent popup

### Lead Generation
- **Email capture**: Newsletter, downloadable guides
- **Demo requests**: Calendar booking integration
- **Free trial signups**: No credit card required
- **Contact forms**: Sales inquiry routing

### Analytics Setup
- **Google Analytics 4**: Conversion tracking
- **Hotjar**: User behavior analysis
- **Conversion tracking**: Trial signups, demo requests
- **A/B testing**: Headlines, CTAs, pricing display

## Development Checklist

### ✅ Setup & Configuration
- [ ] Next.js 14 project with TypeScript
- [ ] Tailwind CSS + shadcn/ui installation
- [ ] Framer Motion setup
- [ ] ESLint + Prettier configuration

### ✅ Core Pages
- [ ] Homepage with all sections
- [ ] Features page with detailed breakdowns
- [ ] Pricing page with ROI calculator
- [ ] About page with team info
- [ ] Contact page with forms

### ✅ Blog Implementation
- [ ] Blog listing page
- [ ] 5 SEO-optimized articles
- [ ] Blog post template
- [ ] Category/tag system

### ✅ Components & Animations
- [ ] Reusable UI components
- [ ] Marketing-specific components
- [ ] Framer Motion animations
- [ ] Mobile-responsive design

### ✅ SEO & Performance
- [ ] Metadata optimization
- [ ] Image optimization
- [ ] Core Web Vitals optimization
- [ ] Structured data markup

### ✅ Lead Generation
- [ ] Contact forms
- [ ] Demo booking system
- [ ] Email newsletter signup
- [ ] Free trial flow

This comprehensive build will create a high-converting marketing site that effectively communicates RoofScope AI's value proposition and drives contractor signups.