# Gumroad Complete 6-Tool Bundle — Ready-to-Copy Replacement Description

**Live Product URL:** `https://apexlocallabs.gumroad.com/l/apex-pro-bundle`
**Price (Unchanged):** `$179.00` one-time (Combined individual value: `$284.00` — Save `$105.00`)
**Synchronized With:** `reports/gumroad-final-copy/00-COMPLETE-BUNDLE.md`
**Prepared & Verified:** November 27, 2026

> **Summary (Gumroad Short Summary Field — Ready to Paste):**
> Stop paying mandatory monthly SaaS subscriptions. Get all 6 Windows 10 & 11 (64-bit) desktop utilities ($284 combined value) for one $179 payment—two 100% offline tools, three offline-core utilities with optional network features, plus our local web scanner AgencyPixel Hunter Pro.

---

## Complete Product Description (Ready to Copy & Paste into Gumroad)

*(Note: Paste into Gumroad's rich-text editor using native headings/bullets rather than raw `###` or `---` markdown characters so they do not display literally on the public page.)*

Stop renting your everyday desktop tools. The **Apex Local Labs Complete 6-Tool Pro Bundle** brings together all six **64-bit Windows 10 & Windows 11** desktop utilities built for video creators, liquidation resellers, and B2B data/agency operators—for a **single $179 payment** instead of **$284** purchased individually (**save $105**), with **no mandatory monthly subscriptions**.

Your source videos, supplier manifests, and lead CSVs stay on your Windows PC—nothing is uploaded to Apex Local Labs servers, and there are no per-file, per-minute, or per-row credit caps.

### What Is Included in the 6-Tool Pro Bundle ($284 Combined Value — Yours for $179)

#### 1. CutFlow Pro v1.0 ($49 Value) — 100% Offline
Automatic decibel-threshold silence removal and -14 LUFS loudness normalization for talking-head videos, tutorials, and podcasts.
- **Verified Capabilities:** Configurable silence threshold (default `-35 dB`), minimum pause duration (default `0.40s`), natural breath padding (default `0.08s`), optional `-14 LUFS` loudness normalization, camera EXIF/container metadata stripping via local FFmpeg (CPU `libx264`/AAC), plus a pure-Python `.wav` fallback when FFmpeg is not yet installed.
- **Inputs / Outputs:** Supports `.mp4`, `.mov`, `.mkv`, `.avi`, `.webm`, `.flv`, `.wav`, `.mp3`, `.m4a`, `.aac`, `.flac`, and `.ogg`. Renders tightened local video or audio files (`*_CUTFLOW.<ext>`).
- **Honest Scope Note:** Renders finished cut media files you can publish immediately or drop onto any editor timeline. Does **not** export Premiere Pro (`.xml`), DaVinci Resolve (`.edl`), or Final Cut Pro (`.fcpxml`) timeline interchange files.

#### 2. ClipBounty Studio v1.0 ($49 Value) — Offline Core + Optional User-Triggered Network Features
Local 9:16 vertical split-screen video stacker and short-form clip renderer for Shorts, Reels, and TikToks.
- **Verified Capabilities:** Stacks primary footage (top) and optional gameplay/B-roll (bottom) into `1080×1920` (9:16) vertical `.mp4` clips using local FFmpeg CPU rendering (`libx264`/AAC), with 6 burned-in hook caption styles (`drawtext`/`.ass`), `-14 LUFS` leveling, metadata stripping, and optional custom handle watermark—zero Apex watermarks or monthly minute caps.
- **Networking Note:** Core slicing, compositing, caption burning, and rendering run offline with zero API keys. Network traffic occurs **only** if you explicitly use the optional URL downloader or enter your own OpenAI/Groq API key to generate a short hook text suggestion (only a short text prompt is sent to OpenAI/Groq—never your video or audio files).

#### 3. PalletProfit Pro v1.1.1 ($39 Value) — Offline Core + Optional Public Spreadsheet URL
Liquidation manifest CSV cleaner and maximum safe bid analyzer for B-Stock, BULQ, Direct Liquidation, and Amazon return buyers.
- **Verified Capabilities:** Auto-detects manifest columns (MSRP, quantity, condition, SKU, title), cleans messy HTML/formatting, drops salvage/damaged and zero-price rows, applies condition weighting, merges duplicate SKUs, models expected net proceeds, marketplace fees, freight, breakeven bid, and target-ROI maximum bid, and exports non-overwriting scrubbed CSVs (`*_SCRUBBED_*.csv`).
- **Networking & Format Note:** Local `.csv` analysis runs offline (if a liquidator supplies `.xlsx`, save as UTF-8 `.csv` first). Internet is used **only** if you explicitly paste a public Google Sheets, Google Drive, Dropbox, GitHub, or web CSV URL. Does not pull live eBay Terapeak, Keepa, or proprietary liquidator pricing comps.

#### 4. ShowBuilder Pro v1.0 ($49 Value) — Offline Core + Optional Public UPC Lookup
Desktop barcode-to-CSV inventory prep station for Whatnot and eBay sellers.
- **Verified Capabilities:** Captures rapid USB or Bluetooth HID barcode scans (or keyboard/CSV imports), maintains local custom barcode memory (`custom_upc_memory.json`) alongside 30 built-in sample retail UPCs, and exports formatted Whatnot Seller Hub bulk-upload `.csv` and eBay Seller Hub bulk-upload `.csv` spreadsheets.
- **Networking & Scope Note:** Queue building, local barcode memory, and CSV exports run offline. Scanning an unrecognized 8+ digit numeric barcode triggers an optional 2-second lookup to `world.openfoodfacts.org` (primarily consumer packaged goods) that degrades gracefully offline. Exports bulk-upload CSVs—does not auto-publish via live marketplace APIs.

#### 5. DataScrubber Pro v1.0 ($39 Value) — 100% Offline
Local Windows CSV, TSV, and delimited TXT lead cleaner, deduplicator, and contact normalizer.
- **Verified Capabilities:** Smart deduplication (Email OR Phone, Email Only, Phone Only, Exact Row), email syntax validation with common domain typo repair (`gmial.com` → `gmail.com`), disposable/burner and role-based inbox filtering, US 10-digit phone standardization (`+1XXXXXXXXXX`, `(XXX) XXX-XXXX`, `XXX-XXX-XXXX`, or digits) with extension splitting (`Phone_Ext`), smart proper-casing for names/titles/cities and legal suffix normalization, domain/state/ZIP normalization, and non-overwriting split `CLEAN` + `REJECTED` audit CSV exports.
- **Verified Synthetic Windows Benchmarks (All 6 Modules Enabled):**
  - `10,000` rows (`1.14 MB`): **~0.68 seconds** (~12.5 MB peak Python heap)
  - `50,000` rows (`5.72 MB`): **~2.80 seconds** (~60.2 MB peak Python heap)
  - `100,000` rows (`11.45 MB`): **~6.03 seconds** (~119.0 MB peak Python heap)
  *(Actual speed depends on your Windows CPU, RAM, column count, and enabled filters.)*
- **Honest Scope Note:** Performs 100% offline syntax, format, and deduplication hygiene—does **not** perform live SMTP mailbox pinging, spam-trap database checks, or global non-US E.164 phone normalization.

#### 6. AgencyPixel Hunter Pro v2.4.0 ($59 Value) — Local Windows App (Internet Required to Scan)
Multi-threaded desktop website ad-pixel, CMS, and public contact scanner for freelancers and digital agencies.
- **Verified Capabilities:** Loads your local `.csv` or `.txt` list of business domains, sends direct HTTP/HTTPS requests from your Windows PC to inspect public page HTML, detects Meta/Facebook Pixel, TikTok Pixel, Google Analytics 4 (GA4), and Google Tag Manager (GTM), identifies common CMS platforms (Shopify, WordPress, Wix, Squarespace, Webflow, HubSpot), extracts publicly visible emails, US phone numbers, and public social links, and exports an enriched `.csv` locally with zero per-domain credits.
- **Important Networking Disclosure:** AgencyPixel Hunter Pro is **not** offline software—it **requires an active internet connection** to fetch and inspect live target websites. Your domain CSV lists and enriched CSV exports stay strictly on your local Windows disk and are never uploaded to Apex Local Labs servers. Does not detect LinkedIn Insight Tag or measure private ad spend.

### Accurate Privacy & Networking Summary
- **100% Offline (Zero Network Calls During Processing):** CutFlow Pro, DataScrubber Pro
- **Offline Core + Optional User-Triggered Network Feature:** ClipBounty Studio (optional URL downloader / BYO OpenAI or Groq key), PalletProfit Pro (optional public Sheet/CSV URL), ShowBuilder Pro (optional OpenFoodFacts UPC lookup)
- **Local Windows App Requiring Internet:** AgencyPixel Hunter Pro (direct HTTP/HTTPS requests from your PC to target websites in your CSV; local files stay on your PC)

### System Requirements & Transparent Installation
- **Operating System:** **64-bit Windows 10 or Windows 11 only** (no macOS or Linux builds).
- **Hardware:** 4 GB+ RAM minimum (8 GB+ recommended for 100,000+ row CSVs; 8–16 GB RAM and SSD storage recommended for video rendering).
- **Video Dependencies:** CutFlow Pro and ClipBounty Studio require local FFmpeg for video rendering (not bundled in the lightweight installers; install free via `winget install Gyan.FFmpeg`).
- **Installer Integrity & SmartScreen Note:** Apex Local Labs is an independent studio without an EV code-signing certificate, so Windows SmartScreen may show an "Unknown Publisher" notice. We publish independently verified **SHA-256 checksums** and PowerShell verification commands for all six installers at `https://getapexlocal.com/support`. Never disable Windows Defender or SmartScreen—verify the SHA-256 hash before running any installer.

### Commercial Multi-PC License & Updates
- **Perpetual Multi-PC Commercial License:** Grants the purchasing individual or purchasing business a perpetual, non-exclusive, royalty-free, non-transferable commercial license across multiple 64-bit Windows 10 and Windows 11 PCs owned or controlled by that same licensee.
- **Restrictions:** No redistribution, resale, sublicensing, or sharing installers or license access with unrelated individuals, businesses, or third parties.
- **Updates:** Includes free minor updates and bug fixes for your purchased major version (`v1.x` for v1 utilities; `v2.x` for AgencyPixel Hunter Pro v2), delivered via your Gumroad Library. Future major-version upgrades are separate where applicable.

### 30-Day Technical Compatibility Refund Policy
Covered by our **30-Day Technical Compatibility Refund Policy**. Within 30 calendar days of purchase, if a utility fails to install, launch, or run its documented features on a supported 64-bit Windows 10 or Windows 11 PC, email **support@getapexlocal.com** with your Gumroad receipt and error details so our support team has a reasonable opportunity to resolve the covered technical problem. If a covered compatibility defect cannot be resolved under the policy, we issue a full 100% refund through Gumroad. Full Terms: `https://getapexlocal.com/terms`

### Support, Documentation & Bundle Upgrades
- **Installation & SHA-256 Verification Hub:** `https://getapexlocal.com/support`
- **Release Notes & Changelog:** `https://getapexlocal.com/updates`
- **Direct Support Email:** `support@getapexlocal.com`
- **Official Website & Free Calculators:** `https://getapexlocal.com`
- **Already bought an individual tool?** Email `support@getapexlocal.com` with your existing Gumroad receipt(s) for an individually calculated bundle upgrade credit toward this $179 bundle.
