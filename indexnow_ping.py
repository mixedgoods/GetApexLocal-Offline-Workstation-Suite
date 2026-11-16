#!/usr/bin/env python3
"""
indexnow_ping.py
Apex Local Labs - Instant Search Engine Crawl Submission

Submits all URLs from sitemap.xml to the IndexNow API (Bing, Yandex, Seznam, Naver)
for immediate indexing (crawled in under 24 hours vs waiting weeks).

Usage:
    python indexnow_ping.py --dry-run   # Preview batch payload and verification key
    python indexnow_ping.py             # Live batch submission to IndexNow API
"""

import os
import sys
import json
import argparse
import xml.etree.ElementTree as ET
import urllib.request
import urllib.error

SUITE_DIR = os.path.dirname(os.path.abspath(__file__))
SITEMAP_FILE = os.path.join(SUITE_DIR, "sitemap.xml")
INDEXNOW_KEY = "apexlocal2026indexnow"
KEY_FILE = os.path.join(SUITE_DIR, f"{INDEXNOW_KEY}.txt")
HOST = "getapexlocal.com"
INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"

def ensure_key_file():
    """Generates the local key verification text file."""
    with open(KEY_FILE, "w", encoding="utf-8") as f:
        f.write(INDEXNOW_KEY + "\n")
    return KEY_FILE

def parse_urls_from_sitemap():
    """Extracts all <loc> URLs from sitemap.xml."""
    if not os.path.exists(SITEMAP_FILE):
        raise FileNotFoundError(f"Sitemap file not found at: {SITEMAP_FILE}")

    tree = ET.parse(SITEMAP_FILE)
    root = tree.getroot()
    urls = []
    
    # Handle both namespaced and non-namespaced XML
    for url_tag in root.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc"):
        if url_tag.text:
            urls.append(url_tag.text.strip())
            
    if not urls:
        for url_tag in root.findall(".//loc"):
            if url_tag.text:
                urls.append(url_tag.text.strip())
                
    return urls

def ping_indexnow(urls, dry_run=False):
    key_file = ensure_key_file()
    key_location = f"https://{HOST}/{INDEXNOW_KEY}.txt"

    payload = {
        "host": HOST,
        "key": INDEXNOW_KEY,
        "keyLocation": key_location,
        "urlList": urls
    }

    print("=" * 70)
    print("Apex Local Labs - IndexNow Instant Search Engine Indexing Engine")
    print("=" * 70)
    print(f"[*] Target Host:       {HOST}")
    print(f"[*] IndexNow Key:      {INDEXNOW_KEY}")
    print(f"[*] Key File Created:  {key_file}")
    print(f"[*] Key Verification:  {key_location}")
    print(f"[*] Total URLs queued: {len(urls)}")
    print(f"[*] Endpoint:          {INDEXNOW_ENDPOINT}")

    if dry_run:
        print("\n[DRY RUN MODE ENABLED] - No HTTP POST request will be transmitted.")
        print("[+] First 5 queued URLs:")
        for u in urls[:5]:
            print(f"    - {u}")
        print(f"[+] ... and {len(urls) - 5} more URLs.")
        print("[+] Payload is syntactically valid and ready for live submission.")
        return True

    print("\n[*] Sending HTTP POST batch request to IndexNow API...")
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        INDEXNOW_ENDPOINT,
        data=data,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            status_code = resp.getcode()
            print(f"[+] IndexNow Response Code: {status_code}")
            if status_code in (200, 202):
                print("[+] SUCCESS! All URLs submitted to Bing & IndexNow search engine cluster.")
                print("[+] Search engine crawlers notified to index pages within 24 hours.")
                return True
            else:
                print(f"[!] Received unexpected response code: {status_code}")
                return False
    except urllib.error.HTTPError as e:
        status_code = e.code
        body = e.read().decode("utf-8", errors="ignore")
        print(f"[!] HTTP Error {status_code}: {body}")
        if status_code == 202:
            print("[+] Status 202 Accepted: URL batch received and queued by search engines.")
            return True
        elif status_code == 422:
            print("[!] Status 422: Key validation pending. Ensure key file is uploaded to site root.")
        return False
    except urllib.error.URLError as e:
        print(f"[!] Network connection error: {e.reason}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Submit sitemap URLs to IndexNow API")
    parser.add_argument("--dry-run", action="store_true", help="Simulate batch without sending POST request")
    args = parser.parse_args()

    urls = parse_urls_from_sitemap()
    if not urls:
        print("[!] No URLs discovered in sitemap.xml")
        sys.exit(1)

    ping_indexnow(urls, dry_run=args.dry_run)

if __name__ == "__main__":
    main()
