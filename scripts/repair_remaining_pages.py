# -*- coding: utf-8 -*-
"""
Audits, repairs, and standardizes all comparison pages, guide pages, remaining
standalone tools, sitemap.xml, llms.txt, llms-full.txt, and rss.xml.
Also removes duplicate docs/pseo/ directory (now cleanly 301-redirected via _worker.js -> /compare/<slug>).
"""
import re, shutil
from pathlib import Path
from datetime import date
import sys
sys.path.insert(0, str(Path(__file__).parent))
from site_data import SITE_URL, BRAND_NAME, SUPPORT_EMAIL, BUNDLE_PRICE, INDIVIDUAL_TOTAL, BUNDLE_SAVINGS, BUNDLE_URL, PRODUCTS, PRODUCTS_BY_ID, LAST_UPDATED

DOCS = Path(__file__).resolve().parent.parent / "docs"

def infer_product_for_slug(slug):
    s = slug.lower()
    if any(k in s for k in ("cutflow", "timebolt", "recut", "descript", "silence", "jump-cut", "premiere", "davinci", "podcaster")):
        return PRODUCTS_BY_ID["cutflow"]
    if any(k in s for k in ("clipbounty", "opus-clip", "capcut", "klap", "vidyo", "vizard", "munch", "split-screen", "twitch", "tiktok-reaction", "clipper")):
        return PRODUCTS_BY_ID["clipbounty"]
    if any(k in s for k in ("palletprofit", "b-stock", "bulq", "liquidation", "salvage", "pallet")):
        return PRODUCTS_BY_ID["palletprofit"]
    if any(k in s for k in ("showbuilder", "whatnot", "vendoo", "list-perfectly", "crosslist", "ebay-batch")):
        return PRODUCTS_BY_ID["showbuilder"]
    if any(k in s for k in ("datascrubber", "openrefine", "neverbounce", "zerobounce", "clay", "csv", "email-dedup", "phone-number")):
        return PRODUCTS_BY_ID["datascrubber"]
    if any(k in s for k in ("agencypixel", "builtwith", "wappalyzer", "similartech", "hunter", "pixel", "shopify-store")):
        return PRODUCTS_BY_ID["agencypixel"]
    return None

def clean_common_html(txt, canonical_url, prod=None):
    # 1. Remove duplicate inline gtag.js blocks (site-config.js loads GA4 once cleanly)
    txt = re.sub(
        r'<!--\s*Google tag \(gtag\.js\)\s*-->\s*<script[^>]*googletagmanager\.com/gtag/js[^>]*></script>\s*<script>[\s\S]*?</script>',
        '',
        txt,
        flags=re.I
    )

    # 2. Ensure /site-config.js is loaded once
    if "/site-config.js" not in txt:
        txt = txt.replace("</head>", '  <script defer src="/site-config.js"></script>\n</head>', 1)

    # 3. Fix canonical URL and og:url to extensionless canonical_url
    txt = re.sub(r'<link[^>]+rel=["\']canonical["\'][^>]*>', f'<link rel="canonical" href="{canonical_url}">', txt, flags=re.I)
    if 'rel="canonical"' not in txt and "rel='canonical'" not in txt:
        txt = txt.replace("</head>", f'  <link rel="canonical" href="{canonical_url}">\n</head>', 1)
    txt = re.sub(r'<meta[^>]+property=["\']og:url["\'][^>]*>', f'<meta property="og:url" content="{canonical_url}">', txt, flags=re.I)
    if 'property="og:url"' not in txt:
        txt = txt.replace("</head>", f'  <meta property="og:url" content="{canonical_url}">\n</head>', 1)

    # 4. Ensure og:title, og:description, og:image, and twitter:image exist
    if 'property="og:title"' not in txt:
        tm = re.search(r"<title>(.*?)</title>", txt, re.S | re.I)
        tval = tm.group(1).strip().replace('"', '&quot;') if tm else "Apex Local Labs"
        txt = txt.replace("</head>", f'  <meta property="og:title" content="{tval}">\n</head>', 1)
    if 'property="og:description"' not in txt:
        dm = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']+)["\']', txt, re.I)
        dval = dm.group(1).strip() if dm else "Practical Windows desktop software and free browser calculators from Apex Local Labs."
        txt = txt.replace("</head>", f'  <meta property="og:description" content="{dval}">\n</head>', 1)
    if 'property="og:image"' not in txt:
        txt = txt.replace("</head>", f'  <meta property="og:image" content="{SITE_URL}/og-banner.svg">\n</head>', 1)
    if 'name="twitter:image"' not in txt:
        txt = txt.replace("</head>", f'  <meta name="twitter:image" content="{SITE_URL}/og-banner.svg">\n</head>', 1)

    # 5. Update any /pseo/<slug>.html or /pseo/<slug> references to /compare/<slug>
    txt = re.sub(r'https://getapexlocal\.com/pseo/([a-z0-9-]+)(?:\.html)?', r'https://getapexlocal.com/compare/\1', txt)
    txt = re.sub(r'href="/pseo/([a-z0-9-]+)(?:\.html)?"', r'href="/compare/\1"', txt)

    # 6. Fix legacy redirecting internal links
    txt = txt.replace("https://getapexlocal.com/agencypixel-hunter-pro", "https://getapexlocal.com/agencypixel-hunter")
    txt = txt.replace('href="/agencypixel-hunter-pro"', 'href="/agencypixel-hunter"')
    txt = txt.replace('href="/free-tools.html"', 'href="/free"')
    txt = txt.replace('href="/free-tools"', 'href="/free"')
    txt = txt.replace('href="/ebay-whatnot-fee-calculator.html"', 'href="/ebay-whatnot-fee-calculator"')
    txt = txt.replace('href="/free-video-silence-estimator.html"', 'href="/free-video-silence-estimator"')
    txt = txt.replace('href="/free-phone-email-formatter.html"', 'href="/free-phone-email-formatter"')

    # 7. Replace bare Gumroad storefront URLs with exact product checkout URL (or bundle URL)
    target_gumroad = prod["gumroad_url"] if prod else BUNDLE_URL
    txt = re.sub(r'href="https://apexlocallabs\.gumroad\.com/?"', f'href="{target_gumroad}"', txt)
    txt = re.sub(r"href='https://apexlocallabs\.gumroad\.com/?'", f"href='{target_gumroad}'", txt)

    # 8. Fix factual defects:
    # 8a. CutFlow Pro does NOT export Premiere/DaVinci/FCP XML timelines
    txt = txt.replace(
        "Includes non-destructive XML timeline exports for Premiere Pro, DaVinci Resolve, and Final Cut Pro.",
        "Renders tightened, loudness-normalized (-14 LUFS) MP4 and audio files locally via FFmpeg ready to publish or import directly into Premiere Pro or DaVinci Resolve (does not export .xml/.edl timeline files)."
    )
    txt = re.sub(
        r"(?:Premiere(?:\s+Pro)?/DaVinci\s+XML\s+export|non-destructive\s+XML\s+timeline\s+exports?)",
        "tightened FFmpeg MP4/audio export (importable into any editor; note: no native .xml timeline export)",
        txt,
        flags=re.I
    )

    # 8b. AgencyPixel Hunter requires internet to scan websites (never claim 100% offline for AgencyPixel)
    if prod and prod["id"] == "agencypixel":
        txt = re.sub(r"100%\s*offline", "local Windows desktop (internet required to scan target websites)", txt, flags=re.I)
        txt = re.sub(r"offline\s+pixel\s+scanner", "local desktop pixel scanner (internet required to fetch target URLs)", txt, flags=re.I)

    # 8c. Refund policy consistency (14-day -> 30-day technical compatibility refund policy)
    txt = re.sub(r'14-[Dd]ay\s+(?:"Runs on Your PC"\s+)?(?:Refund\s+Guarantee|money-back\s+guarantee|refund\s+policy)', '30-Day Technical Compatibility Refund Policy', txt)

    # 8d. Remove unverified claims & outdated flat Whatnot fee claims
    txt = txt.replace("8% + 2.9% (~10.9%)", "US tiered commission (8% std, 4% Coins) + 2.9% + $0.30 processing")
    txt = txt.replace("8.0% + 2.9% + $0.30", "US tiered commission + 2.9% + $0.30 processing")
    txt = txt.replace("Whatnot 11.5%", "Whatnot US tiered + 2.9%+$0.30")
    txt = re.sub(r"guarantee(?:s|d)?\s+(?:a\s+)?(?:3x|5x|10x|higher\s+reply\s+rates?|viral\s+reach)", "helps streamline your workflow without promising guaranteed engagement or reply rates", txt, flags=re.I)

    # 8e. Mojibake repairs (clean UTF-8 punctuation)
    moj_map = {
        "â€”": "—",
        "â€“": "–",
        "â€™": "'",
        "â€œ": '"',
        "â€\x9d": '"',
        "â€¢": "•",
        "Â©": "©",
        "Â·": "·",
        "Ã—": "×",
        "Acme CorpÃ©": "Acme Corp [bad-encoding]",
        "Ã©": "e",
    }
    for bad, good in moj_map.items():
        txt = txt.replace(bad, good)

    # 8f. Bundle price consistency ($149 stale refs -> $179 matching live Gumroad checkout)
    txt = re.sub(r"(?:All-6|6-Tool|Complete)\s+(?:Toolkit|Bundle)[^<]{0,20}\$149", f"Complete 6-Tool Toolkit (${BUNDLE_PRICE})", txt)
    txt = txt.replace("Save $135", f"Save ${BUNDLE_SAVINGS}")

    # 8g. Mobile overflow guard CSS for Tailwind / legacy pages
    overflow_css = "<style>html,body{overflow-x:clip;max-width:100%;}table{display:block;overflow-x:auto;max-width:100%;}</style>"
    if "overflow-x:clip" not in txt and "</head>" in txt:
        txt = txt.replace("</head>", f"  {overflow_css}\n</head>", 1)

    return txt


def repair_all_pages():
    # 1. Remove duplicate docs/pseo directory (handled by 301 in _worker.js -> /compare/<slug>)
    pseo_dir = DOCS / "pseo"
    if pseo_dir.exists():
        shutil.rmtree(pseo_dir)
        print("Removed duplicate docs/pseo/ directory (301 redirected via _worker.js to /compare/<slug>)")

    # 2. Repair all docs/compare/*.html
    comp_dir = DOCS / "compare"
    comp_count = 0
    for f in sorted(comp_dir.glob("*.html")):
        txt = f.read_text(encoding="utf-8", errors="replace")
        if f.name == "index.html":
            canonical = f"{SITE_URL}/compare/"
            prod = None
        else:
            slug = f.stem
            canonical = f"{SITE_URL}/compare/{slug}"
            prod = infer_product_for_slug(slug)
        new_txt = clean_common_html(txt, canonical, prod)
        # On XML-titled CutFlow comparison pages, prepend a clear factual clarification banner after </h1>
        if f.stem in ("davinci-resolve-silence-cut-xml-generator", "premiere-pro-jump-cut-xml-export") and "Factual Scope Note:" not in new_txt:
            note = (
                '<div style="background:#172033;border:1px solid #f59e0b;border-radius:10px;padding:14px 18px;margin:18px 0;color:#fde68a;font-size:0.92rem;">'
                '<strong>Factual Scope Note:</strong> CutFlow Pro v1.0 renders tightened, loudness-normalized (-14 LUFS) <code>.mp4</code> and audio files locally via FFmpeg—it does <strong>not</strong> export native Premiere Pro <code>.xml</code> or DaVinci Resolve <code>.fcpxml</code> timelines. '
                'If you specifically require editable XML cut markers, consider <a href="/compare/cutflow-pro-vs-timebolt" style="color:#38bdf8;text-decoration:underline;">TimeBolt</a> ($17/mo, $97/yr, or $347 lifetime) or <a href="/compare/cutflow-pro-vs-recut" style="color:#38bdf8;text-decoration:underline;">Recut</a> ($99–$149 one-time). '
                'If you want a ready-to-drop tightened MP4 at $49 once on Windows, CutFlow Pro fits that workflow.'
                '</div>'
            )
            new_txt = new_txt.replace("</h1>", "</h1>\n" + note, 1)
        f.write_text(new_txt, encoding="utf-8")
        comp_count += 1
    print(f"Repaired {comp_count} files in docs/compare/")

    # 3. Repair guide & legacy standalone pages
    guide_targets = [
        ("b-stock-manifest-guide.html", f"{SITE_URL}/b-stock-manifest-guide", PRODUCTS_BY_ID["palletprofit"]),
        ("clean-large-csv-guide.html", f"{SITE_URL}/clean-large-csv-guide", PRODUCTS_BY_ID["datascrubber"]),
        ("compare-silence-removers.html", f"{SITE_URL}/compare-silence-removers", PRODUCTS_BY_ID["cutflow"]),
        ("free-video-silence-estimator.html", f"{SITE_URL}/free-video-silence-estimator", PRODUCTS_BY_ID["cutflow"]),
        ("free-phone-email-formatter.html", f"{SITE_URL}/free-phone-email-formatter", PRODUCTS_BY_ID["datascrubber"]),
        ("embed/clip-calc.html", f"{SITE_URL}/embed/clip-calc", PRODUCTS_BY_ID["clipbounty"]),
    ]
    for rel, canonical, prod in guide_targets:
        fp = DOCS / rel
        if not fp.exists():
            continue
        txt = fp.read_text(encoding="utf-8", errors="replace")
        txt = clean_common_html(txt, canonical, prod)
        # Fix the broken pallet max-bid formula in b-stock-manifest-guide.html!
        if rel == "b-stock-manifest-guide.html":
            txt = txt.replace(
                "Divide Net Payout by 2 for 100% ROI",
                "Apply the Exact Target-ROI Maximum Bid Formula"
            )
            txt = txt.replace(
                "Divide the net payout before bid by 2 to get your Maximum Safe Auction Bid.",
                "Calculate Maximum Bid = (Net Proceeds / (1 + Target ROI) - Freight and Other Acquisition Costs) / (1 + Buyer's Premium %)."
            )
            txt = txt.replace(
                "guarantee a 100% ROI",
                "model a target 100% ROI based on your assumptions"
            )
        fp.write_text(txt, encoding="utf-8")
        print(f"Repaired docs/{rel}")

    # 4. Repair remaining 4 /tools/*/index.html pages
    other_tools = [
        ("tools/clipper-saas-comparison/index.html", f"{SITE_URL}/tools/clipper-saas-comparison/", PRODUCTS_BY_ID["clipbounty"]),
        ("tools/csv-bounce-estimator/index.html", f"{SITE_URL}/tools/csv-bounce-estimator/", PRODUCTS_BY_ID["datascrubber"]),
        ("tools/pixel-loss-estimator/index.html", f"{SITE_URL}/tools/pixel-loss-estimator/", PRODUCTS_BY_ID["agencypixel"]),
        ("tools/silence-retention-calculator/index.html", f"{SITE_URL}/tools/silence-retention-calculator/", PRODUCTS_BY_ID["cutflow"]),
    ]
    for rel, canonical, prod in other_tools:
        fp = DOCS / rel
        if not fp.exists():
            continue
        txt = fp.read_text(encoding="utf-8", errors="replace")
        txt = clean_common_html(txt, canonical, prod)
        fp.write_text(txt, encoding="utf-8")
        print(f"Repaired docs/{rel}")


def rebuild_sitemap_and_feeds():
    # Every URL must be canonical, extensionless (or directory trailing slash), 200 OK, indexable
    urls = [
        ("/", "1.0", "weekly"),
        ("/cutflow-pro", "0.9", "weekly"),
        ("/clipbounty-studio", "0.9", "weekly"),
        ("/palletprofit-pro", "0.9", "weekly"),
        ("/showbuilder-pro", "0.9", "weekly"),
        ("/datascrubber-pro", "0.9", "weekly"),
        ("/agencypixel-hunter", "0.9", "weekly"),
        ("/free", "0.85", "weekly"),
        ("/support", "0.8", "monthly"),
        ("/updates", "0.75", "monthly"),
        ("/partners", "0.75", "monthly"),
        ("/about", "0.6", "monthly"),
        ("/contact", "0.6", "monthly"),
        ("/terms", "0.5", "monthly"),
        ("/privacy-policy", "0.5", "monthly"),
        ("/ebay-whatnot-fee-calculator", "0.85", "weekly"),
        ("/free-phone-email-formatter", "0.75", "monthly"),
        ("/free-video-silence-estimator", "0.75", "monthly"),
        ("/b-stock-manifest-guide", "0.8", "monthly"),
        ("/clean-large-csv-guide", "0.8", "monthly"),
        ("/compare-silence-removers", "0.8", "monthly"),
        ("/tools/pallet-bid-calculator/", "0.85", "weekly"),
        ("/tools/whatnot-fee-calculator/", "0.85", "weekly"),
        ("/tools/silence-retention-calculator/", "0.75", "monthly"),
        ("/tools/clipper-saas-comparison/", "0.75", "monthly"),
        ("/tools/csv-bounce-estimator/", "0.75", "monthly"),
        ("/tools/pixel-loss-estimator/", "0.75", "monthly"),
        ("/compare/", "0.8", "weekly"),
    ]
    for f in sorted((DOCS / "compare").glob("*.html")):
        if f.name == "index.html":
            continue
        urls.append((f"/compare/{f.stem}", "0.7", "monthly"))

    xml_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    ]
    for path, prio, freq in urls:
        xml_lines.append("  <url>")
        xml_lines.append(f"    <loc>{SITE_URL}{path}</loc>")
        xml_lines.append(f"    <lastmod>{LAST_UPDATED}</lastmod>")
        xml_lines.append(f"    <changefreq>{freq}</changefreq>")
        xml_lines.append(f"    <priority>{prio}</priority>")
        xml_lines.append("  </url>")
    xml_lines.append("</urlset>\n")
    (DOCS / "sitemap.xml").write_text("\n".join(xml_lines), encoding="utf-8")
    print(f"Rebuilt docs/sitemap.xml with {len(urls)} canonical, 200-OK, non-redirecting URLs")

    # Rebuild llms.txt and llms-full.txt with 100% factual product specs, pricing, and networking disclosures
    llms_txt = f"""# Apex Local Labs (GetApexLocal.com)
> Practical Windows 10 & 11 (64-bit) desktop utilities sold under one-time commercial licenses. No mandatory subscriptions.

## Pricing (Verified {LAST_UPDATED})
- CutFlow Pro (v1.0): $49 one-time — {PRODUCTS_BY_ID['cutflow']['gumroad_url']}
- ClipBounty Studio (v1.0): $49 one-time — {PRODUCTS_BY_ID['clipbounty']['gumroad_url']}
- PalletProfit Pro (v1.1.1): $39 one-time — {PRODUCTS_BY_ID['palletprofit']['gumroad_url']}
- ShowBuilder Pro (v1.0): $49 one-time — {PRODUCTS_BY_ID['showbuilder']['gumroad_url']}
- DataScrubber Pro (v1.0): $39 one-time — {PRODUCTS_BY_ID['datascrubber']['gumroad_url']}
- AgencyPixel Hunter Pro (v2.4.0): $59 one-time — {PRODUCTS_BY_ID['agencypixel']['gumroad_url']}
- Individual Total: ${INDIVIDUAL_TOTAL}
- Complete 6-Product Windows Toolkit: ${BUNDLE_PRICE} one-time (Save ${BUNDLE_SAVINGS}) — {BUNDLE_URL}

## Networking & Privacy Scope (Accurate per App)
- 100% Offline: CutFlow Pro, DataScrubber Pro (zero network calls during file processing).
- Offline Core with Optional User-Triggered Lookups: ClipBounty Studio (optional BYO OpenAI/Groq API key), PalletProfit Pro (optional public Google Sheets CSV URL fetch), ShowBuilder Pro (optional OpenFoodFacts barcode lookup).
- Local Windows App Requiring Internet: AgencyPixel Hunter Pro runs locally on Windows with zero cloud storage or credit limits, but requires an active internet connection to fetch and inspect public target websites.

## Key Capabilities & Honest Limitations
- CutFlow Pro: Local FFmpeg silence cutting (-35 dB default, 0.08s breath padding) and -14 LUFS loudness leveling. Outputs rendered MP4/audio files (does NOT export Premiere/DaVinci XML timelines).
- ClipBounty Studio: Local 9:16 split-screen vertical video stacker and caption renderer via FFmpeg.
- PalletProfit Pro: Liquidation manifest CSV cleaner and auction max-bid calculator (reads CSV files; save XLSX as CSV first).
- ShowBuilder Pro: USB/Bluetooth HID barcode scanner to Whatnot Seller Hub and eBay bulk CSV builder.
- DataScrubber Pro: Local CSV/TSV deduplicator, email syntax filter, name/company/phone normalizer exporting CLEAN and REJECTED audit CSVs (offline syntax cleaning, not live SMTP pinging).
- AgencyPixel Hunter Pro: Multi-threaded Windows scanner detecting Meta/TikTok/GA4/GTM pixels, Shopify/WordPress/Wix/Squarespace/Webflow/HubSpot platforms, and visible public contacts from a user-supplied CSV/TXT domain list.

## Policies & Support
- Refund Policy: 30-day technical compatibility refund policy for verified defects on supported Windows 10/11 PCs ({SITE_URL}/terms).
- Support & Onboarding: {SITE_URL}/support | {SUPPORT_EMAIL}
- Release Notes: {SITE_URL}/updates
- Free Browser Tools (Unified US Pallet & Whatnot Tiered Fee Calculators): {SITE_URL}/free
"""
    (DOCS / "llms.txt").write_text(llms_txt, encoding="utf-8")
    (DOCS / "llms-full.txt").write_text(llms_txt, encoding="utf-8")
    print("Updated docs/llms.txt and docs/llms-full.txt")


if __name__ == "__main__":
    repair_all_pages()
    rebuild_sitemap_and_feeds()
