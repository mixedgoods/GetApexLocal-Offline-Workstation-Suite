# Complete 6-Tool Bundle — Final Gumroad Replacement Listing

- **Product URL:** `https://apexlocallabs.gumroad.com/l/apex-pro-bundle`
- **Checkout Product Code:** `nvaeer`
- **Existing Title (Preserved):** `The Ultimate Creator, Reseller & Agency 6-Tool Pro Bundle`
- **Price (Preserved):** `$179` one-time (`$284` combined individual value — Save `$105`)
- **Formatting Note for Gumroad:** Paste using Gumroad's rich-text headings/bullets (avoid raw `###` or `---` markdown characters, which Gumroad displays literally on public pages).

---

## Gumroad Short Summary Field (Ready to Paste)

Stop paying mandatory monthly SaaS subscriptions. Get all 6 Windows 10 & 11 (64-bit) desktop utilities ($284 combined value) for one $179 payment—two 100% offline tools, three offline-core utilities with optional network features, plus our local web scanner AgencyPixel Hunter Pro.

---

## Complete Gumroad Description (Ready to Paste)

Stop renting your everyday desktop tools. The **Apex Local Labs Complete 6-Tool Pro Bundle** brings together all six **64-bit Windows 10 & Windows 11** desktop utilities built for video creators, liquidation resellers, and B2B data/agency operators—for a **single $179 payment** instead of **$284** purchased individually (**save $105**), with **no mandatory monthly subscriptions**.

Who This Bundle Is Built For
- Video creators, educators, podcasters, and short-form clippers who want local Windows FFmpeg rendering without monthly cloud minute limits.
- Liquidation pallet buyers and Whatnot/eBay resellers who want faster manifest cleanup, conservative bid math, and barcode-to-CSV show prep.
- Marketing freelancers, rev-ops analysts, and agencies who clean large lead spreadsheets offline and audit client prospect lists directly from their own Windows PC.

Why One Bundle Solves Six Recurring Bottlenecks
Most creator, reseller, and outbound stacks force you to juggle separate $15–$295/month web subscriptions that throttle exports by credits or upload your working files to third-party servers. Apex Local Labs focuses each utility on one clear desktop job so your source videos, supplier manifests, and lead CSVs stay on your Windows machine.

What Is Included ($284 Combined Value — Yours for $179)

1. CutFlow Pro v1.0 ($49 Value) — 100% Offline
Automatic decibel-threshold silence removal and -14 LUFS loudness normalization for talking-head videos, tutorials, and podcasts.
- Configurable silence threshold (default -35 dB), minimum pause duration (default 0.40s), and natural breath padding (default 0.08s).
- Optional -14 LUFS broadcast loudness leveling and camera EXIF/container metadata stripping via local FFmpeg (CPU libx264/AAC), plus a pure-Python .wav fallback when FFmpeg is not yet installed.
- Inputs: .mp4, .mov, .mkv, .avi, .webm, .flv, .wav, .mp3, .m4a, .aac, .flac, .ogg.
- Outputs: Tightened, ready-to-publish or ready-to-edit local video/audio files (*_CUTFLOW.<ext>).
- Scope Note: Renders finished cut media files; does not export Premiere Pro (.xml), DaVinci Resolve (.edl), or Final Cut Pro (.fcpxml) timeline interchange files.

2. ClipBounty Studio v1.0 ($49 Value) — Offline Core + Optional User-Triggered Network Features
Local 9:16 vertical split-screen stacker and short-form clip renderer for Shorts, Reels, and TikToks.
- Stacks primary footage (top) and optional gameplay/B-roll (bottom) into 1080×1920 (9:16) vertical .mp4 clips using local FFmpeg CPU rendering (libx264/AAC), with 6 burned-in hook caption overlay presets, -14 LUFS leveling, metadata stripping, and optional custom handle watermark—zero watermarks from Apex Local Labs and zero monthly minute caps.
- Networking Note: Core slicing, compositing, caption burning, and rendering run offline with zero API keys. Network traffic occurs only if you explicitly trigger the optional URL downloader or enter your own OpenAI/Groq API key to generate a short hook text suggestion (only a short text prompt is sent to OpenAI/Groq—never your video or audio files).

3. PalletProfit Pro v1.1.1 ($39 Value) — Offline Core + Optional Public Spreadsheet URL
Liquidation manifest CSV cleaner and maximum safe bid analyzer for B-Stock, BULQ, Direct Liquidation, and Amazon return buyers.
- Auto-detects manifest columns (MSRP, quantity, condition, SKU, title), cleans messy HTML/formatting, drops salvage/damaged and zero-price rows, applies condition weighting, merges duplicate SKUs, models expected net proceeds, marketplace fees, freight, breakeven bid, and target-ROI maximum bid, and exports non-overwriting scrubbed CSVs (*_SCRUBBED_*.csv).
- Networking & Scope Note: Local CSV processing runs offline. Internet is used only if you explicitly paste a public Google Sheets, Google Drive, Dropbox, GitHub, or web CSV URL to fetch a manifest. Does not pull live eBay Terapeak, Keepa, or proprietary liquidator pricing comps.

4. ShowBuilder Pro v1.0 ($49 Value) — Offline Core + Optional Public UPC Lookup
Desktop barcode-to-CSV inventory prep station for Whatnot and eBay sellers.
- Captures rapid USB or Bluetooth HID barcode scans (keyboard + Enter), supports manual item entry and CSV import, maintains local custom barcode memory (custom_upc_memory.json) alongside 30 built-in sample retail UPCs, and exports formatted Whatnot Seller Hub bulk-upload .csv and eBay Seller Hub bulk-upload .csv spreadsheets.
- Networking & Scope Note: Inventory queue editing, local barcode memory, and CSV exports run offline. Scanning an unrecognized 8+ digit numeric barcode triggers an optional 2-second lookup to world.openfoodfacts.org (primarily consumer packaged goods) that degrades gracefully offline. Generates bulk-upload CSVs—does not auto-publish via live marketplace APIs.

5. DataScrubber Pro v1.0 ($39 Value) — 100% Offline
Local Windows CSV, TSV, and delimited TXT lead cleaner, deduplicator, and contact normalizer.
- Six active modules: smart deduplication (Email OR Phone, Email Only, Phone Only, Exact Row), email syntax validation with common domain typo repair (e.g., gmial.com → gmail.com), disposable/burner and role-based inbox filtering, US 10-digit phone standardization (+1XXXXXXXXXX, (XXX) XXX-XXXX, XXX-XXX-XXXX, or digits) with extension splitting (Phone_Ext), smart proper-casing for names/titles/cities and legal suffix normalization, and domain/US state/4-digit ZIP normalization.
- Exports two non-overwriting audit files per run: *_CLEAN_<timestamp>.csv and *_REJECTED_<timestamp>.csv (with per-row rejection reasons).
- Verified Synthetic Windows Benchmarks (all 6 modules enabled): 10,000 rows (1.14 MB) in ~0.68 seconds (~12.5 MB peak Python heap); 50,000 rows (5.72 MB) in ~2.80 seconds (~60.2 MB peak Python heap); 100,000 rows (11.45 MB) in ~6.03 seconds (~119.0 MB peak Python heap). Actual speed depends on CPU, RAM, and column count.
- Scope Note: 100% offline syntax, format, and deduplication hygiene—does not perform live SMTP mailbox pinging, spam-trap database checks, or global non-US E.164 phone normalization.

6. AgencyPixel Hunter Pro v2.4.0 ($59 Value) — Local Windows App (Internet Required to Scan)
Multi-threaded desktop website ad-pixel, CMS, and public contact scanner for freelancers and digital agencies.
- Loads your local .csv list of business domains, sends direct HTTP/HTTPS requests from your Windows PC to inspect public page HTML, detects Meta/Facebook Pixel, TikTok Pixel, Google Analytics 4 (GA4), and Google Tag Manager (GTM), identifies common CMS platforms (Shopify, WordPress, Wix, Squarespace, Webflow, HubSpot), extracts publicly visible email addresses, US phone numbers, and public social profile links, and exports an enriched .csv locally with zero per-domain credits.
- Mandatory Connectivity Disclosure: AgencyPixel Hunter Pro is NOT offline software—an active internet connection is required to fetch and inspect live target websites. Your domain CSV lists and enriched CSV exports stay on your Windows PC and are never uploaded to Apex Local Labs servers. Does not detect LinkedIn Insight Tag or measure private ad spend.

Accurate Networking & Privacy Summary
- 100% Offline (Zero Network Calls During Processing): CutFlow Pro, DataScrubber Pro
- Offline Core + Strictly Optional User-Triggered Network Feature: ClipBounty Studio (optional URL downloader / BYO OpenAI or Groq key), PalletProfit Pro (optional public Sheet/CSV URL), ShowBuilder Pro (optional OpenFoodFacts UPC lookup)
- Local Windows App Requiring Internet: AgencyPixel Hunter Pro (direct HTTP/HTTPS GET requests from your PC to target websites in your CSV)

System Requirements, Dependencies & Installation
- OS: 64-bit Windows 10 or Windows 11 only (no macOS or Linux builds).
- Hardware: 4 GB+ RAM minimum (8 GB+ recommended for 100,000+ row CSVs; 8–16 GB RAM and SSD storage recommended for video rendering).
- Dependencies: CutFlow Pro and ClipBounty Studio require local FFmpeg for video rendering (not bundled in the lightweight installers; install free via Windows PowerShell: winget install Gyan.FFmpeg).
- Delivery & Setup: Immediate Gumroad download of the Windows bundle ZIP package containing all six desktop releases. Extract the ZIP to a local folder, verify installer SHA-256 checksums against https://getapexlocal.com/support using Windows PowerShell Get-FileHash, and run each Windows installer.
- SmartScreen Disclosure: Because Apex Local Labs is an independent studio without an enterprise EV code-signing certificate, Windows SmartScreen may display an "Unknown Publisher" prompt. Never disable Windows Defender or SmartScreen—always verify the published SHA-256 hash before launching any installer.

Commercial Multi-PC License & Updates
- Perpetual Commercial License: Grants the purchasing individual or purchasing business perpetual, non-exclusive, royalty-free, non-transferable rights to install and use all six utilities across multiple 64-bit Windows 10 and Windows 11 PCs owned or controlled by that same licensee.
- Restrictions: No redistribution, resale, sublicensing, or sharing of installers or license access with unrelated individuals, businesses, or third parties.
- Updates: Includes free minor updates and bug fixes for the purchased major version of each included tool (v1.x for CutFlow, ClipBounty, PalletProfit, ShowBuilder, DataScrubber; v2.x for AgencyPixel Hunter Pro), delivered via your Gumroad Library. Future major-version upgrades are separate where applicable.

30-Day Technical Compatibility Refund Policy
Covered by our 30-Day Technical Compatibility Refund Policy. Within 30 calendar days of purchase, if a utility fails to install, launch, or run its documented features on a supported 64-bit Windows 10 or Windows 11 PC, email support@getapexlocal.com with your Gumroad receipt and error details so our team has a reasonable opportunity to resolve the covered technical issue. If a covered compatibility defect cannot be resolved under the policy, we issue a full 100% refund through Gumroad. Full Terms: https://getapexlocal.com/terms

Support, Documentation & Existing-Buyer Bundle Upgrades
- Official Website & Free Calculators: https://getapexlocal.com
- Installation Guide & Verified SHA-256 Checksums: https://getapexlocal.com/support
- Release Notes & Changelog: https://getapexlocal.com/updates
- Direct Support Email: support@getapexlocal.com
- Already bought one or more individual tools? Email support@getapexlocal.com with your existing Gumroad receipt(s) for an individually calculated bundle upgrade credit toward this $179 bundle.
