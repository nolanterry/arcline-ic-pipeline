# FenceCalc Lead Scraping Guide

## Overview
Target: fence contractors in the US with an email address. Goal: 1,000+ leads for Instantly campaigns.

## Method 1: Google Maps Scraper (Best — Free Tier Available)

### Using Outscraper (outscraper.com)
1. Sign up (free tier: 500 records/month)
2. Search queries to run (one per major metro):
   ```
   "fence contractor" in Houston, TX
   "fence company" in Dallas, TX
   "fence installer" in Phoenix, AZ
   "fencing contractor" in Atlanta, GA
   "fence builder" in Charlotte, NC
   "fence company" in Nashville, TN
   "fence contractor" in Denver, CO
   "fence installation" in Tampa, FL
   "fence company" in Orlando, FL
   "fence contractor" in San Antonio, TX
   "fence builder" in Austin, TX
   "fence company" in Raleigh, NC
   "fence contractor" in Indianapolis, IN
   "fence installer" in Columbus, OH
   "fence company" in Jacksonville, FL
   "fence contractor" in Oklahoma City, OK
   "fence builder" in Kansas City, MO
   "fence company" in Memphis, TN
   "fence contractor" in Louisville, KY
   "fence installer" in Birmingham, AL
   ```
3. Export to CSV — columns: business_name, email, phone, website, address, rating, reviews_count
4. Filter: remove chains (Home Depot, Lowe's), remove results without email
5. Import to Instantly

### Using GM Plus (gmplus.io) — Free Chrome Extension
1. Install Chrome extension
2. Search "fence contractor [city]" on Google Maps
3. Let it scrape results + find emails from websites
4. Export to CSV
5. Repeat for 20-30 cities

## Method 2: Yelp Directory Scraping
- Search "fence" on Yelp per city
- Most listings have website links
- Visit websites to grab email (or use Hunter.io to find emails by domain)

## Method 3: BBB (Better Business Bureau)
- bbb.org → search "fence contractor" by state
- BBB listings usually have email + phone
- Higher quality leads (BBB-accredited = legitimate business)

## Method 4: Facebook Business Pages
- Search Facebook for "fence contractor [city]"
- Many small contractors list their email on Facebook
- Good for the 1-3 person operations that are our ideal customer

## Targeting Priority (Best Markets First)

### Tier 1 — Sun Belt + Growth Markets (highest construction activity)
Texas (Houston, Dallas, San Antonio, Austin, Fort Worth)
Florida (Tampa, Orlando, Jacksonville, Miami)
Arizona (Phoenix, Tucson)
Georgia (Atlanta)
North Carolina (Charlotte, Raleigh)
Tennessee (Nashville)

### Tier 2 — Midwest + Mountain West
Colorado (Denver)
Ohio (Columbus, Cincinnati)
Indiana (Indianapolis)
Missouri (Kansas City, St. Louis)
Oklahoma (Oklahoma City, Tulsa)

### Tier 3 — Northeast + Pacific Northwest
Virginia (Virginia Beach, Richmond)
Pennsylvania (Philadelphia, Pittsburgh)
Washington (Seattle)
Oregon (Portland)

## Lead Qualification Filters

### Include (ideal customer):
- 1-20 employees (small to mid-size)
- Has a website (signals tech-savvy enough to use software)
- 4+ Google rating (active, care about reputation)
- Residential focus (our sweet spot)

### Exclude:
- Big franchises (they have enterprise deals)
- No website + no email (too far from technology adoption)
- Commercial-only (different workflow needs)
- Temporary/seasonal businesses

## CSV Format for Instantly Import

```csv
email,first_name,last_name,company_name,website,city,state,phone
john@smithfencing.com,John,Smith,Smith Fencing,smithfencing.com,Houston,TX,713-555-1234
```

If you only have company email (info@, office@), still include it — response rates are lower but volume compensates.

## Expected Yield
- 20 cities × 30-50 results per city = 600-1,000 raw leads
- ~60% will have email = 360-600 emailable leads per batch
- Run 2-3 batches across different search terms = 1,000-1,800 leads
- At 2-3% positive reply rate = 20-54 interested contractors per batch
