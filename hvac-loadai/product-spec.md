# HVAC LoadAI - Product Specification

## One-Liner
AI-powered Manual J load calculation and equipment sizing tool that turns addresses or photos into professional HVAC proposals in minutes.

## Problem
HVAC contractors describe Wrightsoft as "fisher price contractor grade software" that "hasn't changed since 1981" and is "written in FORTRAN." Many contractors skip legally required Manual J calculations because existing tools are too hard. Real user feedback:
- "I am a technical person but fuck Wrightsoft"
- "Too many very annoying flaws that seem to never get fixed"
- "I built my own app" because nothing good exists
- "Price has doubled and all they want to do is sell a subscription"
- Many still use "pencil and paper"

## Solution
Enter address OR take photos of the home → AI pulls building data (square footage, insulation, windows, climate zone from public records + photos) → auto-calculates Manual J heating/cooling load → recommends equipment sizing → generates professional proposal with energy savings projections.

## Target User
**Primary:** Residential HVAC contractors (118,433 businesses in US)
- Small to mid-size contractors (1-50 employees)
- Struggling with time-consuming Manual J requirements
- Losing deals due to slow proposal turnaround
- Paying $1,000+ annually for outdated software

**Secondary:** HVAC supply houses and manufacturers seeking to enable their contractor customers

## MVP Feature List

### Core Features
1. **Address-Based Load Calculation**
   - Enter residential address
   - AI pulls climate zone, weather data (ASHRAE standards)
   - Automated building data extraction from public records
   - Manual J 8th Edition compliant calculations

2. **Photo Analysis Pipeline**
   - Upload home photos (exterior, mechanical room, ductwork)
   - AI extracts building envelope data (windows, insulation, construction type)
   - Roof type, orientation, and shading analysis
   - Existing equipment identification and sizing

3. **Automated Manual J Calculation**
   - Room-by-room heat loss/gain calculations
   - Building envelope analysis (R-values, air leakage)
   - Solar heat gain by orientation
   - ACCA Manual J 8th Edition compliance
   - Generate official ACCA-approved reports

4. **Equipment Recommendation Engine**
   - AHRI-rated equipment database
   - Proper sizing based on Manual J results
   - Multiple efficiency tier options (good/better/best)
   - Integration with major manufacturer catalogs

5. **Professional Proposal Generation**
   - Branded PDF proposals with contractor logos
   - Equipment specifications and installation details
   - Energy savings projections and utility rebates
   - Multi-tier pricing (basic/premium/luxury systems)
   - Clear inclusions/exclusions

### Supporting Features
- Integration with local permit requirements
- Utility rebate program database
- Basic duct sizing calculations (Manual D)
- Mobile-responsive design for field use

## Tech Stack

### Core Architecture (Arcline Pattern)
- **Frontend:** React/Next.js with TypeScript
- **Backend:** Node.js/Express API server
- **Database:** PostgreSQL for project data, Redis for caching
- **Authentication:** JWT + role-based access control
- **Deployment:** Docker containers on AWS/GCP

### AI Pipeline Components
1. **Address Intelligence**
   - Google Maps API for property data
   - Building permits API integration
   - Climate zone lookup (ASHRAE database)
   - Property characteristics extraction

2. **Computer Vision Stack**
   - OpenAI GPT-4V for photo analysis
   - Custom ML models for building envelope detection
   - Roof type and orientation classification
   - Equipment identification and specification reading

3. **Load Calculation Engine**
   - Manual J 8th Edition algorithm implementation
   - Climate data APIs (NOAA, ASHRAE)
   - Building envelope thermal modeling
   - Room-by-room load aggregation

4. **Equipment Database**
   - AHRI equipment ratings integration
   - Manufacturer product catalogs (Carrier, Trane, Rheem, etc.)
   - Real-time pricing feeds from distributors
   - Performance and efficiency calculations

### External APIs & Data Sources
- **Climate Data:** ASHRAE design conditions, NOAA weather data
- **Building Data:** County assessor records, permit databases
- **Equipment Data:** AHRI ratings, manufacturer specifications
- **Utility Rebates:** DSIRE database, local utility APIs
- **Mapping:** Google Maps, satellite imagery for roof analysis

## AI Pipeline Design

### Input Stage
```
Address Input → Property Data Extraction
↓
Photo Upload → Building Envelope Analysis
↓
Manual Overrides → Data Validation
```

### Processing Stage
```
Climate Zone Lookup → Design Conditions
↓
Building Characteristics → Thermal Properties
↓
Manual J Algorithm → Room-by-Room Loads
↓
Equipment Matching → Sizing & Selection
```

### Output Stage
```
Load Summary → Manual J Report
↓
Equipment Options → Pricing Matrix
↓
Proposal Generation → Professional PDF
```

### Workflow Example
1. **Input:** "123 Main St, Denver, CO 80202"
2. **AI Processing:**
   - Climate zone: 5B (cold, dry)
   - Design temps: 5°F heating, 91°F cooling
   - Property: 2,400 sq ft, 2-story, built 2015
   - Extract window count, insulation levels from photos
3. **Manual J Calculation:**
   - Room-by-room analysis
   - Total heating load: 65,000 BTU/hr
   - Total cooling load: 3.2 tons
4. **Equipment Recommendation:**
   - 3-ton heat pump with backup
   - Multiple efficiency options (14 SEER vs 18 SEER vs 20+ SEER)
5. **Proposal Output:**
   - Professional PDF with energy savings
   - Installation timeline and warranty details

## Pricing
- **Monthly Subscription:** $149/month
- **Report Credits:** 50 projects included, $5/additional project
- **Annual Discount:** $1,490/year (2 months free)

**Competitive Positioning:**
- AutoHVAC: $47/mo (basic AI)
- CoolCalc: $100/mo (traditional)
- Elite Software: $233/mo (complex)
- Wrightsoft: $200+/mo (legacy)

## Phase 2 Roadmap

### Q2 2026 - Enhanced Features
- Manual D duct design automation
- Advanced energy modeling
- Integration with major CRM systems (ServiceTitan, Housecall Pro)
- Mobile app for field data collection

### Q3 2026 - Enterprise Features
- Multi-user team accounts
- Custom branding and templates
- API access for integration partners
- Advanced reporting and analytics

### Q4 2026 - Market Expansion
- Commercial Manual N calculations
- Heat pump sizing for electrification projects
- Integration with BIM and construction software
- White-label solutions for manufacturers

### 2027 - Platform Evolution
- Real-time utility rate optimization
- IoT integration for existing equipment monitoring
- Predictive maintenance recommendations
- Carbon footprint and sustainability reporting

## Success Metrics
- **Product:** 95% Manual J accuracy vs manual calculations
- **Adoption:** 1,000 paying contractors by end of Year 1
- **Revenue:** $1.8M ARR by Year 1 ($149 × 1,000 contractors)
- **Efficiency:** 10x faster than traditional Manual J process (1 hour → 6 minutes)
- **Quality:** 99.5% ACCA compliance on generated reports