# RoofScope AI - Product Specification

## One-Liner
**"From drone photos to insurance claims in minutes - AI-powered roof damage assessment and estimation for roofing contractors."**

## Problem Statement
Roofing contractors are drowning in expensive, clunky software that costs $5,000/month (AccuLynx at $60-120/user/month for large teams) and delivers poor user experience. The tools are "extremely clunky" with users saying the "cost is now more than the benefit." Current CRMs "hit a wall as they start to grow" due to:

- **High costs**: $60-120/user/month + costly add-ons
- **Poor mobile experience**: Weak apps that don't work in the field
- **Manual estimation process**: Time-consuming roof measurements and damage assessment
- **Complex claim documentation**: Difficult to create insurance-ready scopes

## Solution
AI-first roofing platform that transforms drone/phone photos into complete insurance claims and estimates in minutes, not hours.

## Target User
**Primary**: Mid-market roofing contractors (10-50 employees) doing storm damage restoration
- Currently paying $2,000-6,000/month for AccuLynx/JobNimbus
- Handle 50-200 jobs per year
- Mix of insurance claims (60%) and retail work (40%)

## MVP Feature List

### 🚁 Photo Capture & Analysis
- **Mobile app** for drone/phone photo capture
- **GPS tagging** and automatic job organization
- **Quality checks** to ensure usable imagery

### 🧠 AI Damage Detection
- **Computer vision** analysis using GPT-4o Vision
- **Damage identification**: Missing shingles, hail damage, wind uplift, flashing issues
- **Severity scoring** for each damage type
- **Before/after comparison** capabilities

### 📐 Automated Roof Measurement
- **Pitch calculation** from aerial imagery
- **Square footage calculation** (accounting for pitch multipliers)
- **Edge detection** for precise measurements
- **Material takeoff** calculations

### 💰 Estimate Generation
- **Line-item breakdowns** with materials and labor
- **Regional pricing** integration ($2.50-3.50/sq ft labor baseline)
- **Waste factor** calculations
- **Permit and disposal** cost inclusion

### 📄 Insurance Claim Scope
- **Xactimate-compatible** formatting
- **Photo evidence** mapping to line items
- **Damage justification** narratives
- **Supplemental estimate** support

### 📊 Professional PDF Export
- **Branded estimates** with company logo
- **Photo annotations** showing damage locations
- **Material specifications** and quantities
- **Terms and conditions** integration

## Tech Stack
Following the proven Arcline pattern:

### Frontend
- **Next.js 14** with App Router
- **TypeScript** for type safety
- **Tailwind CSS** for styling
- **shadcn/ui** component library
- **React Query** for data fetching

### Backend
- **Next.js API routes**
- **Neon Postgres** for database
- **Prisma ORM** for database management
- **Clerk** for authentication and user management

### AI Pipeline
- **OpenAI GPT-4o Vision** for image analysis
- **Custom prompts** for damage detection
- **Image preprocessing** pipeline
- **Structured data extraction**

### Payments & Infrastructure
- **Stripe** for subscription billing
- **Vercel** for deployment
- **Cloudinary** for image storage and processing

## AI Pipeline Design

### 1. Image Preprocessing
```
Raw Photos → Size Optimization → Quality Check → Metadata Extraction
```

### 2. Damage Analysis
```
Processed Images → GPT-4o Vision → Structured JSON Response
{
  "damages": [
    {
      "type": "missing_shingles",
      "severity": "moderate",
      "location": "southwest_slope",
      "area": "12_sq_ft",
      "confidence": 0.85
    }
  ],
  "roof_measurements": {
    "total_squares": 24.5,
    "pitch": "6/12",
    "complexity": "standard"
  }
}
```

### 3. Estimate Generation
```
AI Analysis → Regional Pricing Database → Line Item Generation → PDF Rendering
```

### Sample AI Prompt
```
You are an expert roofing contractor analyzing roof photos for storm damage. 

Image: [ROOF_PHOTO]

Identify:
1. Missing, damaged, or loose shingles
2. Hail impact marks (size and density)
3. Wind damage (lifted edges, exposed nails)
4. Flashing issues around penetrations
5. Gutter and soffit damage

For each damage type, provide:
- Severity (minor/moderate/severe)
- Approximate square footage affected
- Repair vs replacement recommendation
- Insurance claim likelihood (high/medium/low)

Calculate roof measurements:
- Total square footage
- Roof pitch (estimate from angles)
- Number of roof slopes
- Complexity factors (valleys, hips, dormers)

Return structured JSON with damage inventory and measurements.
```

## Pricing Model
**$199/month per company** (unlimited users)

**Value Proposition**: Save 80% vs AccuLynx ($5,000/month → $199/month)

### Pricing Comparison:
- **AccuLynx**: $60-120/user/month (10 users = $600-1,200/month + add-ons)
- **JobNimbus**: ~$50/user/month
- **RoofScope AI**: $199/month total (unlimited users)

### ROI Calculation:
- **Time savings**: 4 hours → 30 minutes per estimate
- **Cost savings**: $3,000-4,800/month vs AccuLynx
- **Accuracy improvement**: AI reduces measurement errors by 95%

## Phase 2 Roadmap (Months 6-12)

### 🔄 CRM Integration
- **Lead management** and pipeline tracking
- **Customer communication** tools
- **Job scheduling** and crew management
- **Invoice generation** from estimates

### 📱 Advanced Mobile Features
- **Offline mode** for photos and basic editing
- **AR overlays** showing damage on live camera
- **Voice notes** for field observations

### 🤝 Insurance Integrations
- **Direct adjuster sharing** via secure links
- **Claim status tracking**
- **Supplemental estimate** workflows

### 📊 Business Intelligence
- **Profit margin** analysis by job type
- **Win rate** tracking on estimates
- **Market trend** insights

### 🔌 Third-Party Integrations
- **QuickBooks** for accounting
- **EagleView/HOVER** for satellite imagery
- **Material supplier** APIs for real-time pricing

## Success Metrics
- **Time to estimate**: <30 minutes (vs 4+ hours manual)
- **Estimate accuracy**: >95% within 10% of final cost
- **Customer acquisition cost**: <$500
- **Monthly churn rate**: <5%
- **Net revenue retention**: >110%

## Competitive Moat
1. **AI-first approach**: Faster and more accurate than manual estimation
2. **Insurance focus**: Built specifically for claim documentation
3. **Pricing advantage**: 80% cost savings vs incumbents
4. **Mobile optimization**: Actually works well on job sites
5. **Simplicity**: No months-long implementation required

## Risk Mitigation
- **Computer vision accuracy**: Continuous model training with contractor feedback
- **Regional pricing variations**: Partner with local suppliers for accurate costs
- **Insurance acceptance**: Work with adjusters to ensure scope compatibility
- **Scalability**: Cloud-native architecture handles growth