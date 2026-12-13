# -*- coding: utf-8 -*-
"""
Single source of truth for GetApexLocal.com site build.
All product capabilities, formats, requirements, and SHA-256 checksums are
verified directly from the desktop app source files and installers_meta.json.
All prices match verified live Gumroad checkout pages (Nov 27, 2026).
"""
import json
from html import escape

SITE_URL = "https://getapexlocal.com"
BRAND_NAME = "GetApexLocal"
DOMAIN_NAME = "GetApexLocal.com"
SUPPORT_EMAIL = "support@getapexlocal.com"
GA4_ID = "G-WQDDD9FCFY"
OG_IMAGE = f"{SITE_URL}/og-banner.svg"
LAST_UPDATED = "2026-11-27"

# Single Source of Truth Pricing (Verified against live Gumroad checkout Nov 27, 2026)
BUNDLE_PRICE = 179
INDIVIDUAL_TOTAL = 284
BUNDLE_SAVINGS = INDIVIDUAL_TOTAL - BUNDLE_PRICE  # $105
BUNDLE_URL = "https://apexlocallabs.gumroad.com/l/apex-pro-bundle"
AFFILIATE_URL = "https://apexlocallabs.gumroad.com/affiliates"

CHROME_EXTENSION = {
    "id": "pallet-max-bid",
    "store_id": "cjcmaccbglfahanbilpjijinimemhcfb",
    "name": "Pallet Max-Bid Calculator",
    "store_title": "Pallet Max-Bid Calculator by Apex Local Labs",
    "version": "1.0.0",
    "updated": "December 11, 2026",
    "cws_url": "https://chromewebstore.google.com/detail/pallet-max-bid-calculator/cjcmaccbglfahanbilpjijinimemhcfb",
    "short_desc": "Free offline Manifest V3 Chrome extension for liquidation pallet max-bid, freight, buyer's premium, Whatnot/eBay US fee, and target ROI calculations.",
    "screenshot_webp": "/assets/media/pallet-max-bid-extension.webp",
    "screenshot_png": "/assets/media/pallet-max-bid-extension.png",
    "breakdown_webp": "/assets/media/pallet-max-bid-extension-breakdown.webp",
    "breakdown_png": "/assets/media/pallet-max-bid-extension-breakdown.png",
}

REFUND_POLICY_TITLE = "30-Day Technical Compatibility Refund Policy"
REFUND_POLICY_SUMMARY = (
    "Every license is covered by our 30-day technical compatibility refund policy. "
    "Within 30 calendar days of purchase, if a utility fails to install, launch, or run its documented features on a supported 64-bit Windows 10 or Windows 11 PC, "
    "email support@getapexlocal.com with your Gumroad receipt and error details so our support team has an opportunity to resolve the technical issue. "
    "If a covered compatibility defect cannot be resolved under the policy, we issue a full 100% refund through Gumroad."
)

LICENSE_SUMMARY_SHORT = (
    "Perpetual commercial license covering the individual purchaser or purchasing business across multiple 64-bit Windows 10 and Windows 11 PCs owned or controlled by that same licensee. "
    "License rights are non-transferable and do not permit redistribution, reselling, sublicensing, or sharing installers with unrelated individuals, businesses, or third parties."
)

PRODUCTS = [
    {
        "id": "cutflow",
        "slug": "cutflow-pro",
        "name": "CutFlow Pro",
        "version": "v1.0",
        "price": 49,
        "audience": "video",
        "audience_label": "Video Creation",
        "workflow_label": "Silence & Audio Utility",
        "tagline": "Automatic local silence removal and -14 LUFS broadcast audio leveling for Windows.",
        "short_desc": "Remove silent pauses and normalize spoken audio locally on Windows using FFmpeg—no cloud uploads, per-minute credits, or recurring subscriptions.",
        "gumroad_url": "https://apexlocallabs.gumroad.com/l/cutflow-pro",
        "screenshot": "/assets/media/cutflow-hero-windows-v2.webp",
        "screenshot_alt": "CutFlow Pro Windows desktop interface showing silence threshold controls, breath padding, and -14 LUFS normalization",
        "demo_video": "/assets/media/cutflow-ui-demo.mp4",
        "installer_file": "CutFlow-Pro-Setup-1.0.0-x64.exe",
        "installer_size": "1.17 MB",
        "installer_sha256": "057575d4e6033f3e38c2309eb5770ea328b636c4d3f3e88e8d45e80f865a4228",
        "network_badge": "100% Offline",
        "network_class": "u-badge-offline",
        "who_for": [
            "YouTube educators, tutorial creators, and talking-head channels editing long raw recordings.",
            "Podcasters and course creators who want tighter pacing without manually slicing hundreds of pauses.",
            "Windows editors who prefer paying once instead of renting monthly cloud video tools."
        ],
        "problem": "Manual jump-cutting in a full NLE takes hours per long-form recording, while cloud silence removers force multi-gigabyte uploads, monthly subscriptions, or per-minute transcription fees.",
        "what_it_does": [
            "Detects silent segments using a customizable decibel threshold (default -35 dB) and minimum silence duration.",
            "Preserves natural breath padding (default 0.08s) before and after speech so jump cuts sound natural instead of clipped.",
            "Normalizes output audio to -14 LUFS loudness standard using FFmpeg loudnorm in one click.",
            "Strips camera EXIF and container metadata from exported files for creator privacy.",
            "Processes selected video or audio files locally on your Windows CPU (plus a pure-Python .wav fallback if FFmpeg is not yet installed)."
        ],
        "how_it_works": [
            "Choose a local video or audio file in CutFlow Pro.",
            "Adjust the silence threshold (dB), minimum pause length, and breath padding (seconds).",
            "Toggle -14 LUFS loudness normalization and metadata stripping if desired.",
            "Click Process to render tightened, ready-to-publish or ready-to-edit MP4/audio files directly next to your source file."
        ],
        "inputs": "Video: .mp4, .mov, .mkv, .avi, .webm, .flv — Audio: .wav, .mp3, .m4a, .aac, .flac, .ogg",
        "outputs": "Cut & loudness-normalized .mp4 video (H.264 libx264 / AAC) or cleaned audio files (*_CUTFLOW.<ext>) saved locally.",
        "requirements": "Windows 10 or Windows 11 (64-bit), 8 GB RAM recommended (16 GB for 4K sources), local FFmpeg/FFprobe on PATH (install free via winget install Gyan.FFmpeg; pure-Python .wav fallback included), SSD storage for source and exported renders.",
        "example_title": "Worked Example: 45-Minute Raw Screen Tutorial",
        "example_body": "A 45-minute talking-head coding tutorial with frequent thinking pauses typically contains 8 to 14 minutes of dead air. Running CutFlow Pro at -35 dB with 0.08s breath padding produces a tightened ~34-minute MP4 leveled to -14 LUFS locally—without uploading a 3 GB source file to a cloud server.",
        "limitations": [
            "Outputs rendered cut media files (.mp4 / audio)—it does NOT export Premiere Pro (.xml) or DaVinci Resolve (.fcpxml/.edl) timeline files.",
            "Uses FFmpeg CPU encoding (libx264); render speed depends on your Windows CPU cores and source resolution.",
            "Audio-level detection cuts based on dB loudness, not transcript semantics (it does not remove filler words like 'um' unless silent).",
            "Windows 10/11 64-bit only (no macOS or Linux build)."
        ],
        "privacy_network": "100% offline during media processing. CutFlow Pro makes zero background network calls, collects no telemetry, and never uploads your videos or audio. External links in the help ribbon open your browser only if you explicitly click them.",
        "faqs": [
            ("Does CutFlow Pro export Premiere Pro or DaVinci Resolve XML timelines?",
             "No. CutFlow Pro renders clean, tightened MP4 video or audio files directly via FFmpeg. You can publish the exported file immediately or drop the already-tightened MP4 onto any Premiere, DaVinci Resolve, or CapCut timeline."),
            ("How does CutFlow Pro compare to TimeBolt or Recut?",
             "TimeBolt ($17/mo, $97/yr, or $347 lifetime) and Recut ($99–$149 one-time) support XML timeline exports and macOS. CutFlow Pro ($49 one-time) focuses strictly on fast Windows local silence cutting and -14 LUFS normalization at a lower one-time price."),
            ("Will cutting pauses make my voice sound choppy?",
             "You control the silence threshold (dB), minimum pause duration, and natural breath padding (default 0.08s) so spoken phrases keep natural cadence instead of abrupt cuts."),
            ("Do I need an internet connection to use CutFlow Pro?",
             "No. After downloading from Gumroad and installing on Windows, CutFlow Pro runs completely offline with no account login or license server check.")
        ]
    },
    {
        "id": "clipbounty",
        "slug": "clipbounty-studio",
        "name": "ClipBounty Studio",
        "version": "v1.0",
        "price": 49,
        "audience": "video",
        "audience_label": "Video Creation",
        "workflow_label": "Short-Form Video Clipper",
        "tagline": "Local 9:16 vertical split-screen video stacker and short-form clip renderer for Windows.",
        "short_desc": "Stack primary video on top and gameplay/B-roll on bottom into 1080x1920 vertical Shorts with burned captions locally on Windows—no monthly cloud credit caps.",
        "gumroad_url": "https://apexlocallabs.gumroad.com/l/clipbounty-studio",
        "screenshot": "/assets/media/clipbounty-hero-windows-v2.webp",
        "screenshot_alt": "ClipBounty Studio Windows desktop interface for 9:16 split-screen vertical clip generation",
        "demo_video": "/assets/media/clipbounty-ui-demo.mp4",
        "installer_file": "ClipBounty-Pro-Setup-1.0.0-x64.exe",
        "installer_size": "3.06 MB",
        "installer_sha256": "042ea67c050a5b2491e0d5500c00b3131b2a8a856af7ae01f34232852a65ae8c",
        "network_badge": "Offline Core • Optional BYO AI API",
        "network_class": "u-badge-offline",
        "who_for": [
            "Short-form clippers repurposing podcasts, livestreams, and commentary into 9:16 vertical clips.",
            "Creators producing split-screen Shorts, Reels, and TikToks who hit monthly credit limits on cloud clipping platforms.",
            "Windows editors wanting local FFmpeg batch rendering with zero watermarks and one-time pricing."
        ],
        "problem": "Cloud clipping platforms like OpusClip charge $15–$29/month for capped processing minutes and expire free-tier exports, while building 9:16 split-screen layouts repeatedly by hand in desktop editors slows daily publishing.",
        "what_it_does": [
            "Combines a primary horizontal/vertical clip (top pane) with secondary gameplay or B-roll footage (bottom pane) into 1080x1920 (9:16) vertical MP4 outputs.",
            "Supports styled burned-in hook caption overlays (6 visual presets) via FFmpeg drawtext and .ass subtitle fallback.",
            "Renders locally via FFmpeg CPU encoding (libx264 / AAC) with zero watermarks or monthly minute caps.",
            "Includes optional bring-your-own-API-key hooks (OpenAI / Groq) to generate short 5-word hook text suggestions—completely optional and disabled unless you enter your own key (only a short text prompt is sent; never your video or audio files)."
        ],
        "how_it_works": [
            "Select your main source video and optional bottom-half B-roll/gameplay footage.",
            "Configure clip timing, split-screen layout, caption styling, and local export folder.",
            "Click Render to process 9:16 vertical MP4 clips directly on your Windows PC."
        ],
        "inputs": "Video: .mp4, .mov, .mkv, .webm; optional subtitle/JSON settings.",
        "outputs": "1080x1920 (9:16) vertical .mp4 video clips saved directly to your chosen Windows folder.",
        "requirements": "Windows 10 or Windows 11 (64-bit), 8 GB+ RAM recommended, local FFmpeg on PATH (install free via winget install Gyan.FFmpeg), multi-core CPU.",
        "example_title": "Worked Example: Repurposing a 60-Minute Stream Segment",
        "example_body": "Instead of uploading a 4 GB stream VOD to a credit-metered cloud clipper (which consumes 60 monthly credits in one upload), drop the local MP4 and a local B-roll file into ClipBounty Studio and render clean 1080x1920 split-screen vertical clips directly from your SSD.",
        "limitations": [
            "Does not include cloud social auto-posting, cloud team workspaces, or proprietary AI 'virality scoring' like OpusClip Pro.",
            "Optional AI text/caption helpers require you to supply your own OpenAI or Groq API key and internet access; core split-screen rendering requires neither.",
            "Does not guarantee social media views, reach, or monetization payouts—output performance depends on your source content and publishing strategy.",
            "Windows 10/11 64-bit only."
        ],
        "privacy_network": "Core video slicing, split-screen compositing, and FFmpeg rendering run 100% locally offline. Network connections occur ONLY if you explicitly use the optional URL downloader or enter your own OpenAI/Groq API key to generate a short hook text prompt (video and audio files are never uploaded to OpenAI or Groq).",
        "faqs": [
            ("Does ClipBounty Studio replace OpusClip completely?",
             "No—they solve different workflows. OpusClip ($15–$29/mo) is a cloud AI platform with automatic moment scoring, AI B-roll, and social scheduling. ClipBounty Studio ($49 one-time) is a local Windows 9:16 split-screen and caption renderer with no monthly credit limits."),
            ("Are there any watermarks or monthly export limits?",
             "No. Once purchased, you can render unlimited local MP4 clips with zero watermarks and zero per-minute credits."),
            ("Do I need an OpenAI or Groq API key to use it?",
             "No. Core split-screen stacking, trimming, and local rendering work offline without any API key. BYO API keys are strictly optional."),
            ("Does it require an NVIDIA GPU?",
             "No. ClipBounty Studio renders on standard multi-core Windows CPUs using local FFmpeg libx264.")
        ]
    },
    {
        "id": "palletprofit",
        "slug": "palletprofit-pro",
        "name": "PalletProfit Pro",
        "version": "v1.1.1",
        "price": 39,
        "audience": "reselling",
        "audience_label": "Reselling & Liquidation",
        "workflow_label": "Manifest Bid Analyzer",
        "tagline": "Liquidation manifest CSV cleaner and maximum safe bid analyzer for Windows resellers.",
        "short_desc": "Auto-detect columns, scrub broken rows, classify item conditions, and model net proceeds, freight, fees, and maximum bid on B-Stock, BULQ, and Amazon return manifests.",
        "gumroad_url": "https://apexlocallabs.gumroad.com/l/palletprofit-pro",
        "screenshot": "/assets/media/palletprofit-hero-v111-windows.webp",
        "screenshot_alt": "PalletProfit Pro Windows desktop interface analyzing liquidation pallet CSV manifests and safe auction bids",
        "demo_video": "/assets/media/palletprofit-ui-demo.mp4",
        "installer_file": "PalletProfit-Pro-Setup-1.1.1-x64.exe",
        "installer_size": "1.25 MB",
        "installer_sha256": "632af8a31461b7d116fb4b6b649bb9ce08badd53f3171bf1d9c3d24efd80e501",
        "network_badge": "Offline Core • Optional Sheet URL",
        "network_class": "u-badge-offline",
        "who_for": [
            "Liquidation pallet buyers bidding on B-Stock, Liquidation.com, BULQ, Direct Liquidation, and local bin-store auctions.",
            "eBay, Whatnot, and Flea Market resellers tired of rebuilding broken Excel formulas for every auction lot.",
            "Resellers who want supplier manifests and margin math kept private on their own PC."
        ],
        "problem": "Raw liquidation manifests arrive with inconsistent column headers, currency symbols, zero-value salvage lines, and inflated retail MSRPs. Overlooking freight, buyer's premium, damage loss, or marketplace fees leads to costly overbidding.",
        "what_it_does": [
            "Auto-detects common manifest columns (title, quantity, MSRP/unit retail, condition, SKU/UPC) across diverse liquidator CSV formats.",
            "Cleans messy formatting, strips broken characters, and classifies item conditions so salvage/damaged units do not inflate projected revenue.",
            "Calculates expected net proceeds, marketplace fees, freight impact, and target-ROI maximum bid ceilings.",
            "Exports clean, scrubbed CSV spreadsheets ready for records or downstream inventory prep in ShowBuilder Pro.",
            "Optionally fetches a public Google Sheets or Google Drive CSV link if you paste a manifest URL instead of opening a local CSV."
        ],
        "how_it_works": [
            "Open a local liquidation manifest .csv (or paste a public Google Sheets/Drive CSV link).",
            "Review auto-detected columns, condition classification, and recovery/fee/freight assumptions.",
            "Inspect your estimated net proceeds and maximum bid ceiling before placing your auction bid.",
            "Export the scrubbed CSV to your local PalletProfit_Exports folder."
        ],
        "inputs": "Local .csv manifest files (plus optional public Google Sheets / Google Drive CSV URLs).",
        "outputs": "Scrubbed & analyzed .csv manifest exports (*_SCRUBBED_*.csv) plus on-screen financial summary.",
        "requirements": "Windows 10 or Windows 11 (64-bit), 4 GB+ RAM, local CSV manifest files.",
        "example_title": "Worked Example: $5,000 MSRP Return Pallet (eBay US Standard)",
        "example_body": "At 35% resale recovery ($1,750 gross potential), 10% damage loss (-$175), 5% unsold inventory (-$78.75), eBay 13.25% commission (-$198.25) + 35 orders × $0.40 (-$14.00), Net Proceeds equal $1,284.00. With $220 freight and a 10% auction buyer's premium, the estimated maximum bid for a 100% ROI target is $383.64 (investing $383.64 bid + $38.36 buyer's premium + $220 freight = $642.00 total capital for $642.00 profit).",
        "limitations": [
            "Works on CSV manifests (if a liquidator provides only .xlsx or PDF, export/save as .csv first).",
            "Does not connect to live Amazon Keepa/eBay Terapeak sold-comp APIs—projected revenue depends on the recovery and loss assumptions you enter.",
            "Auction calculators provide estimates based on your assumptions; always verify actual freight quotes, buyer's premiums, and condition grades.",
            "Windows 10/11 64-bit only."
        ],
        "privacy_network": "Local CSV manifest parsing and calculations run 100% offline with zero telemetry. Internet access is used ONLY if you explicitly paste a Google Sheets or Google Drive URL to download a manifest.",
        "faqs": [
            ("How is PalletProfit Pro different from BStalker or PalletIQ?",
             "BStalker ($9.99–$49/mo) aggregates live auction feeds across marketplaces, and cloud AI manifest tools charge recurring fees per search. PalletProfit Pro ($39 one-time) is a local Windows CSV manifest cleaner and bid modeler with unlimited manifest runs."),
            ("Does it account for Whatnot's updated tiered fees?",
             "Yes—our companion free calculators on GetApexLocal.com and our reseller workflow model Whatnot's US category commissions (8% standard, 4% Coins & Money, plus rolling 4-week volume tiers) and separate 2.9% + $0.30 payment processing."),
            ("Can I open Excel .xlsx files directly?",
             "PalletProfit Pro reads standard .csv files. If your liquidator provides an .xlsx file, save it as CSV (UTF-8) in Excel or Google Sheets before opening."),
            ("Will my supplier manifests ever be uploaded to a cloud server?",
             "No. All local CSV processing happens exclusively inside your Windows PC.")
        ]
    },
    {
        "id": "showbuilder",
        "slug": "showbuilder-pro",
        "name": "ShowBuilder Pro",
        "version": "v1.0",
        "price": 49,
        "audience": "reselling",
        "audience_label": "Reselling & Liquidation",
        "workflow_label": "Barcode-to-CSV Prep",
        "tagline": "USB barcode scanner to Whatnot and eBay bulk CSV inventory builder for Windows.",
        "short_desc": "Scan physical item barcodes or import cleaned manifest CSVs to build properly formatted Whatnot Seller Hub and eBay bulk-upload CSV spreadsheets without manual row typing.",
        "gumroad_url": "https://apexlocallabs.gumroad.com/l/showbuilder-pro",
        "screenshot": "/assets/media/showbuilder-hero-windows-v2.webp",
        "screenshot_alt": "ShowBuilder Pro Windows desktop interface converting USB barcode scans into Whatnot and eBay bulk upload CSVs",
        "demo_video": "/assets/media/showbuilder-ui-demo.mp4",
        "installer_file": "ShowBuilder-Pro-Setup-1.0.0-x64.exe",
        "installer_size": "1.08 MB",
        "installer_sha256": "810e9e63b5de18740989d4e37fac855ec2c211051953e22b10e8abbbb8db458c",
        "network_badge": "Offline Core • Local UPC/ASIN Catalog",
        "network_class": "u-badge-offline",
        "who_for": [
            "Whatnot live sellers preparing 50 to 500+ show items before a scheduled stream.",
            "Liquidation resellers converting physical pallet stock into bulk Whatnot Seller Hub or eBay CSV listings.",
            "Sellers using standard USB/Bluetooth HID barcode scanners who want fast local catalog intake."
        ],
        "problem": "Whatnot's free native Seller Hub CSV uploader rejects entire batches when column headers or required values are mistyped, and typing hundreds of live-show lots one by one on mobile or in raw spreadsheets consumes hours before every stream.",
        "what_it_does": [
            "Captures rapid USB or Bluetooth HID barcode scans and builds structured item rows in real time.",
            "Maintains local custom barcode memory so repeat SKUs auto-fill instantly on future shows.",
            "Imports existing .csv manifests (such as scrubbed PalletProfit Pro exports) for fast editing.",
            "Exports clean, formatted Whatnot Seller Hub bulk upload .csv files and eBay bulk upload .csv files.",
            "Uses a built-in local UPC/ASIN catalog and local Windows profile storage so active show lists, custom edits, and pricing rules persist on your PC (with JSON backup export/import)."
        ],
        "how_it_works": [
            "Plug in any standard USB/Bluetooth barcode scanner (works like a keyboard) or import a local CSV manifest.",
            "Scan items, verify titles, quantities, categories, shipping profiles, and starting bids.",
            "Click Export Whatnot CSV or Export eBay CSV.",
            "Upload the generated .csv directly inside Whatnot Seller Hub (desktop web) or eBay Seller Hub."
        ],
        "inputs": "USB/Bluetooth HID barcode scanner input, manual item entry, or existing .csv files.",
        "outputs": "Formatted Whatnot Seller Hub bulk upload .csv and eBay bulk upload .csv files.",
        "requirements": "Windows 10 or Windows 11 (64-bit), 4 GB+ RAM; USB/Bluetooth barcode scanner optional (keyboard entry supported).",
        "example_title": "Worked Example: Prepping a 120-Lot Whatnot Liquidation Stream",
        "example_body": "Import your scrubbed manifest CSV from PalletProfit Pro or scan 120 physical items at your prep table. Set starting bids using our Whatnot US tiered fee calculator (modeling your 4-week volume tier + 2.9% + $0.30 processing), export one clean Whatnot CSV, and upload it directly in Whatnot Seller Hub on desktop.",
        "limitations": [
            "Generates bulk-upload CSV files—it does not connect via private API to auto-publish live listings (Whatnot does not provide an open public listing API).",
            "Does not host product photos; if you include image URLs in Whatnot CSVs, they must be publicly accessible https:// URLs.",
            "Barcode lookup checks your active show list and the built-in local UPC/ASIN catalog; unrecognized codes are added immediately as inline-editable rows stored in your local Windows profile rather than querying an external cloud database.",
            "Always verify your Whatnot Seller Hub category and shipping profile names match Whatnot's current template tab."
        ],
        "privacy_network": "Manifest parsing, barcode scanning against the built-in local UPC/ASIN catalog, local Windows profile storage, and CSV/Run-Sheet exports run locally on your PC without uploading your inventory files. May fetch web fonts when online; works fully offline without them.",
        "faqs": [
            ("Why use ShowBuilder Pro if Whatnot's native CSV upload is free?",
             "Whatnot's native Seller Hub CSV upload IS free—ShowBuilder Pro is the desktop intake station that builds those strict CSV files rapidly from a USB barcode scanner or pallet manifest so you don't hand-edit spreadsheets before every show."),
            ("Does ShowBuilder Pro cross-list live to Poshmark/Mercari like Vendoo or List Perfectly?",
             "No. Vendoo and List Perfectly are monthly cloud cross-listing platforms with browser extensions for multiple marketplaces. ShowBuilder Pro ($49 one-time) is a focused local Windows barcode-to-CSV builder for Whatnot and eBay."),
            ("Do I need a special barcode scanner?",
             "No. Any standard USB or Bluetooth HID barcode scanner that types digits + Enter works out of the box, or you can type/import CSVs without a scanner."),
            ("What Whatnot fee rates should I use when setting starting bids?",
             "US sellers start at 8% commission on most categories (4% on Coins & Money), scaling down by rolling 4-week sales volume, plus 2.9% + $0.30 payment processing on total buyer payment (item + shipping + tax). Use our free Whatnot Fee Calculator to check your exact tier.")
        ]
    },
    {
        "id": "datascrubber",
        "slug": "datascrubber-pro",
        "name": "DataScrubber Pro",
        "version": "v1.0",
        "price": 39,
        "audience": "data-agency",
        "audience_label": "Data & Agency Work",
        "workflow_label": "CSV Lead Hygiene",
        "tagline": "100% offline Windows CSV & TSV cleaner, deduplicator, and lead normalizer.",
        "short_desc": "Deduplicate 50,000+ CSV/TSV rows, strip invisible whitespace and broken encoding artifacts, normalize names/companies/phones, validate email syntax, and split clean vs. rejected audit CSVs locally.",
        "gumroad_url": "https://apexlocallabs.gumroad.com/l/datascrubber-pro",
        "screenshot": "/assets/media/datascrubber-hero-windows-v2.webp",
        "screenshot_alt": "DataScrubber Pro Windows desktop interface deduplicating CSV lead lists and normalizing emails and phone numbers offline",
        "demo_video": "/assets/media/datascrubber-ui-demo.mp4",
        "installer_file": "DataScrubber-Pro-Setup-1.0.0-x64.exe",
        "installer_size": "1.25 MB",
        "installer_sha256": "458053a109503a5f0ecd148eeaa785c910928967b24023eb7e5fa733fea8328a",
        "network_badge": "100% Offline",
        "network_class": "u-badge-offline",
        "who_for": [
            "Outbound agencies, rev-ops analysts, and CRM admins preparing lead lists for HubSpot, GoHighLevel, Instantly, or Smartlead.",
            "E-commerce operators cleaning large customer, order, or supplier CSV/TSV exports that lag in Excel.",
            "Teams handling sensitive customer spreadsheets under strict privacy rules where cloud uploads are prohibited."
        ],
        "problem": "Raw scraped lists and CRM exports contain duplicate emails, inconsistent casing, trailing whitespace, broken UTF-8 characters, malformed email strings, and unformatted phone numbers—causing CRM import errors and wasted paid SMTP verification credits.",
        "what_it_does": [
            "Removes exact and case-insensitive duplicate email/contact rows locally in RAM.",
            "Validates email syntax and classifies malformed, role-based, or invalid entries into a separate audit file.",
            "Strips invisible characters, extra whitespace, and common encoding corruption.",
            "Applies smart proper-casing to contact names and normalizes company names and phone numbers.",
            "Exports TWO CSV files every run: a ready-to-import CLEAN CSV and a transparent REJECTED audit CSV so you never lose track of removed rows."
        ],
        "how_it_works": [
            "Select any local .csv, .tsv, or delimited .txt file.",
            "Choose your cleaning rules (deduplication, email syntax & typo repair, burner/role filter, name/company normalization, phone formatting).",
            "Run the local scrub—in synthetic Windows benchmarks, DataScrubber Pro processed 10,000 rows in ~0.7s, 50,000 rows in ~2.8s, and 100,000 rows in ~6.0s (~119 MB peak Python heap; actual speed depends on hardware and columns).",
            "Open your CLEAN CSV for CRM import and review the REJECTED CSV audit log."
        ],
        "inputs": "Local .csv, .tsv, and delimited .txt files.",
        "outputs": "Two local .csv files per run saved to DataScrubber_Exports (or your chosen folder): *_CLEAN_<timestamp>.csv and *_REJECTED_<timestamp>.csv.",
        "requirements": "Windows 10 or Windows 11 (64-bit), 4 GB+ RAM (8 GB+ recommended for 100,000+ row files).",
        "example_title": "Worked Example: Pre-Cleaning a 50,000-Row Outbound Lead Export",
        "example_body": "In local synthetic testing on Windows, DataScrubber Pro scrubbed a 50,000-row dirty lead CSV (5.72 MB) in ~2.8 seconds (~60 MB peak Python heap) and a 100,000-row CSV (11.45 MB) in ~6.0 seconds (~119 MB peak Python heap) with zero errors—stripping duplicates, malformed addresses, burner domains, and blank rows before you spend paid SMTP verification credits.",
        "limitations": [
            "Performs 100% offline syntax, format, and deduplication cleaning—it does NOT perform live MX/SMTP server pinging or mailbox existence checks (use a dedicated SMTP verifier after local pre-cleaning if you need deliverability pinging).",
            "For complex multi-table joins, pivot transforms, or scripting pipelines, OpenRefine (free, open-source) or Easy Data Transform ($99–$198) offer broader general-purpose data wrangling.",
            "Windows 10/11 64-bit only."
        ],
        "privacy_network": "100% offline. Zero network imports, zero telemetry, zero cloud uploads. Your customer and prospect CSV files never leave your Windows computer.",
        "faqs": [
            ("Does DataScrubber Pro replace NeverBounce or ZeroBounce?",
             "No—it complements them. NeverBounce and ZeroBounce perform live SMTP mailbox verification over the internet and charge per row. DataScrubber Pro cleans, deduplicates, normalizes, and filters broken syntax offline first so you don't waste verification credits on duplicate or malformed rows."),
            ("How does DataScrubber Pro compare to OpenRefine?",
             "OpenRefine is 100% free and open-source and is great for complex custom GREL data transformations, though it has a steeper learning curve and runs via a local browser server. DataScrubber Pro ($39 one-time) is a fast, turnkey Windows GUI focused specifically on repetitive CSV/lead cleaning with clean + rejected audit exports."),
            ("Is there a row limit?",
             "No artificial row limits or credit caps. Practical capacity depends on your Windows PC's available RAM."),
            ("Does DataScrubber Pro send any data over the internet?",
             "Never. It has zero network functionality during file processing.")
        ]
    },
    {
        "id": "agencypixel",
        "slug": "agencypixel-hunter",
        "name": "AgencyPixel Hunter Pro",
        "version": "v2.4.0",
        "price": 59,
        "audience": "data-agency",
        "audience_label": "Data & Agency Work",
        "workflow_label": "Agency Pixel Scanner",
        "tagline": "Multi-threaded Windows desktop ad-pixel, CMS, and public contact scanner for agencies.",
        "short_desc": "Load a CSV or TXT list of business domains on Windows, scan live websites directly from your PC to detect Meta/TikTok/Google pixels, CMS platforms, and visible contact info, and export an enriched CSV—no monthly BuiltWith or Wappalyzer subscriptions.",
        "gumroad_url": "https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro",
        "screenshot": "/assets/media/agencypixel-hero-windows-v2.webp",
        "screenshot_alt": "AgencyPixel Hunter Pro Windows desktop interface scanning business websites for Meta Pixel, TikTok Pixel, GA4, and CMS platforms",
        "demo_video": "/assets/media/agencypixel-ui-demo.mp4",
        "installer_file": "AgencyPixel-Hunter-Pro-Setup-2.4.0.exe",
        "installer_size": "1.81 MB",
        "installer_sha256": "9f461399f52650d24318c06b1a0d1d9e969e0a7308cce1fe65f176fa48111a01",
        "network_badge": "Local PC App • Internet Required to Scan",
        "network_class": "u-badge-online",
        "who_for": [
            "Paid-ads freelancers, local SEO consultants, and boutique marketing agencies qualifying prospect lists.",
            "Outbound teams who already have a CSV/TXT list of target business domains and want to check installed ad pixels and CMS stacks without paying $149–$495/month.",
            "Agencies that want prospect lists and enriched CSV exports stored locally on their own machine."
        ],
        "problem": "Enterprise technographic databases like BuiltWith ($295–$495+/mo) and Wappalyzer ($149–$450+/mo) are priced for large sales organizations, while checking hundreds of prospect sites manually in a browser extension wastes hours.",
        "what_it_does": [
            "Reads a local .csv or .txt list of business URLs/domains and scans public web pages concurrently from your Windows PC.",
            "Detects installed marketing pixels & analytics tags in page markup: Meta/Facebook Pixel, Google Analytics (GA4), Google Tag Manager (GTM), and TikTok Pixel.",
            "Identifies common website platforms/CMS: Shopify, WordPress, Wix, Squarespace, Webflow, and HubSpot.",
            "Extracts publicly visible email addresses and social profile links (such as Instagram handles) directly from scanned pages.",
            "Exports an enriched .csv spreadsheet locally with zero per-domain credit charges."
        ],
        "how_it_works": [
            "Prepare a .csv or .txt file containing the business websites you want to audit.",
            "Load the file into AgencyPixel Hunter Pro on a Windows PC with an active internet connection.",
            "Start the multi-threaded scan and watch live progress in the desktop console.",
            "Export the enriched .csv with detected pixels, CMS flags, and public contact links."
        ],
        "inputs": "Local .csv or .txt files containing target website domains/URLs.",
        "outputs": "Enriched .csv report with pixel flags, CMS/platform detection, and extracted public contact details.",
        "requirements": "Windows 10 or Windows 11 (64-bit), active internet connection (required to fetch target websites), 4 GB+ RAM.",
        "example_title": "Worked Example: Qualifying a 500-Domain Local E-Commerce List",
        "example_body": "Drop a CSV of 500 regional Shopify or WordPress stores into AgencyPixel Hunter Pro. The scanner flags which sites have Shopify + GA4 installed but are missing a Meta Pixel or TikTok Pixel—giving your agency factual, verifiable audit observations for outreach instead of generic pitches.",
        "limitations": [
            "REQUIRES AN ACTIVE INTERNET CONNECTION: AgencyPixel Hunter Pro runs locally on your PC (no Apex cloud servers or per-credit billing), but it MUST connect over the internet to download and inspect each target website's public HTML.",
            "Not a hosted global lead database like BuiltWith or Apollo—you supply your own list of domains to scan.",
            "Inspects public HTTP/HTTPS page source; sites protected by strict bot firewalls, heavy client-side JS-only tag loaders, or server-side-only Conversions API tracking may not expose pixels in static HTML.",
            "Does not guarantee outreach reply rates or client bookings; always follow applicable outreach laws (CAN-SPAM, GDPR, etc.)."
        ],
        "privacy_network": "Requires internet connectivity to send direct HTTP/HTTPS GET requests from your Windows PC to the target websites in your CSV. Your input lists and enriched CSV exports stay strictly on your local disk—nothing is uploaded to GetApexLocal servers.",
        "faqs": [
            ("Is AgencyPixel Hunter Pro offline software?",
             "No—let's be completely transparent. It is a local Windows desktop application (no cloud account, no per-credit fees, and your CSV files stay on your PC), but it REQUIRES an active internet connection to fetch and scan live target websites."),
            ("Does AgencyPixel Hunter Pro replace BuiltWith or Wappalyzer completely?",
             "No. BuiltWith ($295+/mo) and Wappalyzer ($149+/mo) maintain massive pre-indexed global databases of millions of sites, historical tech timelines, and enterprise CRM APIs. AgencyPixel Hunter Pro ($59 one-time) is a focused local scanner for auditing domain lists you already have."),
            ("Can it detect server-side Meta Conversions API (CAPI) or tags hidden behind Cloudflare challenges?",
             "It detects public client-side pixel and CMS signatures in fetched HTML/script markup. Server-side-only tracking or sites that block automated HTTP requests cannot be read from public HTML alone."),
            ("Are there per-domain lookup credits or monthly limits?",
             "No. You pay $59 once and can scan your own lists without per-lookup credit charges.")
        ]
    }
]

PRODUCTS_BY_ID = {p["id"]: p for p in PRODUCTS}

AUDIENCES = [
    {
        "id": "video",
        "title": "Video Creation",
        "subtitle": "Tighten long recordings and render 9:16 vertical split-screen clips locally on Windows without monthly cloud render credits.",
        "group_badge": "CutFlow Offline • ClipBounty Offline Core",
        "products": ["cutflow", "clipbounty"]
    },
    {
        "id": "reselling",
        "title": "Reselling & Liquidation",
        "subtitle": "Clean liquidation manifests, model accurate max bids before auction close, and prep Whatnot & eBay bulk CSVs from a barcode scanner.",
        "group_badge": "Offline Core • Optional Sheet URL / Local UPC",
        "products": ["palletprofit", "showbuilder"]
    },
    {
        "id": "data-agency",
        "title": "Data & Agency Work",
        "subtitle": "Scrub and deduplicate 50,000+ row CSVs offline, and scan live prospect domain lists from your Windows PC (internet required) for ad pixels and CMS platforms.",
        "group_badge": "DataScrubber Offline • AgencyPixel Online Scanning",
        "products": ["datascrubber", "agencypixel"]
    }
]

def render_head(title, description, canonical_path, extra_head="", jsonld_graph=None, robots="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1"):
    canonical_url = SITE_URL + canonical_path
    ld_html = ""
    if jsonld_graph:
        ld_obj = {"@context": "https://schema.org", "@graph": jsonld_graph}
        ld_html = f'<script type="application/ld+json">\n{json.dumps(ld_obj, indent=2)}\n</script>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <meta name="author" content="{BRAND_NAME}">
  <meta name="robots" content="{robots}">
  <meta name="theme-color" content="#080d17">
  <meta name="google-site-verification" content="XPL5lagliUJ9nubgveZVSSllqgfhy2aOAaixmYM0_dQ">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="manifest" href="/manifest.webmanifest">
  <link rel="canonical" href="{canonical_url}">
  <link rel="alternate" type="application/rss+xml" title="{BRAND_NAME} RSS Feed" href="{SITE_URL}/rss.xml">
  <link rel="alternate" type="text/plain" href="/llms.txt" title="AI &amp; LLM Context">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical_url}">
  <meta property="og:image" content="{OG_IMAGE}">
  <meta property="og:site_name" content="{BRAND_NAME}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{escape(title)}">
  <meta name="twitter:description" content="{escape(description)}">
  <meta name="twitter:image" content="{OG_IMAGE}">
  <link rel="stylesheet" href="/assets/unified.css?v=20261212">
  <script defer src="/site-config.js"></script>
  {ld_html}
  {extra_head}
</head>"""

def render_header_ext_cta():
    return f"""<a class="u-header-ext-cta" data-extension="pallet-max-bid" href="{CHROME_EXTENSION['cws_url']}" target="_blank" rel="noopener" aria-label="Get Chrome Extension · Free">
      <svg class="u-header-ext-icon" viewBox="0 0 24 24" width="17" height="17" fill="none" aria-hidden="true">
        <circle cx="12" cy="12" r="11" fill="#ffffff"></circle>
        <path d="M2.77 6.01A11 11 0 0 1 21.80 7.00H12.00A5 5 0 0 0 7.67 14.50Z" fill="#EA4335"></path>
        <path d="M21.80 7.00A11 11 0 0 1 11.43 22.99L16.33 14.50A5 5 0 0 0 12.00 7.00Z" fill="#FBBC05"></path>
        <path d="M11.43 22.99A11 11 0 0 1 2.77 6.01L7.67 14.50A5 5 0 0 0 16.33 14.50Z" fill="#34A853"></path>
        <circle cx="12" cy="12" r="5" fill="#ffffff"></circle>
        <circle cx="12" cy="12" r="3.9" fill="#1A73E8"></circle>
      </svg>
      <span class="u-header-ext-full">Get Chrome Extension &middot; Free</span>
      <span class="u-header-ext-compact" aria-hidden="true">Extension &middot; Free</span>
    </a>"""


def render_header(active=""):
    def aria(k): return ' aria-current="page"' if active == k else ''
    return f"""<body>
<a class="skip-link" href="#main-content">Skip to main content</a>
<header class="u-header">
  <div class="u-header-inner">
    <a class="u-logo" href="/">
      <span class="u-logo-mark" aria-hidden="true">A</span>
      <span>GetApexLocal</span>
    </a>
    <nav id="primary-nav" class="u-nav-links" aria-label="Main Navigation">
      <a href="/#products"{aria('products')}>Products</a>
      <a href="/free"{aria('free')}>Free Tools</a>
      <a href="/compare/"{aria('compare')}>Comparisons</a>
      <a href="/support"{aria('support')}>Support &amp; Docs</a>
      <a href="/updates"{aria('updates')}>Updates</a>
      <a href="/partners"{aria('partners')}>Affiliates</a>
      <a class="u-nav-cta" data-product="bundle" href="{BUNDLE_URL}" target="_blank" rel="noopener">All-6 Toolkit (${BUNDLE_PRICE})</a>
    </nav>
    <div class="u-header-actions">
      {render_header_ext_cta()}
      <button type="button" class="u-mobile-menu-btn" aria-expanded="false" aria-controls="primary-nav" onclick="toggleMobileNav(this)">Menu ☰</button>
    </div>
  </div>
</header>"""

def render_chrome_extension_card(context="tools"):
    secondary_btn = (
        '<a class="u-btn u-btn-secondary u-btn-sm" href="/support#extension-support">Extension Support &amp; FAQ</a>'
        if context == "calculator"
        else '<a class="u-btn u-btn-secondary u-btn-sm" href="/tools/pallet-bid-calculator/">Open Web Calculator &rarr;</a>'
    )
    ext = CHROME_EXTENSION
    lb_args = ", ".join(
        escape(json.dumps(v))
        for v in (
            ext["screenshot_png"],
            ext["name"],
            f"Chrome Extension v{ext['version']} (Free)",
            ext["short_desc"],
            ext["cws_url"],
            "Add to Chrome — Free",
        )
    )
    return f"""<div class="u-card" style="border-color:rgba(16,185,129,0.38);">
  <div class="u-grid-2" style="align-items:center;gap:24px;">
    <div class="u-card-media" style="margin-bottom:0;" role="button" tabindex="0"
         aria-label="Inspect full {escape(ext['name'])} Chrome extension screenshot"
         onclick="openUiLightbox({lb_args})"
         onkeydown="if(event.key==='Enter'||event.key===' '){{event.preventDefault();this.click();}}">
      <img src="{ext['screenshot_webp']}" alt="{escape(ext['store_title'])} Chrome extension popup showing liquidation max-bid calculator and inputs" loading="lazy" decoding="async" width="1280" height="800">
      <span class="u-zoom-hint">Inspect Extension UI</span>
    </div>
    <div>
      <div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:10px;">
        <span class="u-badge-offline">Chrome Web Store • Free (v{escape(ext['version'])})</span>
        <span class="u-badge-subtle">Zero Permissions • Offline MV3</span>
      </div>
      <h3 style="margin-bottom:8px;">{escape(ext['name'])} — Free Chrome Extension</h3>
      <p style="font-size:0.93rem;">Run the exact same unified GetApexLocal US financial model directly from your Chrome toolbar before a liquidation auction timer runs out.</p>
      <ul class="u-list" style="margin-bottom:14px;">
        <li>100% offline Manifest V3 popup with zero permissions and zero network calls</li>
        <li>Models eBay US, Whatnot US (6 categories &times; 7 rolling 4-week tiers), Poshmark, Mercari &amp; Custom fees</li>
        <li>Computes Max Safe Bid, Net Proceeds, Profit, ROI, and line-item breakdown with local persistence</li>
      </ul>
      <div class="u-btn-row">
        <a class="u-btn u-btn-primary u-btn-sm" data-extension="pallet-max-bid" href="{ext['cws_url']}" target="_blank" rel="noopener">Add to Chrome (Free) &rarr;</a>
        {secondary_btn}
      </div>
    </div>
  </div>
</div>"""


def render_footer():
    return f"""<footer class="u-footer">
  <div class="u-container">
    <div class="u-footer-grid">
      <div>
        <a class="u-logo" href="/" style="margin-bottom:12px;">
          <span class="u-logo-mark" aria-hidden="true">A</span>
          <span>GetApexLocal</span>
        </a>
        <p style="font-size:0.88rem;color:var(--text-muted);margin-bottom:12px;">
          Practical Windows 10/11 desktop software for video creators, resellers, and data/agency operators. One-time commercial licenses. No mandatory subscriptions.
        </p>
        <p style="font-size:0.84rem;color:var(--text-muted);margin:0;">
          Support: <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>
        </p>
      </div>
      <div class="u-footer-col">
        <h3>Video &amp; Reselling</h3>
        <ul>
          <li><a href="/cutflow-pro">CutFlow Pro (${PRODUCTS_BY_ID['cutflow']['price']})</a></li>
          <li><a href="/clipbounty-studio">ClipBounty Studio (${PRODUCTS_BY_ID['clipbounty']['price']})</a></li>
          <li><a href="/palletprofit-pro">PalletProfit Pro (${PRODUCTS_BY_ID['palletprofit']['price']})</a></li>
          <li><a href="/showbuilder-pro">ShowBuilder Pro (${PRODUCTS_BY_ID['showbuilder']['price']})</a></li>
        </ul>
      </div>
      <div class="u-footer-col">
        <h3>Data &amp; Agency</h3>
        <ul>
          <li><a href="/datascrubber-pro">DataScrubber Pro (${PRODUCTS_BY_ID['datascrubber']['price']})</a></li>
          <li><a href="/agencypixel-hunter">AgencyPixel Hunter (${PRODUCTS_BY_ID['agencypixel']['price']})</a></li>
          <li><a href="/#toolkit">Complete 6-Tool Toolkit (${BUNDLE_PRICE})</a></li>
          <li><a href="/compare/">Software Comparisons</a></li>
        </ul>
      </div>
      <div class="u-footer-col">
        <h3>Free Tools &amp; Guides</h3>
        <ul>
          <li><a href="/free">All Free Browser Tools</a></li>
          <li><a href="/tools/pallet-bid-calculator/">Pallet Max-Bid Calculator</a></li>
          <li><a data-extension="pallet-max-bid" href="{CHROME_EXTENSION['cws_url']}" target="_blank" rel="noopener">Chrome Extension (Pallet Max-Bid)</a></li>
          <li><a href="/ebay-whatnot-fee-calculator">Whatnot &amp; eBay Fee Calculator</a></li>
          <li><a href="/b-stock-manifest-guide">B-Stock Manifest Guide</a></li>
          <li><a href="/clean-large-csv-guide">Large CSV Cleaning Guide</a></li>
        </ul>
      </div>
      <div class="u-footer-col">
        <h3>Support &amp; Trust</h3>
        <ul>
          <li><a href="/support">Installation &amp; Onboarding</a></li>
          <li><a href="/updates">Release Notes &amp; Updates</a></li>
          <li><a href="/about">About GetApexLocal</a></li>
          <li><a href="/partners">Affiliate Program (50%)</a></li>
          <li><a href="/contact">Contact Support</a></li>
          <li><a href="/terms">Terms &amp; 30-Day Refund Policy</a></li>
          <li><a href="/privacy-policy">Privacy Policy</a></li>
        </ul>
      </div>
    </div>
    <div class="u-footer-more-tools" style="display:flex;flex-wrap:wrap;align-items:center;gap:8px 16px;padding:12px 0;margin-top:20px;border-top:1px solid var(--border);font-size:0.84rem;color:var(--text-muted);">
      <span style="font-weight:600;color:var(--text-secondary);">More Local Tools:</span>
      <a href="https://kblimit.com" target="_blank" rel="noopener">KBLimit</a>
      <span aria-hidden="true">&middot;</span>
      <a href="https://prdproof.com" target="_blank" rel="noopener">PRDProof</a>
    </div>
    <div class="u-footer-bottom">
      <span>© 2026 {DOMAIN_NAME}. All Rights Reserved.</span>
      <span>Windows 10/11 (64-bit) Desktop Utilities • Checkout &amp; delivery via Gumroad</span>
    </div>
  </div>
</footer>
</body>
</html>"""
