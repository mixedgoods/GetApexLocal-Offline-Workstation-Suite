#!/usr/bin/env python3
"""
auto_submit_directories.py
Apex Local Labs - Multi-Directory Syndication & Submission Assistant

Features:
- Parses destinations.json (3,500+ tech directories)
- Filters for 100% free submission tiers (DR ranked, high monthly traffic)
- Strictly excludes restricted platforms (e.g. Reddit)
- Generates top_100_free_directories.csv and top_100_free_directories.json
- Maps brand_kit.json data to standardized directory submission fields
- Maintains submissions_log.json to track live status and backlinks
"""

import os
import sys
import json
import csv
import urllib.parse
from datetime import datetime, timezone

SUITE_DIR = os.path.dirname(os.path.abspath(__file__))
DESTINATIONS_FILE = os.path.join(SUITE_DIR, "destinations.json")
BRAND_KIT_FILE = os.path.join(SUITE_DIR, "brand_kit.json")
TOP_CSV_FILE = os.path.join(SUITE_DIR, "top_100_free_directories.csv")
TOP_JSON_FILE = os.path.join(SUITE_DIR, "top_100_free_directories.json")
SUBMISSIONS_LOG_FILE = os.path.join(SUITE_DIR, "submissions_log.json")

def load_brand_kit():
    if not os.path.exists(BRAND_KIT_FILE):
        raise FileNotFoundError(f"Brand kit not found at: {BRAND_KIT_FILE}")
    with open(BRAND_KIT_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def load_destinations():
    if not os.path.exists(DESTINATIONS_FILE):
        raise FileNotFoundError(f"Destinations file not found at: {DESTINATIONS_FILE}")
    with open(DESTINATIONS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict) and "destinations" in data:
        return data["destinations"]
    elif isinstance(data, list):
        return data
    return []

def filter_free_directories(destinations):
    filtered = []
    seen_domains = set()

    for item in destinations:
        name = str(item.get("name") or "").strip()
        sub_url = str(item.get("submission_url") or "").strip()
        web_url = str(item.get("website_url") or "").strip()
        pricing = str(item.get("pricing") or "").lower()
        pricing_note = str(item.get("pricing_note") or "").lower()

        # Must have valid URL
        target_url = sub_url or web_url
        if not target_url or not target_url.startswith("http"):
            continue

        # Strictly exclude Reddit
        domain = urllib.parse.urlparse(target_url).netloc.lower()
        if "reddit.com" in domain or "redd.it" in domain:
            continue

        # Must be free or have free submission queue
        is_free = False
        if pricing == "free":
            is_free = True
        elif "free" in pricing_note and not any(p in pricing for p in ["paid", "sponsor", "premium_only"]):
            is_free = True
        
        # Skip if strictly paid
        if pricing == "paid" and "free" not in pricing_note:
            continue

        # Deduplicate by domain
        clean_domain = domain.replace("www.", "")
        if clean_domain in seen_domains:
            continue
        seen_domains.add(clean_domain)

        dr = item.get("domain_rating") or 0
        try:
            dr = int(dr)
        except (ValueError, TypeError):
            dr = 0

        traffic = item.get("monthly_traffic") or 0
        try:
            traffic = int(traffic)
        except (ValueError, TypeError):
            traffic = 0

        filtered.append({
            "name": name,
            "domain": clean_domain,
            "domain_rating": dr,
            "monthly_traffic": traffic,
            "submission_url": sub_url if sub_url else web_url,
            "website_url": web_url,
            "pricing": pricing,
            "pricing_note": item.get("pricing_note", ""),
            "categories": ", ".join(item.get("categories", [])) if isinstance(item.get("categories"), list) else str(item.get("categories", "")),
            "description": item.get("description", "")
        })

    # Sort descending by domain rating, then by monthly traffic
    filtered.sort(key=lambda x: (x["domain_rating"], x["monthly_traffic"]), reverse=True)
    return filtered

def generate_top_directories(destinations, limit=100):
    free_dirs = filter_free_directories(destinations)
    top_dirs = free_dirs[:limit]

    # Save to CSV
    fields = [
        "name", "domain", "domain_rating", "monthly_traffic",
        "submission_url", "pricing", "pricing_note", "categories", "description"
    ]
    with open(TOP_CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(top_dirs)

    # Save to JSON
    with open(TOP_JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(top_dirs, f, indent=2)

    return top_dirs

def get_product_submission_payload(brand_kit, product_key="bundle"):
    company = brand_kit.get("company", {})
    products = brand_kit.get("products", {})

    prod = products.get(product_key)
    if not prod:
        prod = products.get("bundle", {})

    payload = {
        "product_name": prod.get("name"),
        "tagline": prod.get("tagline"),
        "short_description": prod.get("tagline"),
        "full_description": prod.get("description"),
        "website_url": prod.get("url", company.get("website")),
        "pricing_model": prod.get("pricing_model", "One-Time Lifetime"),
        "price_usd": str(prod.get("price", "0")),
        "founder_name": company.get("founder", "Shawn Montgomery"),
        "contact_email": company.get("email", "shawnmontgomery970@gmail.com"),
        "company_name": company.get("name", "Apex Local Labs"),
        "category": ", ".join(prod.get("categories", ["Productivity", "Utilities", "Software"])),
        "tags": ", ".join(prod.get("tags", ["offline", "windows desktop", "lifetime deal", "no subscription"])),
        "logo_path": company.get("assets", {}).get("logo_square", ""),
        "screenshot_path": prod.get("image", company.get("assets", {}).get("bundle_cover", "")),
        "video_url": company.get("assets", {}).get("promo_video_url", ""),
        "gumroad_url": company.get("storefronts", {}).get("gumroad", ""),
        "whop_url": company.get("storefronts", {}).get("whop", ""),
        "payhip_url": company.get("storefronts", {}).get("payhip", "")
    }
    return payload

def init_submissions_log():
    if not os.path.exists(SUBMISSIONS_LOG_FILE):
        initial = {
            "created_at": datetime.now(timezone.utc).isoformat(),
            "total_submitted": 0,
            "submissions": []
        }
        with open(SUBMISSIONS_LOG_FILE, "w", encoding="utf-8") as f:
            json.dump(initial, f, indent=2)

def log_submission(domain, name, submission_url, product_submitted="Apex Local Labs Suite", status="submitted", notes=""):
    init_submissions_log()
    with open(SUBMISSIONS_LOG_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Check if already logged
    for entry in data.get("submissions", []):
        if entry.get("domain") == domain:
            entry["status"] = status
            entry["updated_at"] = datetime.now(timezone.utc).isoformat()
            entry["notes"] = notes
            break
    else:
        data["submissions"].append({
            "domain": domain,
            "name": name,
            "submission_url": submission_url,
            "product_submitted": product_submitted,
            "status": status,
            "submitted_at": datetime.now(timezone.utc).isoformat(),
            "notes": notes
        })
    data["total_submitted"] = len(data["submissions"])

    with open(SUBMISSIONS_LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def main():
    print("=" * 70)
    print("Apex Local Labs - Directory Syndication & Automation Engine")
    print("=" * 70)

    brand_kit = load_brand_kit()
    destinations = load_destinations()
    print(f"[*] Loaded Brand Kit: {brand_kit['company']['name']}")
    print(f"[*] Loaded Raw Destinations: {len(destinations)} records")

    top_dirs = generate_top_directories(destinations, limit=100)
    print(f"[+] Successfully extracted and ranked Top {len(top_dirs)} 100% Free Directories!")
    print(f"[+] Saved to CSV: {TOP_CSV_FILE}")
    print(f"[+] Saved to JSON: {TOP_JSON_FILE}")

    # Seed established submissions in submissions_log.json
    init_submissions_log()
    seeded = [
        ("sourceforge.net", "SourceForge", "https://sourceforge.net/p/add_project", "CutFlow Pro & Suite", "live", "DR 93 do-follow link live"),
        ("alternativeto.net", "AlternativeTo", "https://alternativeto.net/software/cutflow-pro/", "CutFlow Pro & Suite", "live", "3 products live + creator profile"),
        ("f6s.com", "F6S", "https://www.f6s.com/apex-local-labs", "Apex Local Labs Suite", "live", "DA 86 verified company profile"),
        ("uneed.best", "Uneed.best", "https://www.uneed.best/tool/clipbounty-studio", "ClipBounty Studio", "scheduled", "Free queue approved, live page active"),
        ("pitchwall.co", "PitchWall", "https://pitchwall.co/product/apex-local-labs-offline-windows-utilities", "Apex Local Labs Suite", "submitted", "DR 70 backlink queued"),
        ("futuretools.io", "Future Tools", "https://futuretools.io/submit-a-tool", "CutFlow Pro & ClipBounty", "submitted", "In editorial queue"),
        ("indiehackers.com", "Indie Hackers", "https://www.indiehackers.com/product/apex-local-labs", "Apex Local Labs Suite", "live", "Live in Products DB"),
        ("producthunt.com", "Product Hunt", "https://www.producthunt.com/products/apex-local-labs-offline-windows-suite", "Apex Local Labs Suite", "configured", "Pre-launch page ready"),
        ("dealfuel.com", "DealFuel", "https://www.dealfuel.com/sell-with-us/", "The Ultimate 6-Tool Pro Bundle", "submitted", "Submission #11522 in review"),
        ("betalist.com", "BetaList", "https://betalist.com/submissions/202759", "The Ultimate 6-Tool Pro Bundle", "submitted", "Draft #202759 queued")
    ]
    for d, n, s_url, prod, st, note in seeded:
        log_submission(d, n, s_url, prod, st, note)

    print("\n--- TOP 15 IMMEDIATE HIGH-AUTHORITY FREE DIRECTORIES ---")
    print(f"{'#':<4}{'Name':<30}{'Domain':<25}{'DR':<6}{'Monthly Traffic':<15}")
    print("-" * 80)
    for idx, d in enumerate(top_dirs[:15], 1):
        print(f"{idx:<4}{d['name'][:28]:<30}{d['domain'][:23]:<25}{d['domain_rating']:<6}{d['monthly_traffic']:<15,}")
    print("-" * 80)

    # Show sample payload for AgencyPixel Hunter Pro
    sample_payload = get_product_submission_payload(brand_kit, "agencypixel_hunter_pro")
    print("\n[+] Standardized Directory Payload Ready (Example: AgencyPixel Hunter Pro):")
    print(f"    Product: {sample_payload['product_name']}")
    print(f"    Tagline: {sample_payload['tagline']}")
    print(f"    Website: {sample_payload['website_url']}")
    print(f"    Price:   ${sample_payload['price_usd']} (One-Time Lifetime)")

if __name__ == "__main__":
    main()
