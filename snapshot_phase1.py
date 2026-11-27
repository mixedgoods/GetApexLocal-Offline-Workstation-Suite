import os
import re
import json

BASE_DIR = r"C:\Users\Shawn\Desktop\profiles\nextone\home\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite"

html_files = []
for root, dirs, files in os.walk(BASE_DIR):
    if '.git' in root or 'node_modules' in root:
        continue
    for f in files:
        if f.endswith('.html'):
            html_files.append(os.path.join(root, f))

print(f"Total HTML files found: {len(html_files)}")

# 1. Apex Prices baseline snapshot
# Expected:
# CutFlow Pro ($49)
# ClipBounty Studio ($49)
# PalletProfit Pro ($39)
# ShowBuilder Pro ($49)
# DataScrubber Pro ($39)
# AgencyPixel Hunter Pro ($59)
# Complete 6-Tool Toolkit ($179; $284 combined individual value — Save $105)

checkout_urls = {}
price_matches = {}

for fpath in html_files:
    rel_path = os.path.relpath(fpath, BASE_DIR).replace("\\", "/")
    content = open(fpath, "r", encoding="utf-8", errors="ignore").read()
    
    # Find checkout URLs
    urls = set(re.findall(r'https?://(?:[a-zA-Z0-9.-]+\.)?(?:gumroad\.com|whop\.com|payhip\.com)/[^\s"\'<>]*', content))
    if urls:
        checkout_urls[rel_path] = sorted(list(urls))
        
    # Check mentions of apex prices
    file_prices = []
    # Search for occurrences of $49, $39, $59, $179, $284, $105
    for p in ["$49", "$39", "$59", "$179", "$284", "$105"]:
        count = content.count(p)
        if count > 0:
            file_prices.append((p, count))
    if file_prices:
        price_matches[rel_path] = file_prices

all_unique_urls = set()
for f, urls in checkout_urls.items():
    all_unique_urls.update(urls)

snapshot = {
    "total_html_files": len(html_files),
    "all_unique_checkout_urls": sorted(list(all_unique_urls)),
    "checkout_urls_by_file": checkout_urls,
    "price_matches": price_matches
}

with open(os.path.join(BASE_DIR, "phase1_snapshot.json"), "w", encoding="utf-8") as f:
    json.dump(snapshot, f, indent=2)

print("\n--- Unique Checkout URLs across repo ---")
for u in sorted(all_unique_urls):
    print(f"  {u}")

print(f"\nPhase 1 snapshot saved to phase1_snapshot.json")
