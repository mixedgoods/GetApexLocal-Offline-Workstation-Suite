#!/usr/bin/env python3
"""
getapexlocal CLI
Official command-line companion for GetApexLocal.com offline workstation tools.

Subcommands:
  getapexlocal check-csv <path>      Quick offline CSV deduplication and row analysis
  getapexlocal scan-pixels <domain>   Audit website marketing pixels and tracking tags
  getapexlocal hash-video <path>     Compute local SHA-256 and MD5 media checksums
  getapexlocal tools                 List all 6 offline desktop workstation tools
"""

import sys
import os
import csv
import hashlib
import argparse
import urllib.request
import urllib.error
import re

TOOLS_DIRECTORY = [
    {
        "name": "CutFlow Pro",
        "tag": "Video Dead-Air Trimmer",
        "price": "$49 Lifetime",
        "url": "https://getapexlocal.com/cutflow-pro",
        "description": "GPU-accelerated offline silence remover. Exports native XML/EDL for Premiere & Resolve."
    },
    {
        "name": "ClipBounty Studio",
        "tag": "Offline Viral Clipper",
        "price": "$49 Lifetime",
        "url": "https://getapexlocal.com/clipbounty-studio",
        "description": "AI hook detection, auto-captions, and 9:16 vertical split-screen maker 100% locally."
    },
    {
        "name": "PalletProfit Pro",
        "tag": "Liquidation Manifest Scorer",
        "price": "$39 Lifetime",
        "url": "https://getapexlocal.com/palletprofit-pro",
        "description": "Instant 50,000-row manifest analyzer. Calculates condition recovery and max-safe bids."
    },
    {
        "name": "ShowBuilder Pro",
        "tag": "Live Auction Stream Prep",
        "price": "$49 Lifetime",
        "url": "https://getapexlocal.com/showbuilder-pro",
        "description": "Automated SKU generation, thermal barcode printing, and Whatnot/eBay Live CSV exporter."
    },
    {
        "name": "AgencyPixel Hunter Pro",
        "tag": "Client Tracking Audit Scanner",
        "price": "$59 Lifetime",
        "url": "https://getapexlocal.com/agencypixel-hunter-pro",
        "description": "Bulk domain auditor for Meta Pixel, GA4, CAPI, TikTok Pixel, and Klaviyo tag leaks."
    },
    {
        "name": "DataScrubber Pro",
        "tag": "Massive Offline CSV Cleaner",
        "price": "$39 Lifetime",
        "url": "https://getapexlocal.com/datascrubber-pro",
        "description": "Deduplicate and clean 2M+ lead rows with zero cloud upload risk in under 5 seconds."
    }
]

def print_banner():
    banner = """
======================================================================
  GetApexLocal CLI - High-Performance Offline Workstation Companion
  Official Website : https://getapexlocal.com
  Gumroad Store    : https://apexlocallabs.gumroad.com
  Payhip Store     : https://payhip.com/getapexlocal
  Whop Marketplace : https://whop.com/apexlocallabs
======================================================================
"""
    print(banner)

def cmd_tools(args):
    print_banner()
    print("APEX LOCAL WORKSTATION TOOLS (100% Offline Lifetime Licenses):\n")
    for t in TOOLS_DIRECTORY:
        print(f"[*] {t['name']:<24} | {t['price']:<14} | {t['tag']}")
        print(f"    Description : {t['description']}")
        print(f"    Product URL : {t['url']}")
        print()
    print("-" * 70)
    print("Bundle Offer: Complete 6-Tool Suite ($179 Lifetime) at https://getapexlocal.com\n")

def cmd_check_csv(args):
    filepath = args.file
    if not os.path.exists(filepath):
        print(f"[!] Error: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)

    print_banner()
    print(f"[*] Analyzing CSV file: {filepath}")
    file_size_mb = os.path.getsize(filepath) / (1024 * 1024)
    print(f"[*] File Size: {file_size_mb:.2f} MB\n")

    total_rows = 0
    header = []
    seen_rows = set()
    duplicate_count = 0
    empty_cells = 0

    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            reader = csv.reader(f)
            try:
                header = next(reader)
            except StopIteration:
                print("[!] Empty CSV file.")
                return

            for row in reader:
                total_rows += 1
                row_tuple = tuple(row)
                if row_tuple in seen_rows:
                    duplicate_count += 1
                else:
                    seen_rows.add(row_tuple)

                for cell in row:
                    if not cell.strip():
                        empty_cells += 1

    except Exception as e:
        print(f"[!] Error reading CSV: {e}", file=sys.stderr)
        sys.exit(1)

    dup_pct = (duplicate_count / total_rows * 100) if total_rows > 0 else 0

    print("CSV ANALYSIS RESULTS:")
    print(f"  - Total Columns     : {len(header)}")
    print(f"  - Column Names      : {', '.join(header[:8])}{'...' if len(header) > 8 else ''}")
    print(f"  - Total Rows        : {total_rows:,}")
    print(f"  - Unique Rows       : {len(seen_rows):,}")
    print(f"  - Duplicate Rows    : {duplicate_count:,} ({dup_pct:.1f}%)")
    print(f"  - Blank Data Cells  : {empty_cells:,}")
    print("-" * 70)
    if dup_pct > 10:
        print(f"[!] WARNING: {dup_pct:.1f}% duplicate rate will burn verification credits and sender domains.")
        print("    Clean and deduplicate multi-million row CSVs offline with DataScrubber Pro:")
        print("    https://getapexlocal.com/datascrubber-pro")
    else:
        print("[+] List hygiene score: ACCEPTABLE. Ready for verification.")
    print()

def cmd_scan_pixels(args):
    domain = args.domain.strip().lower()
    if not domain.startswith("http://") and not domain.startswith("https://"):
        target_url = "https://" + domain
    else:
        target_url = domain

    print_banner()
    print(f"[*] Scanning marketing tracking pixels on: {target_url} ...\n")

    req = urllib.request.Request(
        target_url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    )

    try:
        with urllib.request.urlopen(req, timeout=12) as response:
            html = response.read().decode("utf-8", errors="replace")
    except Exception as e:
        print(f"[!] Connection failed: {e}", file=sys.stderr)
        sys.exit(1)

    signatures = {
        "Meta Pixel (Facebook)": [r"connect\.facebook\.net", r"fbevents\.js", r"fbq\("],
        "Google Tag / GA4": [r"googletagmanager\.com/gtag", r"gtag\('config'", r"google-analytics\.com"],
        "Google Tag Manager (GTM)": [r"googletagmanager\.com/gtm\.js", r"GTM-[A-Z0-9]+"],
        "TikTok Pixel": [r"analytics\.tiktok\.com", r"ttq\.load", r"ttq\.page"],
        "Klaviyo Marketing": [r"static\.klaviyo\.com", r"_learnq\.push"],
        "Shopify Platform": [r"cdn\.shopify\.com", r"Shopify\.shop"],
        "WordPress Engine": [r"wp-content", r"wp-includes"]
    }

    detected = {}
    for tech, patterns in signatures.items():
        found = False
        for p in patterns:
            if re.search(p, html, re.IGNORECASE):
                found = True
                break
        detected[tech] = found

    print("DETECTED TRACKING & PLATFORM SIGNALS:")
    for tech, present in detected.items():
        status = "[+] DETECTED" if present else "[-] NOT FOUND"
        print(f"  {status:<18} : {tech}")

    print("-" * 70)
    if not detected.get("Meta Pixel (Facebook)"):
        print("[!] Client Opportunity: Target website is missing Meta Pixel tracking!")
        print("    Audit 1,000 domains automatically with AgencyPixel Hunter Pro:")
        print("    https://getapexlocal.com/agencypixel-hunter-pro")
    else:
        print("[+] Meta tracking active. Audit server-side CAPI signals for attribution leakage.")
    print()

def cmd_hash_video(args):
    filepath = args.file
    if not os.path.exists(filepath):
        print(f"[!] Error: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)

    print_banner()
    print(f"[*] Hashing media file: {filepath}")
    size_mb = os.path.getsize(filepath) / (1024 * 1024)
    print(f"[*] File Size: {size_mb:.2f} MB")

    sha256 = hashlib.sha256()
    md5 = hashlib.md5()

    with open(filepath, "rb") as f:
        while chunk := f.read(1024 * 1024):
            sha256.update(chunk)
            md5.update(chunk)

    print("\nMEDIA CHECKSUM RESULTS:")
    print(f"  - SHA-256 : {sha256.hexdigest()}")
    print(f"  - MD5     : {md5.hexdigest()}")
    print("-" * 70)
    print("Process video clips, remove silence, and generate auto-captions offline:")
    print("  CutFlow Pro       : https://getapexlocal.com/cutflow-pro")
    print("  ClipBounty Studio : https://getapexlocal.com/clipbounty-studio\n")

def main():
    parser = argparse.ArgumentParser(
        prog="getapexlocal",
        description="GetApexLocal CLI - High-performance offline workstation companion for creators & agencies."
    )
    subparsers = parser.add_subparsers(dest="command", help="Available subcommands")

    # Command: tools
    p_tools = subparsers.add_parser("tools", help="List all 6 offline desktop workstation tools")
    p_tools.set_defaults(func=cmd_tools)

    # Command: check-csv
    p_csv = subparsers.add_parser("check-csv", help="Inspect and deduplicate a local CSV file")
    p_csv.add_argument("file", help="Path to CSV file")
    p_csv.set_defaults(func=cmd_check_csv)

    # Command: scan-pixels
    p_pix = subparsers.add_parser("scan-pixels", help="Audit website marketing pixels and tracking tags")
    p_pix.add_argument("domain", help="Domain or URL to scan (e.g. example.com)")
    p_pix.set_defaults(func=cmd_scan_pixels)

    # Command: hash-video
    p_vid = subparsers.add_parser("hash-video", help="Compute SHA-256 and MD5 media checksums")
    p_vid.add_argument("file", help="Path to video/audio media file")
    p_vid.set_defaults(func=cmd_hash_video)

    args = parser.parse_args()
    if not hasattr(args, "func"):
        cmd_tools(args)
    else:
        args.func(args)

if __name__ == "__main__":
    main()
