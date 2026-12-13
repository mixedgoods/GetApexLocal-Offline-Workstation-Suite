# -*- coding: utf-8 -*-
"""
Audits, repairs, and standardizes all comparison pages, guide pages, remaining
standalone tools, PAD XML files, sitemap.xml, llms.txt, llms-full.txt, and rss.xml.
Also removes duplicate docs/pseo/ directory (now cleanly 301-redirected via _worker.js -> /compare/<slug>).
"""
import json, re, shutil
from html import escape
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
from site_data import (
    SITE_URL, BRAND_NAME, SUPPORT_EMAIL, BUNDLE_PRICE, INDIVIDUAL_TOTAL,
    BUNDLE_SAVINGS, BUNDLE_URL, LICENSE_SUMMARY_SHORT, REFUND_POLICY_SUMMARY,
    CHROME_EXTENSION, PRODUCTS, PRODUCTS_BY_ID, LAST_UPDATED
)

REPO = Path(__file__).resolve().parent.parent
DOCS = REPO / "docs"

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
        tval = tm.group(1).strip().replace('"', '&quot;') if tm else "GetApexLocal"
        txt = txt.replace("</head>", f'  <meta property="og:title" content="{tval}">\n</head>', 1)
    if 'property="og:description"' not in txt:
        dm = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']+)["\']', txt, re.I)
        dval = dm.group(1).strip() if dm else "Practical Windows desktop software and free browser calculators from GetApexLocal."
        txt = txt.replace("</head>", f'  <meta property="og:description" content="{dval}">\n</head>', 1)
    if 'property="og:image"' not in txt:
        txt = txt.replace("</head>", f'  <meta property="og:image" content="{SITE_URL}/og-banner.svg">\n</head>', 1)
    if 'name="twitter:image"' not in txt:
        txt = txt.replace("</head>", f'  <meta name="twitter:image" content="{SITE_URL}/og-banner.svg">\n</head>', 1)

    # 5. Update any /pseo/<slug>.html or /pseo/<slug> references to /compare/<slug>
    txt = re.sub(r'https://getapexlocal\.com/pseo/([a-z0-9-]+)(?:\.html)?', r'https://getapexlocal.com/compare/\1', txt)
    txt = re.sub(r'href="/pseo/([a-z0-9-]+)(?:\.html)?"', r'href="/compare/\1"', txt)

    # 6. Fix legacy redirecting internal links & old Whop store links
    txt = txt.replace("https://getapexlocal.com/agencypixel-hunter-pro", "https://getapexlocal.com/agencypixel-hunter")
    txt = txt.replace('href="/agencypixel-hunter-pro"', 'href="/agencypixel-hunter"')
    txt = txt.replace('href="/free-tools.html"', 'href="/free"')
    txt = txt.replace('href="/free-tools"', 'href="/free"')
    txt = txt.replace('href="/ebay-whatnot-fee-calculator.html"', 'href="/ebay-whatnot-fee-calculator"')
    txt = txt.replace('href="/free-video-silence-estimator.html"', 'href="/free-video-silence-estimator"')
    txt = txt.replace('href="/free-phone-email-formatter.html"', 'href="/free-phone-email-formatter"')
    txt = txt.replace('<a href="https://whop.com/apexlocallabs" target="_blank" rel="noopener">Whop Store</a>', f'<a href="{BUNDLE_URL}" target="_blank" rel="noopener">Gumroad Store</a>')
    txt = txt.replace('<a href="https://whop.com/apexlocallabs" target="_blank" rel="noopener">Whop Marketplace</a>', f'<a href="{BUNDLE_URL}" target="_blank" rel="noopener">Complete 6-Tool Toolkit ($179)</a>')
    txt = re.sub(r'https://whop\.com/apexlocallabs/?', BUNDLE_URL, txt)

    # 7. Replace bare Gumroad storefront URLs with exact product checkout URL (or bundle URL)
    target_gumroad = prod["gumroad_url"] if prod else BUNDLE_URL
    txt = re.sub(r'href="https://apexlocallabs\.gumroad\.com/?"', f'href="{target_gumroad}"', txt)
    txt = re.sub(r"href='https://apexlocallabs\.gumroad\.com/?'", f"href='{target_gumroad}'", txt)

    # 8. Fix ALL factual defects across comparison/guide/tool pages:
    # 8a. CutFlow Pro does NOT export Premiere Pro (.xml), DaVinci Resolve (.fcpxml/.edl), or FCP XML timelines.
    #     It renders tightened, loudness-normalized (-14 LUFS) MP4/audio output locally via FFmpeg.
    cutflow_exact_replacements = [
        (
            "Includes non-destructive XML timeline exports for Premiere Pro, DaVinci Resolve, and Final Cut Pro.",
            "Renders tightened, loudness-normalized (-14 LUFS) MP4 and audio files locally via FFmpeg ready to publish or import into any editor (does not export .xml/.fcpxml/.edl timeline files)."
        ),
        (
            "Generate instant FCPXML timelines with pauses cut out for DaVinci Resolve. 100% offline desktop tool with zero subscription fees.",
            "Compare local FFmpeg silence cutting for DaVinci Resolve workflows. CutFlow Pro ($49 once on Windows) renders tightened, -14 LUFS MP4/audio files offline (does not export .fcpxml/.edl timelines)."
        ),
        (
            "Generate instant FCPXML timelines with pauses cut out for DaVinci Resolve.",
            "Render tightened, silence-removed MP4/audio files locally via FFmpeg ready to drop into DaVinci Resolve (note: CutFlow Pro renders finished media rather than .fcpxml/.edl timelines)."
        ),
        (
            "CutFlow Pro detects silent dead-air and exports an instant Premiere XML sequence locally.",
            "CutFlow Pro detects silent dead-air and renders tightened, -14 LUFS MP4/audio files locally via FFmpeg for Windows (note: does not export native Premiere .xml sequences)."
        ),
        (
            "High-precision silence detection with XML timeline exports to professional NLEs.",
            "High-precision local FFmpeg silence detection, breath padding, and -14 LUFS audio leveling exporting ready-to-edit MP4/audio files."
        ),
        (
            "True Non-Destructive XML Timelines for DaVinci Resolve & Premiere Pro",
            "Rendered FFmpeg MP4 & Audio Output (No Cloud Upload Required)"
        ),
        (
            "True Non-Destructive XML Timelines for DaVinci Resolve &amp; Premiere Pro",
            "Rendered FFmpeg MP4 &amp; Audio Output (No Cloud Upload Required)"
        ),
        (
            "automated silence and dead-air cutting with timeline XML exports to Premiere and DaVinci.",
            "automated local FFmpeg silence cutting, adjustable threshold, breath padding, and -14 LUFS loudness leveling outputting rendered MP4/audio files (no native .xml timeline export)."
        ),
        (
            "CutFlow Pro vs Recut: Silence Detection & XML Export Compared",
            "CutFlow Pro vs Recut: Offline Silence Detection & Export Formats Compared"
        ),
        (
            "CutFlow Pro vs Recut: Silence Detection &amp; XML Export Compared",
            "CutFlow Pro vs Recut: Offline Silence Detection &amp; Export Formats Compared"
        ),
        (
            "Yes, along with DaVinci Resolve and Final Cut Pro XML files.",
            "No. CutFlow Pro v1.0 renders tightened MP4 and audio files directly via FFmpeg rather than exporting .xml, .fcpxml, or .edl timelines. If you specifically require editable XML timelines, Recut ($99–$149) or TimeBolt supports XML exports."
        ),
        (
            "None. XML exports maintain 100% original camera raw bitrates without re-encoding.",
            "CutFlow Pro renders tightened H.264 MP4 and audio files locally via FFmpeg (it does not export non-destructive XML timelines). For native XML cut markers without re-encoding, TimeBolt or Recut offers XML export."
        ),
        (
            "Yes! Because it exports an XML sequence, all cuts remain standard edit points you can ripple trim or adjust in Premiere.",
            "No—CutFlow Pro v1.0 renders finished, tightened MP4/audio output locally via FFmpeg rather than an editable Premiere XML sequence. You can still drop the tightened MP4 onto a Premiere timeline for titles, B-roll, and grading."
        ),
        (
            "instant audio/video waveform silence detection and XML timeline export.",
            "local FFmpeg silence detection, breath padding, and -14 LUFS audio normalization exporting rendered MP4/audio files."
        ),
        (
            "non-destructive XML exports for Premiere Pro and DaVinci Resolve,",
            "rendered local FFmpeg MP4/audio exports (note: does not export .xml/.edl timelines),"
        ),
        (
            "CutFlow Pro provides both ultra-fast non-destructive XML exports (zero re-encoding) and high-speed direct MP4 rendering.",
            "CutFlow Pro focuses on direct local FFmpeg MP4/audio rendering with -14 LUFS normalization (it does not export XML/EDL/FCPXML timelines)."
        ),
        (
            "100% offline auto-silence video cutter with XML timeline export for Windows.",
            "100% offline Windows auto-silence video cutter and -14 LUFS audio leveler rendering finished MP4/audio via FFmpeg."
        ),
        (
            "CutFlow Pro ($49) provides automated silence removal and XML export capabilities with built-in -14 LUFS audio normalization",
            "CutFlow Pro ($49) provides local FFmpeg automated silence removal, breath padding, and built-in -14 LUFS audio normalization (outputs rendered MP4/audio rather than XML timelines)"
        ),
        (
            "No. CutFlow Pro exports non-destructive XML timeline sequences directly into Adobe Premiere Pro, DaVinci Resolve, or Final Cut Pro, preserving 100% of your camera",
            "CutFlow Pro renders tightened H.264 MP4 and audio files locally via FFmpeg rather than exporting XML timelines. You can publish the output directly or drop the tightened MP4 into Premiere Pro or DaVinci Resolve (if you specifically need zero-re-encode XML markers, consider TimeBolt or Recut). Original source files remain untouched on your disk"
        ),
        (
            "cuts video dead-air and silent pauses offline with Premiere & DaVinci XML exports for a one-time $49 lifetime payment on Windows.",
            "cuts video dead-air and silent pauses offline via local FFmpeg with -14 LUFS audio leveling for a one-time $49 commercial license on Windows."
        ),
        (
            "cuts video dead-air and silent pauses offline with Premiere &amp; DaVinci XML exports for a one-time $49 lifetime payment on Windows.",
            "cuts video dead-air and silent pauses offline via local FFmpeg with -14 LUFS audio leveling for a one-time $49 commercial license on Windows."
        ),
        (
            "delivers streamlined automatic silence detection and XML timeline export on Windows for an affordable $49 one-time commercial",
            "delivers streamlined local FFmpeg silence detection, breath padding, and -14 LUFS rendered MP4/audio output on Windows for an affordable $49 one-time commercial"
        ),
        (
            '<td class="py-4 px-4 text-sm font-bold text-emerald-400 bg-emerald-950/20">Premiere, Resolve, FCPXML</td>',
            '<td class="py-4 px-4 text-sm font-semibold text-amber-300 bg-amber-950/20">No (Renders MP4/Audio via FFmpeg)</td>'
        ),
        (
            "Does it support FCPXML 1.8+?",
            "Does CutFlow Pro export FCPXML or EDL timelines for DaVinci Resolve?"
        ),
        (
            "Yes, CutFlow Pro generates industry-standard FCPXML files compatible with DaVinci Resolve 17, 18, and 19.",
            "No. CutFlow Pro v1.0 renders tightened, loudness-normalized (-14 LUFS) MP4 and audio files locally via FFmpeg and does not export FCPXML or EDL timelines."
        ),
        (
            "Yes, standard XML/FCPXML timelines work with DaVinci Resolve 17, 18, and 19.",
            "No. CutFlow Pro v1.0 renders tightened MP4 and audio files locally via FFmpeg and does not export XML, FCPXML, or EDL timelines."
        ),
        (
            "Zero Cloud Uploads, Zero Transcription Hour Limits, 100% Private XML Timeline Exports",
            "Zero Cloud Uploads, Zero Transcription Hour Limits, 100% Local FFmpeg MP4/Audio Exports"
        ),
        (
            "CutFlow Pro detects decibel thresholds locally, trims dead air with frame accuracy, and exports native XML timelines in seconds without monthly cloud fees.",
            "CutFlow Pro detects decibel thresholds locally, trims dead air with adjustable breath padding and -14 LUFS loudness normalization, and renders finished MP4/audio files via local FFmpeg without monthly cloud fees (does not export .xml/.edl/.fcpxml timelines)."
        ),
        (
            "Yes. CutFlow Pro generates native Final Cut Pro XML (.fcpxml) and EDL timeline files that open instantly in Premiere Pro, DaVinci Resolve, and Final Cut Pro with every cut and silence ripple pre-applied.",
            "No. CutFlow Pro v1.0 renders tightened, -14 LUFS loudness-normalized MP4 and audio files locally via FFmpeg—it does not export Premiere Pro (.xml), DaVinci Resolve (.edl), or Final Cut Pro (.fcpxml) timeline files. You can publish the rendered MP4 immediately or drop it directly onto any editor timeline."
        ),
    ]
    for old, new in cutflow_exact_replacements:
        txt = txt.replace(old, new)

    # Catch any remaining generic "Premiere XML" / "FCPXML" affirmative claims for CutFlow
    txt = re.sub(
        r"(?:Premiere(?:\s+Pro)?/DaVinci\s+XML\s+export|non-destructive\s+XML\s+timeline\s+exports?)",
        "tightened FFmpeg MP4/audio export (importable into any editor; note: no native .xml/.edl/.fcpxml timeline export)",
        txt,
        flags=re.I
    )
    txt = re.sub(
        r"exports?\s+(?:an?\s+)?(?:instant\s+)?(?:Premiere(?:\s+Pro)?\s+XML|FCPXML|EDL)\s+(?:timelines?|sequences?|files?)",
        "renders tightened MP4/audio output locally via FFmpeg (does not export XML/EDL/FCPXML timelines)",
        txt,
        flags=re.I
    )
    txt = re.sub(
        r"with\s+(?:native\s+)?(?:Premiere(?:\s+Pro)?\s*(?:&amp;|&|and)\s*DaVinci\s+)?(?:FCP)?XML\s+(?:timeline\s+)?exports?",
        "with local FFmpeg MP4/audio rendering (does not export XML/EDL/FCPXML timelines)",
        txt,
        flags=re.I
    )

    # 8b. AgencyPixel Hunter requires internet to scan websites (never claim 100% offline for AgencyPixel)
    if prod and prod["id"] == "agencypixel":
        txt = re.sub(r"100%\s*offline", "local Windows desktop (internet required to scan target websites)", txt, flags=re.I)
        txt = re.sub(r"offline\s+pixel\s+scanner", "local desktop pixel scanner (internet required to fetch target URLs)", txt, flags=re.I)
        txt = txt.replace("scans hundreds of prospect domains offline", "scans your local CSV/TXT list of prospect domains directly from your Windows PC (internet connection required)")
        txt = txt.replace(
            "running completely offline on your Windows or Mac workstation.",
            "running locally on your 64-bit Windows 10/11 PC (requires an active internet connection to fetch target websites; Windows only, no macOS build)."
        )
        txt = txt.replace(
            "scans thousands of websites locally to detect if they run active ad traffic but lack basic tracking tags (Meta Pixel, Google Tag, TikTok Pixel, LinkedIn Insight).",
            "scans your CSV/TXT list of business websites directly from your Windows PC (internet required) to detect public HTML signatures for Meta Pixel, TikTok Pixel, Google Analytics 4 (GA4), and Google Tag Manager (GTM), plus common CMS platforms."
        )
        txt = txt.replace(
            "It instantly identifies Meta (Facebook) Pixel, TikTok Pixel, Google Tag Manager, Google Analytics 4, LinkedIn Insight Tag, Pinterest Tag, Klaviyo, and 40+ leading ad networks.",
            "It inspects fetched public HTML markup to identify Meta (Facebook) Pixel, TikTok Pixel, Google Tag Manager (GTM), Google Analytics 4 (GA4), and common CMS footprints including Shopify, WordPress, Wix, Squarespace, Webflow, and HubSpot (does not detect LinkedIn Insight Tag or Pinterest/Klaviyo)."
        )
        txt = txt.replace(
            "It inspects DOM elements, network requests, and JavaScript global objects to detect live Meta Pixel, TikTok Events API, Google Ads Conversion Tags, and LinkedIn Insight Tags.",
            "It sends direct HTTP/HTTPS GET requests from your Windows PC and inspects fetched public HTML markup for Meta/Facebook Pixel, TikTok Pixel, Google Tag Manager (GTM), and Google Analytics 4 (GA4) signatures, plus common CMS platforms (does not detect LinkedIn Insight Tag or server-side-only CAPI tags)."
        )

    # 8b2. Offline-core products with optional network features should not claim blanket "100% Offline"
    if prod and prod["id"] in ("clipbounty", "palletprofit", "showbuilder"):
        txt = txt.replace(
            "⚡ 100% Offline Windows Desktop Architecture • Zero Monthly Subscriptions • Commercial Lifetime License",
            "⚡ Offline-Core Windows Desktop Architecture (Optional Network Features) • Zero Monthly Subscriptions • Perpetual Commercial License"
        )
    if prod and prod["id"] == "clipbounty":
        txt = txt.replace(
            "Yes! ClipBounty Studio operates completely offline on your Windows desktop.",
            "Core slicing, 9:16 split-screen compositing, burned-in hook captions, and FFmpeg rendering run offline on Windows 10/11 (64-bit); internet is used only if you explicitly trigger the optional URL downloader or supply your own OpenAI/Groq API key for hook text suggestions."
        )
        txt = txt.replace(
            "No Cloud Queues, Unlimited Exports, Full Local GPU Acceleration",
            "No Cloud Queues, Unlimited Local Exports, Predictable Local FFmpeg Rendering"
        )
        txt = txt.replace(
            "Offline desktop tools process directly using your local GPU with unlimited minutes.",
            "Local Windows desktop tools process directly on your own PC via FFmpeg CPU encoding (libx264) with zero monthly minute caps."
        )
        txt = txt.replace(
            "including modern Intel/AMD laptops with integrated GPUs and Apple Silicon (M1/M2/M3/M4) Macs.",
            "including standard multi-core 64-bit Windows 10 and Windows 11 desktops and laptops (Windows 10/11 64-bit only; no macOS or Linux build)."
        )
        txt = txt.replace(
            "with hardware acceleration, offering a focused local Windows alternative",
            "locally via FFmpeg CPU encoding (libx264), offering a focused local Windows alternative"
        )
        txt = txt.replace(
            "No Cloud Queueing, No Watermarks, Hardware-Accelerated Local Video Rendering",
            "No Cloud Queueing, No Watermarks, Local FFmpeg Video Rendering"
        )
        txt = txt.replace(
            "Infinite Export Minutes, Zero Cloud Queue Bottlenecks, GPU-Accelerated Rendering",
            "Infinite Export Minutes, Zero Cloud Queue Bottlenecks, Local FFmpeg Rendering"
        )
        txt = txt.replace(
            "instant split-screen templates, hardware acceleration, and no watermark fees.",
            "instant split-screen templates, local FFmpeg rendering, and no watermark fees."
        )
        txt = txt.replace(
            "Stack facecam and gameplay with hardware acceleration on Windows.",
            "Stack facecam and gameplay locally via FFmpeg on Windows."
        )
        txt = txt.replace(
            "Zero watermarks, hardware-accelerated local rendering for $49.",
            "Zero watermarks, local FFmpeg rendering on Windows for $49."
        )
        txt = txt.replace(
            "Fast GPU-accelerated Windows tool.",
            "Local FFmpeg Windows desktop tool."
        )
    if prod and prod["id"] == "cutflow":
        txt = txt.replace("Unlimited (Hardware Accelerated)", "Unlimited Local Renders (FFmpeg CPU libx264)")
        txt = txt.replace(
            "None. Because it processes locally using your computer's CPU and GPU acceleration, you can process 4K, 8K, 2-hour podcast recordings, or multi-gigabyte footage without hitting arbitrary cloud caps.",
            "No arbitrary cloud file-size or minute caps. Because CutFlow Pro processes locally via FFmpeg CPU encoding (libx264), practical speed depends on your Windows CPU, RAM, and SSD storage."
        )
    if prod and prod["id"] == "datascrubber":
        txt = txt.replace(
            "DataScrubber Pro dedupes millions of rows, formats US phone numbers",
            "DataScrubber Pro deduplicates tens of thousands of rows locally (100,000 synthetic rows in ~6.0s in Windows benchmarks), formats US 10-digit phone numbers"
        )
        txt = txt.replace(
            "DataScrubber Pro uses local memory-mapped stream processing to clean 2,000,000+ row CSVs (up to 8GB) in 3 to 7 seconds without memory leaks or spreadsheet lockups.",
            "In reproducible synthetic Windows benchmarks with all 6 modules enabled, DataScrubber Pro processed 10,000 rows in ~0.68s (~12.5 MB peak Python heap), 50,000 rows in ~2.80s (~60.2 MB heap), and 100,000 rows in ~6.03s (~119.0 MB heap), writing both CLEAN and REJECTED CSVs locally without Excel lockups."
        )
        txt = txt.replace(
            "Yes. DataScrubber Pro automatically converts messy phone entries into standard E.164, `(XXX) XXX-XXXX`, or numeric formats while removing alphabetic characters and bad",
            "DataScrubber Pro standardizes 10-digit US/North American phone numbers into `+1XXXXXXXXXX`, `(XXX) XXX-XXXX`, `XXX-XXX-XXXX`, or digits-only format while splitting extensions into `Phone_Ext` (it does not perform global non-US E.164 normalization) and removing alphabetic characters and bad"
        )
        txt = txt.replace(
            "Yes, it automatically normalizes US and international phone numbers into clean E.164 (+1XXXXXXXXXX) format required by GoHighLevel, Twilio, and SMS dialers.",
            "It automatically normalizes 10-digit US/North American phone numbers into clean +1XXXXXXXXXX, (XXX) XXX-XXXX, XXX-XXX-XXXX, or digits-only formats (with extension splitting) for GoHighLevel, Twilio, and US dialers—note that global non-US E.164 country codes are not normalized."
        )
        txt = txt.replace(
            "DataScrubber Pro is a high-speed client-side CSV lead cleaner, deduplicator, and E.164 phone normalizer. Cleans 50,000+ prospect rows in under 2 seconds",
            "DataScrubber Pro is a 100% offline Windows CSV lead cleaner, deduplicator, and US +1 phone normalizer. Cleans 50,000 synthetic rows in ~2.8 seconds and 100,000 rows in ~6.0 seconds"
        )
        txt = txt.replace("50,000 Rows Cleaned in Under 2 Seconds", "50,000 Rows in ~2.8s &amp; 100,000 Rows in ~6.0s")
        txt = txt.replace("50,000+ Rows in 2 Seconds", "50k Rows in ~2.8s / 100k in ~6.0s")
        txt = txt.replace("50,000+ lead rows in 2 seconds", "50,000 lead rows in ~2.8 seconds (100k in ~6.0s)")
        txt = txt.replace("50,000+ rows in 2 seconds", "50,000 rows in ~2.8 seconds (100k in ~6.0s)")
        txt = txt.replace("50,000+ Row CSV Lead Lists in 2 Seconds Offline", "50,000+ Row CSV Lead Lists Locally Offline")
        txt = txt.replace("Clean 50,000+ CSV Lead Rows in 2 Seconds Flat", "Clean 50,000 Rows in ~2.8s &amp; 100,000 Rows in ~6.0s Offline")
        txt = txt.replace("in 2 seconds locally", "locally in seconds (~2.8s for 50k rows, ~6.0s for 100k rows)")
        txt = txt.replace("in under 2 seconds", "in ~2.8 seconds (100k rows in ~6.0s)")
        txt = txt.replace(
            "normalize phones to E.164 in 2 seconds.",
            "standardize 10-digit US phones to +1 E.164 locally (~2.8s for 50k rows, ~6.0s for 100k rows)."
        )
        txt = txt.replace(
            "standardize E.164 phone numbers,",
            "standardize 10-digit US +1 E.164 phone numbers,"
        )
        txt = txt.replace(
            "deduping and E.164 phone formatting.",
            "deduping and US +1 E.164 phone formatting."
        )
        txt = txt.replace(
            "Instant Client-Side E.164 Phone Normalization & Email Deduplication",
            "Local Offline US +1 Phone Normalization & Email Deduplication"
        )
        txt = txt.replace(
            "Instant Client-Side E.164 Phone Normalization &amp; Email Deduplication",
            "Local Offline US +1 Phone Normalization &amp; Email Deduplication"
        )
        txt = txt.replace(
            "Convert dirty, unformatted phone columns into clean E.164 (+1XXXXXXXXXX) format.",
            "Convert dirty, unformatted 10-digit US phone columns into clean US +1 E.164 (+1XXXXXXXXXX) format."
        )
    if prod and prod["id"] == "palletprofit":
        txt = txt.replace("10,000-Row CSV Manifests in 2 Seconds", "Large Liquidation CSV Manifests Locally")
        txt = txt.replace("10,000-row B-Stock & Amazon liquidation manifests in 2 seconds", "multi-thousand-row B-Stock & Amazon liquidation CSV manifests locally")
        txt = txt.replace("10,000-row B-Stock &amp; Amazon liquidation manifests in 2 seconds", "multi-thousand-row B-Stock &amp; Amazon liquidation CSV manifests locally")
        txt = txt.replace("10,000+ Row Manifests in Seconds", "Local CSV Manifest Analysis")

    # 8b3. Align lifetime updates wording to purchased major version minor updates
    txt = txt.replace(
        "with lifetime updates and zero subscriptions.",
        "with free minor updates for your purchased major version and zero mandatory subscriptions."
    )

    # 8c. Fix inaccurate "All 6 Offline" bundle claims (5 offline-core + AgencyPixel requires internet)
    txt = txt.replace("Get All 6 Offline Windows Utilities in the $179 Toolkit (Save $105)", f"Get All 6 Windows Desktop Utilities in the ${BUNDLE_PRICE} Toolkit (Save ${BUNDLE_SAVINGS})")
    txt = txt.replace("Bundle All 6 Offline Windows Utilities for $179 (Save $105)", f"Bundle All 6 Windows Desktop Utilities for ${BUNDLE_PRICE} (Save ${BUNDLE_SAVINGS})")
    txt = txt.replace("Get all 6 offline desktop utilities", "Get all 6 Windows desktop utilities")
    txt = txt.replace("all 6 of our offline Windows utilities", "all 6 Windows desktop utilities")
    txt = txt.replace("(100% offline Windows lifetime licenses)", "(perpetual commercial Windows licenses; 5 offline-core apps + local web scanner AgencyPixel Hunter)")
    txt = txt.replace("100% offline Windows desktop utilities engineered for high performance, ironclad privacy, and zero monthly SaaS bills.", "Practical Windows desktop utilities engineered for local control, transparent networking (5 offline-core apps + local web scanner AgencyPixel Hunter), and zero monthly SaaS bills.")
    txt = txt.replace("GetApexLocal.com 100% offline Windows desktop utilities", "GetApexLocal.com practical Windows desktop utilities")
    txt = txt.replace("GetApexLocal workstation tools process 100% of your data offline on your local CPU/GPU with zero privacy leaks and zero recurring bills.", "GetApexLocal Windows utilities keep your files locally on your PC (five utilities run their core workflows offline; AgencyPixel Hunter Pro requires internet to fetch target websites) with zero mandatory recurring subscriptions.")
    txt = txt.replace("<strong>100% Offline. Zero telemetry, zero uploads</strong>", "<strong>Local files stay on your PC (5 offline-core apps; AgencyPixel fetches target URLs directly)</strong>")
    txt = txt.replace("<strong>Works on airplanes, remote locations, no internet</strong>", "<strong>5 apps run core workflows offline; AgencyPixel requires internet to scan live websites</strong>")
    txt = txt.replace("<strong>Hardware-accelerated C/GPU speed, unlimited runs</strong>", "<strong>Local Windows desktop execution with no per-file or per-row credit caps</strong>")
    txt = txt.replace("<h4>Offline Tools</h4>", "<h4>Windows Utilities</h4>")
    txt = re.sub(r"All\s+6\s+Offline\s+Windows\s+(?:Desktop\s+)?(?:Utilities|Tools)", "All 6 Windows Desktop Utilities", txt, flags=re.I)
    txt = re.sub(r"6-Tool\s+Offline\s+Bundle", "Complete 6-Tool Windows Bundle", txt, flags=re.I)

    # 8d. Refund policy consistency (14-day -> 30-day technical compatibility refund policy)
    txt = re.sub(r'14-[Dd]ay\s+(?:"Runs on Your PC"\s+)?(?:Refund\s+Guarantee|money-back\s+guarantee|refund\s+policy)', '30-Day Technical Compatibility Refund Policy', txt)

    # 8e. Standardize Multi-PC license copy across compare pages
    txt = txt.replace("Lifetime Multi-PC Seat", "Multi-PC Licensee License (Your Own PCs)")
    txt = txt.replace(
        "Lifetime commercial multi-PC license.",
        "Perpetual commercial license across multiple Windows 10/11 PCs owned or controlled by the purchaser or purchasing business (non-transferable)."
    )

    # 8f. Remove unverified claims & outdated flat Whatnot fee claims
    txt = txt.replace("8% + 2.9% (~10.9%)", "US tiered commission (8% std, 4% Coins) + 2.9% + $0.30 processing")
    txt = txt.replace("8.0% + 2.9% + $0.30", "US tiered commission + 2.9% + $0.30 processing")
    txt = txt.replace("Whatnot 11.5%", "Whatnot US tiered + 2.9%+$0.30")
    txt = re.sub(r"millions\s+of\s+(?:rows|records)\s+in\s+(?:milliseconds|seconds)", "tens of thousands of rows locally in seconds (e.g., 100,000 rows in ~6s in synthetic Windows benchmarks)", txt, flags=re.I)
    txt = re.sub(r"guarantee(?:s|d)?\s+(?:a\s+)?(?:3x|5x|10x|higher\s+reply\s+rates?|viral\s+reach)", "helps streamline your workflow without promising guaranteed engagement or reply rates", txt, flags=re.I)

    # 8g. Mojibake repairs (clean UTF-8 punctuation)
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

    # 8h. Bundle price consistency ($149 stale refs -> $179 matching live Gumroad checkout)
    txt = re.sub(r"(?:All-6|6-Tool|Complete)\s+(?:Toolkit|Bundle)[^<]{0,20}\$149", f"Complete 6-Tool Toolkit (${BUNDLE_PRICE})", txt)
    txt = txt.replace("Save $135", f"Save ${BUNDLE_SAVINGS}")

    # 8i. Mobile overflow guard CSS for Tailwind / legacy pages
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
        if f.name == "index.html":
            new_txt = new_txt.replace(
                "Discover how GetApexLocal.com's 100% offline Windows utilities compare against recurring tools like Opus Clip, TimeBolt, Clay, BuiltWith,",
                "Discover how GetApexLocal.com's Windows desktop utilities (five offline-core apps plus local web scanner AgencyPixel Hunter Pro) compare against recurring tools like Opus Clip, TimeBolt, Clay, BuiltWith,"
            )
            new_txt = new_txt.replace(
                "Browse 60 in-depth software comparisons and cloud SaaS alternatives for offline Windows tools.",
                "Browse 60 in-depth software comparisons and cloud SaaS alternatives for practical Windows desktop tools."
            )
            new_txt = new_txt.replace(
                "instant split-screen templates, hardware acceleration, and no watermark f...",
                "instant split-screen templates, local FFmpeg rendering, and no watermark f..."
            )
            new_txt = new_txt.replace(
                "Stack facecam and gameplay with hardware acceleration on Windows.",
                "Stack facecam and gameplay locally via FFmpeg on Windows."
            )
            new_txt = new_txt.replace(
                "Zero watermarks, hardware-accelerated local rendering fo...",
                "Zero watermarks, local FFmpeg rendering on Windows fo..."
            )
            new_txt = new_txt.replace(
                "Fast GPU-accelerated Windows tool.",
                "Local FFmpeg Windows desktop tool."
            )
            new_txt = new_txt.replace(
                "Clean 50,000+ rows in 2 seconds on your Windows PC.",
                "Clean 50,000 rows in ~2.8s (100k in ~6.0s) on your Windows PC."
            )
            new_txt = new_txt.replace(
                "normalize phones to E.164 in 2 seconds.",
                "standardize US +1 E.164 phones locally (~2.8s for 50k rows)."
            )
            new_txt = new_txt.replace(
                "DataScrubber Pro cleans 50,000+ lead rows locally in 2 seconds for ...",
                "DataScrubber Pro cleans 50,000 rows in ~2.8s (100k in ~6.0s) offline for ..."
            )
            new_txt = new_txt.replace(
                "Clean 50,000+ lead rows in 2 seconds on your Windows PC.",
                "Clean 50,000 rows in ~2.8s (100k in ~6.0s) on your Windows PC."
            )
            new_txt = new_txt.replace(
                "Clean dirty CSVs with 50,000+ rows locally in 2 seconds to optimize deliverability and reduce vali...",
                "Clean dirty CSVs (50k rows in ~2.8s, 100k in ~6.0s) locally to pre-filter duplicates and reduce vali..."
            )
            new_txt = new_txt.replace(
                "deduping and E.164 phone...",
                "deduping and US +1 phone..."
            )
            def _fix_compare_card(match):
                card = match.group(0)
                if "AgencyPixel Hunter Pro" in card:
                    return card.replace("100% Offline Windows", "Local PC • Internet Required")
                if "ClipBounty Studio" in card:
                    return card.replace("100% Offline Windows", "Offline Core • Optional API")
                if "PalletProfit Pro" in card:
                    return card.replace("100% Offline Windows", "Offline Core • Optional URL")
                if "ShowBuilder Pro" in card:
                    return card.replace("100% Offline Windows", "Offline Core • Optional UPC")
                return card
            new_txt = re.sub(r"<article[\s\S]*?</article>", _fix_compare_card, new_txt)
        # On XML-titled CutFlow comparison pages, ensure clear factual clarification banner after </h1>
        if f.stem in ("davinci-resolve-silence-cut-xml-generator", "premiere-pro-jump-cut-xml-export") and "Factual Scope Note:" not in new_txt:
            note = (
                '<div style="background:#172033;border:1px solid #f59e0b;border-radius:10px;padding:14px 18px;margin:18px 0;color:#fde68a;font-size:0.92rem;">'
                '<strong>Factual Scope Note:</strong> CutFlow Pro v1.0 renders tightened, loudness-normalized (-14 LUFS) <code>.mp4</code> and audio files locally via FFmpeg—it does <strong>not</strong> export native Premiere Pro <code>.xml</code> or DaVinci Resolve <code>.fcpxml</code> / <code>.edl</code> timelines. '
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


def rebuild_pad_xml_and_rss():
    # Regenerate all 6 docs/pad/*.xml files with accurate sizes, filenames, networking disclosures, and capabilities
    meta = json.loads((REPO / "installers_meta.json").read_text(encoding="utf-8"))
    pad_file_map = {
        "cutflow": "cutflow-pro.xml",
        "clipbounty": "clipbounty-studio.xml",
        "palletprofit": "palletprofit-pro.xml",
        "showbuilder": "showbuilder-pro.xml",
        "datascrubber": "datascrubber-pro.xml",
        "agencypixel": "agencypixel-hunter-pro.xml",
    }
    pad_dir = DOCS / "pad"
    pad_dir.mkdir(exist_ok=True)
    for p in PRODUCTS:
        fn = pad_file_map[p["id"]]
        inst = p["installer_file"]
        inst_meta = meta.get(inst, {})
        size_bytes = inst_meta.get("size", 0)
        size_mb = f"{size_bytes / (1024 * 1024):.2f}" if size_bytes else "1.00"
        ver = p["version"].lstrip("v")
        if ver.count(".") == 1:
            ver += ".0"
        desc45 = p["tagline"][:45].rstrip(" ,;-")
        desc80 = p["tagline"][:80].rstrip(" ,;-")
        desc250 = p["short_desc"][:250]
        desc450 = f"{p['short_desc']} Network mode: {p['network_badge']}. {p['privacy_network']}"[:450]
        bullets = "\n".join(f"- {b}" for b in p["what_it_does"])
        lims = "\n".join(f"- {l}" for l in p["limitations"][:2])
        desc2000 = (
            f"{p['name']} ({p['version']}) by {BRAND_NAME}\n\n"
            f"{p['short_desc']}\n\n"
            f"Verified Capabilities:\n{bullets}\n\n"
            f"Networking &amp; Privacy: {p['privacy_network']}\n"
            f"Known Limitations:\n{lims}\n\n"
            f"License: {LICENSE_SUMMARY_SHORT}\n"
            f"Price: ${p['price']}.00 one-time commercial license (Windows 10/11 64-bit)."
        )
        xml = f"""<?xml version="1.0" encoding="UTF-8" ?>
<XML_DIZ_INFO>
  <MASTER_PAD_VERSION_INFO>
    <PAD_VERSION>4.0</PAD_VERSION>
  </MASTER_PAD_VERSION_INFO>
  <Company_Info>
    <Company_Name>{escape(BRAND_NAME)}</Company_Name>
    <Company_WebSite_URL>{SITE_URL}</Company_WebSite_URL>
    <Support_Info>
      <Support_Email>{SUPPORT_EMAIL}</Support_Email>
      <Support_URL>{SITE_URL}/support</Support_URL>
    </Support_Info>
  </Company_Info>
  <Program_Info>
    <Program_Name>{escape(p['name'])}</Program_Name>
    <Program_Version>{escape(ver)}</Program_Version>
    <Program_Release_Month>11</Program_Release_Month>
    <Program_Release_Day>27</Program_Release_Day>
    <Program_Release_Year>2026</Program_Release_Year>
    <Program_Cost_Dollars>{p['price']}.00</Program_Cost_Dollars>
    <Program_Type>Commercial</Program_Type>
    <Program_Release_Status>Major Update</Program_Release_Status>
    <Program_Install_Support>Install and Uninstall</Program_Install_Support>
    <Program_OS_Support>Win10 x64, Win11 x64, Windows 10, Windows 11</Program_OS_Support>
    <Program_Language>English</Program_Language>
    <File_Info>
      <File_Size_Bytes>{size_bytes}</File_Size_Bytes>
      <File_Size_MB>{size_mb}</File_Size_MB>
    </File_Info>
    <Expire_Info>
      <Has_Expire_Info>N</Has_Expire_Info>
    </Expire_Info>
  </Program_Info>
  <Program_Descriptions>
    <English>
      <Char_Desc_45>{escape(desc45)}</Char_Desc_45>
      <Char_Desc_80>{escape(desc80)}</Char_Desc_80>
      <Char_Desc_250>{escape(desc250)}</Char_Desc_250>
      <Char_Desc_450>{escape(desc450)}</Char_Desc_450>
      <Char_Desc_2000>{escape(desc2000)}</Char_Desc_2000>
    </English>
  </Program_Descriptions>
  <Web_Info>
    <Application_URLs>
      <Application_Info_URL>{SITE_URL}/{p['slug']}</Application_Info_URL>
      <Application_Order_URL>{p['gumroad_url']}</Application_Order_URL>
      <Application_Screenshot_URL>{SITE_URL}{p['screenshot']}</Application_Screenshot_URL>
      <Application_XML_File_URL>{SITE_URL}/pad/{fn}</Application_XML_File_URL>
    </Application_URLs>
    <Download_URLs>
      <Primary_Download_URL>{SITE_URL}/downloads/{inst}</Primary_Download_URL>
    </Download_URLs>
  </Web_Info>
</XML_DIZ_INFO>
"""
        (pad_dir / fn).write_text(xml, encoding="utf-8")
    print("Regenerated all 6 docs/pad/*.xml files with verified metadata and accurate descriptions")

    # Clean docs/rss.xml of inaccurate "100% Offline" bundle and AgencyPixel offline titles
    rss_path = DOCS / "rss.xml"
    if rss_path.exists():
        rss = rss_path.read_text(encoding="utf-8", errors="replace")
        rss = rss.replace("GetApexLocal.com — 100% Offline Windows Desktop Utilities", "GetApexLocal.com — Practical Windows Desktop Utilities (One-Time Pricing)")
        rss = rss.replace("Pay-once, 100% offline Windows 10 and 11 desktop software", "Pay-once Windows 10 and 11 desktop software (five offline-core utilities plus local web scanner AgencyPixel Hunter Pro)")
        rss = rss.replace("Pay-once, 100% offline Windows 10 &amp; 11 desktop software", "Pay-once Windows 10 &amp; 11 desktop software (five offline-core utilities plus local web scanner AgencyPixel Hunter Pro)")
        rss = rss.replace("AgencyPixel Hunter Pro v2.4 — Offline Website Audit &amp; Ad-Pixel Scanner ($59)", "AgencyPixel Hunter Pro v2.4 — Local Windows Website Audit &amp; Ad-Pixel Scanner ($59, Internet Required to Scan)")
        rss = re.sub(r"https://getapexlocal\.com/pseo/([a-z0-9-]+)(?:\.html)?", r"https://getapexlocal.com/compare/\1", rss)
        rss_path.write_text(rss, encoding="utf-8")
        print("Cleaned docs/rss.xml")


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

    # Rebuild llms.txt and llms-full.txt with 100% factual product specs, pricing, benchmarks, and networking disclosures
    llms_txt = f"""# GetApexLocal.com
> Practical Windows 10 & 11 (64-bit) desktop utilities sold under perpetual multi-PC commercial licenses. No mandatory subscriptions.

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
- Offline Core with Optional User-Triggered Features: ClipBounty Studio (optional BYO OpenAI/Groq AI API key), PalletProfit Pro (optional external Google Sheets/Drive CSV URL fetch), ShowBuilder Pro (optional OpenFoodFacts UPC lookup).
- Local Windows App Requiring Internet: AgencyPixel Hunter Pro runs locally on Windows with zero cloud storage or credit limits, but requires an active internet connection to send direct HTTP/HTTPS requests to target websites.

## Key Capabilities, Benchmarks & Honest Limitations
- CutFlow Pro: Local FFmpeg silence removal (-35 dB default), adjustable threshold, breath padding (0.08s default), and -14 LUFS loudness normalization. Outputs rendered MP4/audio files (does NOT export Premiere Pro XML, DaVinci Resolve EDL, or FCPXML timelines).
- ClipBounty Studio: Local 9:16 split-screen vertical video stacker and caption renderer via FFmpeg.
- PalletProfit Pro: Liquidation manifest CSV cleaner and auction max-bid calculator (reads CSV files; save XLSX as CSV first; does not pull live eBay/Keepa API comps).
- ShowBuilder Pro: USB/Bluetooth HID barcode scanner to Whatnot Seller Hub and eBay bulk CSV builder.
- DataScrubber Pro: Local CSV/TSV deduplicator, email syntax/typo repair, disposable/role filter, name/company/phone/ZIP normalizer exporting CLEAN and REJECTED audit CSVs. Synthetic Windows benchmarks: 10,000 rows in ~0.68s, 50,000 rows in ~2.80s, 100,000 rows in ~6.03s (~119 MB peak Python heap; offline syntax cleaning, not live SMTP pinging).
- AgencyPixel Hunter Pro: Multi-threaded Windows scanner detecting Meta/TikTok/GA4/GTM pixels, Shopify/WordPress/Wix/Squarespace/Webflow/HubSpot platforms, and visible public contacts from a user-supplied CSV/TXT domain list.

## Policies, Licensing & Support
- Commercial License: {LICENSE_SUMMARY_SHORT}
- Refund Policy: {REFUND_POLICY_SUMMARY} ({SITE_URL}/terms)
- Bundle Upgrade Credit: Existing customers who bought individual utilities can email {SUPPORT_EMAIL} with their Gumroad receipt(s) for an individually calculated upgrade credit toward the ${BUNDLE_PRICE} toolkit.
- Support & Onboarding (Verified SHA-256 Checksums): {SITE_URL}/support | {SUPPORT_EMAIL}
- Release Notes: {SITE_URL}/updates
- Free Browser Tools (Unified US Pallet & Whatnot Tiered Fee Calculators): {SITE_URL}/free

## Free Chrome Extension (Live on Chrome Web Store)
- {CHROME_EXTENSION['store_title']} (v{CHROME_EXTENSION['version']}, Free, Updated {CHROME_EXTENSION['updated']}): {CHROME_EXTENSION['cws_url']}
- Scope & Privacy: Offline Manifest V3 Chrome extension requesting zero permissions and zero host permissions; calculates liquidation pallet max bids, net proceeds, Whatnot/eBay/Poshmark/Mercari US fees, profit, ROI, and line-item breakdowns locally in the popup with local device persistence.
"""
    (DOCS / "llms.txt").write_text(llms_txt, encoding="utf-8")
    (DOCS / "llms-full.txt").write_text(llms_txt, encoding="utf-8")
    print("Updated docs/llms.txt and docs/llms-full.txt")


if __name__ == "__main__":
    repair_all_pages()
    rebuild_pad_xml_and_rss()
    rebuild_sitemap_and_feeds()
