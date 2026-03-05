#!/usr/bin/env python3
"""
FenceCalc Lead Scraper — Google Maps API (Places)
Pulls fence contractor businesses with email, phone, website from Google Maps.

Usage:
  1. Set GOOGLE_MAPS_API_KEY env var (needs Places API enabled)
  2. python3 scrape-leads.py
  3. Output: leads.csv (ready for Instantly import)

Alternative (no API key): Use Outscraper.com free tier (500/month) or GM Plus Chrome extension.
"""

import csv
import json
import os
import sys
import time
import urllib.request
import urllib.parse
import re

API_KEY = os.environ.get("GOOGLE_MAPS_API_KEY", "")

# Top 30 US metros for fence contractors
SEARCH_QUERIES = [
    ("fence contractor", "Houston, TX"),
    ("fence company", "Dallas, TX"),
    ("fence installer", "San Antonio, TX"),
    ("fence contractor", "Austin, TX"),
    ("fence company", "Phoenix, AZ"),
    ("fence contractor", "Atlanta, GA"),
    ("fence company", "Tampa, FL"),
    ("fence installer", "Orlando, FL"),
    ("fence contractor", "Jacksonville, FL"),
    ("fence company", "Miami, FL"),
    ("fence contractor", "Charlotte, NC"),
    ("fence company", "Raleigh, NC"),
    ("fence contractor", "Nashville, TN"),
    ("fence company", "Denver, CO"),
    ("fence installer", "Columbus, OH"),
    ("fence contractor", "Indianapolis, IN"),
    ("fence company", "Kansas City, MO"),
    ("fence contractor", "Oklahoma City, OK"),
    ("fence company", "Louisville, KY"),
    ("fence installer", "Memphis, TN"),
    ("fence contractor", "Birmingham, AL"),
    ("fence company", "Las Vegas, NV"),
    ("fence contractor", "Salt Lake City, UT"),
    ("fence company", "Richmond, VA"),
    ("fence installer", "Boise, ID"),
    ("fence contractor", "Albuquerque, NM"),
    ("fence company", "Tucson, AZ"),
    ("fence contractor", "Fort Worth, TX"),
    ("fence company", "Cincinnati, OH"),
    ("fence installer", "St. Louis, MO"),
]


def search_places(query: str, location: str) -> list:
    """Search Google Maps Places API for businesses."""
    text_query = f"{query} in {location}"
    url = f"https://maps.googleapis.com/maps/api/place/textsearch/json?query={urllib.parse.quote(text_query)}&key={API_KEY}"

    results = []
    while url:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read())

        for place in data.get("results", []):
            results.append({
                "place_id": place.get("place_id"),
                "name": place.get("name"),
                "address": place.get("formatted_address"),
                "rating": place.get("rating"),
                "reviews": place.get("user_ratings_total"),
            })

        # Handle pagination
        next_token = data.get("next_page_token")
        if next_token:
            time.sleep(2)  # Required delay for next_page_token
            url = f"https://maps.googleapis.com/maps/api/place/textsearch/json?pagetoken={next_token}&key={API_KEY}"
        else:
            url = None

    return results


def get_place_details(place_id: str) -> dict:
    """Get email, phone, website from Place Details API."""
    fields = "name,formatted_phone_number,website,formatted_address"
    url = f"https://maps.googleapis.com/maps/api/place/details/json?place_id={place_id}&fields={fields}&key={API_KEY}"

    req = urllib.request.Request(url)
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read())

    result = data.get("result", {})
    return {
        "phone": result.get("formatted_phone_number", ""),
        "website": result.get("website", ""),
    }


def extract_email_from_website(website: str) -> str:
    """Try to find an email address on the business website."""
    if not website:
        return ""
    try:
        req = urllib.request.Request(website, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', html)
        # Filter out common non-business emails
        filtered = [e for e in emails if not any(x in e.lower() for x in [
            "example.com", "sentry", "wordpress", "wixpress", "googleapis",
            "schema.org", "w3.org", "godaddy", "squarespace", "support@"
        ])]
        return filtered[0] if filtered else ""
    except Exception:
        return ""


def main():
    if not API_KEY:
        print("=" * 60)
        print("NO API KEY — Manual scraping instructions:")
        print("=" * 60)
        print()
        print("Option 1: Outscraper.com (easiest)")
        print("  1. Go to outscraper.com, sign up (free: 500 records)")
        print("  2. Enter search: 'fence contractor' in [city, state]")
        print("  3. Run for each city below")
        print("  4. Download CSV, combine, import to Instantly")
        print()
        print("Option 2: GM Plus Chrome Extension (free, unlimited)")
        print("  1. Install: gmplus.io")
        print("  2. Open Google Maps, search 'fence contractor [city]'")
        print("  3. Click GM Plus icon → extract → export CSV")
        print("  4. Repeat per city")
        print()
        print("Cities to search (priority order):")
        for i, (query, location) in enumerate(SEARCH_QUERIES, 1):
            print(f"  {i}. \"{query}\" in {location}")
        print()
        print("To use this script with Google Maps API:")
        print("  export GOOGLE_MAPS_API_KEY=your_key_here")
        print("  python3 scrape-leads.py")
        return

    all_leads = []
    seen_ids = set()

    for query, location in SEARCH_QUERIES:
        print(f"Searching: {query} in {location}...")
        places = search_places(query, location)
        print(f"  Found {len(places)} results")

        for place in places:
            if place["place_id"] in seen_ids:
                continue
            seen_ids.add(place["place_id"])

            details = get_place_details(place["place_id"])
            time.sleep(0.2)  # Rate limiting

            email = extract_email_from_website(details["website"])
            time.sleep(0.5)  # Be polite to websites

            lead = {
                "company_name": place["name"],
                "email": email,
                "phone": details["phone"],
                "website": details["website"],
                "address": place["address"],
                "city": location.split(",")[0].strip(),
                "state": location.split(",")[1].strip() if "," in location else "",
                "rating": place["rating"] or "",
                "reviews": place["reviews"] or "",
            }
            all_leads.append(lead)

            if email:
                print(f"  ✓ {place['name']} — {email}")
            else:
                print(f"  ✗ {place['name']} — no email found")

        time.sleep(1)

    # Write CSV
    output_file = "leads.csv"
    with_email = [l for l in all_leads if l["email"]]
    without_email = [l for l in all_leads if not l["email"]]

    with open(output_file, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "email", "first_name", "last_name", "company_name",
            "website", "city", "state", "phone"
        ])
        writer.writeheader()
        for lead in with_email:
            # Try to extract first name from email
            local = lead["email"].split("@")[0]
            first_name = local.split(".")[0].capitalize() if "." in local else ""
            last_name = local.split(".")[-1].capitalize() if "." in local and len(local.split(".")) > 1 else ""

            writer.writerow({
                "email": lead["email"],
                "first_name": first_name,
                "last_name": last_name,
                "company_name": lead["company_name"],
                "website": lead["website"],
                "city": lead["city"],
                "state": lead["state"],
                "phone": lead["phone"],
            })

    print(f"\n{'=' * 60}")
    print(f"Done! {len(with_email)} leads with email → {output_file}")
    print(f"{len(without_email)} leads without email (skipped)")
    print(f"Total businesses found: {len(all_leads)}")


if __name__ == "__main__":
    main()
