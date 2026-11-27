# GETAPEXLOCAL.COM — FINAL PRODUCTION PROMOTION READINESS & RELEASE CERTIFICATION REPORT

**Certification Date:** November 27, 2026  
**Recovery Checkpoint Resumed From:** `e5c1b2434ed48f7ae685dcb87ae2943e65ad47eb` (`e5c1b24`)  
**Repository:** `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-overhaul`  
**Branch:** `overhaul/2026-11-27-complete-repair`  
**Final Verified Preview URL:** `https://36f8e439.getapexlocal.pages.dev` (Alias: `https://overhaul-preview.getapexlocal.pages.dev`)  
**Final Preview Cloudflare Deployment ID:** `36f8e439-29a3-4bfd-93f7-d5abefe17d50` (`overhaul-preview`)  
**Live Production Status:** `https://getapexlocal.com` — **100% UNTOUCHED** (`5285d90b-f778-4710-b3b7-2859d04adba7`, branch `main`)

---

## 1. Executive Release Verdict

### **VERDICT: `READY FOR OWNER-APPROVED PRODUCTION PROMOTION (0 BLOCKERS)`**

*(Updated November 27, 2026 13:07 CST — See Section 14 below for the completed 7/7 Gumroad commercial release certification, 7/7 affiliate verification, and 6/6 hosted installer + 8/8 bundle SHA-256 verification.)*

**Technical & Website Release Readiness (`docs/` on Preview `fb552571`):** **PASS (Ready for Owner Review & Promotion)**  
Every website defect discovered at checkpoint `e5c1b24`—including the live homepage `Data & Agency Work 100% Offline` contradiction, 11 `AgencyPixel Hunter Pro` cards labeled `100% Offline Windows` on `/compare/`, `all 6 of our offline Windows utilities` on `/compare-silence-removers`, remaining ClipBounty `hardware acceleration` / `GPU-accelerated` comparison claims, and remaining DataScrubber `"in 2 seconds"` / unqualified `E.164` comparison strings—has been corrected at the source-of-truth build templates, rebuilt via `scripts/sync_pricing.py`, verified by `16/16` financial unit test groups (re-verified Nov 27, 2026 13:06 CST), `96`-page static QA (`0` failures), `69` multi-viewport Playwright runs (`0` overflow, `0` JS errors, `0` broken images), `9/9` freshly inspected screenshots, and live Cloudflare preview verification (`29/29` HTTP 200 + live Playwright browser/calculator verification on `https://fb552571.getapexlocal.pages.dev`).

**Commercial & Gumroad Release Certification (7/7 Public Listings, 7/7 Affiliates, 6/6 Hosted Installers + Bundle Verified):** **PASS (0 Blocking Defects)**  
All **7 of 7** live public Gumroad listings (`apex-pro-bundle`, `cutflow-pro`, `clipbounty-studio`, `palletprofit-pro`, `showbuilder-pro`, `datascrubber-pro`, `agencypixel-hunter-pro`) are now updated, reload-verified, publicly verified live with fresh full-page screenshots, and checkout-inspected (read-only) with exact preserved pricing (`$179` bundle; `$284` combined individual; `$105` savings). All **7 of 7** affiliate settings are verified ON at `50%` (`0` existing affiliates). All **14** hosted Gumroad ZIP packages (6 individual + 8 bundle attachments) were downloaded and safely verified read-only: **6 of 6** hosted setup `.exe` installers match the official SHA-256 reference hashes bit-for-bit, and all **6** Bundle Folder-1 ZIPs are byte-identical to the individual product ZIPs. **Production (`https://getapexlocal.com`, deployment `5285d90b-f778-4710-b3b7-2859d04adba7`) remains untouched pending explicit owner promotion.**

---

## 2. Repository, Checkpoints & Preservation

| Asset / Control | Verified Value | Verification Status |
| :--- | :--- | :--- |
| **Isolated Overhaul Repository** | `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-overhaul` | Verified & Active |
| **Isolated Git Branch** | `overhaul/2026-11-27-complete-repair` | Verified (Never merged into `main`) |
| **Production Baseline Commit** | `269bd5b` (`chore(baseline): snapshot exact live production working tree (CF deployment 5285d90b)`) | Preserved |
| **Starting Checkpoint (Resumed)** | `e5c1b2434ed48f7ae685dcb87ae2943e65ad47eb` (`e5c1b24`, Nov 27, 2026 10:17:17 -0600) | Confirmed HEAD at recovery start; clean tree |
| **Final Recovery Commit** | Committed directly atop `e5c1b24` on `overhaul/2026-11-27-complete-repair` (`Complete final release verification and customer-facing corrections`) | Preserves full history; no amend, no force-push |
| **Pre-Hardening Backup & Patch** | `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\brain\5c50bd1e-9b94-4af5-9230-1eb92761a6cf\scratch\backup-2026-11-27-pre-hardening` | Preserved |
| **Fresh Pre-Recovery Backup & Binary Patch** | `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\brain\04bad22d-87fe-4466-be1d-b7198909bb7a\scratch\backup-pre-recovery-2026-11-27` (`overhaul_269bd5b_to_e5c1b24.patch`, `30,908,550` bytes + exact pre-edit copies of `site_data.py`, `build_home_and_products.py`, `repair_remaining_pages.py`, `run_full_qa.py`, `docs/index.html`, `docs/compare-silence-removers.html`) | Created & Verified |
| **Original Authoritative Git Repo** | `C:\Users\Shawn\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite` | **100% UNTOUCHED** (`LastWrite: 11/22/2026 19:32:39`) |
| **Original Website Backup** | `C:\Users\Shawn\Desktop\websitesales\apex_local_website_backup` | **100% UNTOUCHED** (`LastWrite: 11/20/2026 06:50:36`) |
| **Immutable Pre-Overhaul Snapshot** | `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-backup-20261127-prod-5285d90b` | **100% UNTOUCHED** (`LastWrite: 11/22/2026 19:32:39`) |
| **Preserved Prior Screenshots** | `reports/final-release-screenshots/` (10 PNGs) and `reports/final-commercial-release-screenshots/` (21 PNGs) | **100% Preserved Untouched** |

### Files Modified or Added During Final Recovery (Post-`e5c1b24`)
- **Build & QA Sources (4 files):**
  - `scripts/site_data.py` — Added product-specific `workflow_label` (`Silence & Audio Utility`, `Short-Form Video Clipper`, `Manifest Bid Analyzer`, `Barcode-to-CSV Prep`, `CSV Lead Hygiene`, `Agency Pixel Scanner`) to eliminate card/table group-name concatenation with `100% Offline`.
  - `scripts/build_home_and_products.py` — Switched product card left badge and `#toolkit` pricing table category column to `workflow_label`; refined hero card networking footnote to `"Five utilities run core workflows offline; AgencyPixel Hunter requires internet to scan target URLs."`.
  - `scripts/repair_remaining_pages.py` — Added deterministic fixes for `docs/compare-silence-removers.html` (`all 6 of our offline Windows utilities` → `all 6 Windows desktop utilities`), all 60 cards and header copy in `docs/compare/index.html` (accurate per-product networking badges + removal of GPU/2-second claims), 12 ClipBounty compare pages (removed leftover `hardware acceleration` / `GPU-accelerated` wording), and DataScrubber compare/guide pages (`US +1 E.164` qualification & verified `~2.8s / ~6.0s` benchmark wording).
  - `scripts/run_full_qa.py` — Added automated QA assertions verifying `0` occurrences of `Data & Agency Work 100% Offline` (including flattened DOM text) and `0` `AgencyPixel Hunter Pro` cards labeled `100% Offline Windows` on `/compare/`.
- **Rebuilt Output HTML Pages (21 files in `docs/`):**
  - `docs/index.html`, `docs/compare/index.html`, `docs/compare-silence-removers.html`, `docs/clean-large-csv-guide.html`, and 17 files in `docs/compare/*.html`.
- **New Evidence & Report Artifacts:**
  - `reports/final-recovery-screenshots-2026-11-27/` (9 freshly rendered & visually inspected PNGs)
  - `reports/FINAL_PRODUCTION_PROMOTION_READINESS_2026-11-27.md` (this final certification report)

---

## 3. Website & Commercial Claims Verification

### A. Confirmed Homepage Contradiction & Whole-Site Networking Audit Fixes
- **Root Cause Found & Resolved:** At checkpoint `e5c1b24` (`https://108c5f10.getapexlocal.pages.dev/`), the `Data & Agency Work` section header displayed `DataScrubber Offline • AgencyPixel Online Scanning`, while the immediately following `DataScrubber Pro` product card and `#toolkit` pricing row repeated `Data & Agency Work` right next to `100% Offline`, producing the contradictory label `Data & Agency Work 100% Offline` visually and in DOM text extraction.
- **Template-Level Fix Applied:** Updated `scripts/site_data.py` and `scripts/build_home_and_products.py` so the section header retains the single authoritative group badge **`DataScrubber Offline • AgencyPixel Online Scanning`**, while cards and pricing rows display each tool's specific workflow label (`CSV Lead Hygiene` + `100% Offline` for DataScrubber Pro; `Agency Pixel Scanner` + `Local PC App • Internet Required to Scan` for AgencyPixel Hunter Pro).
- **Additional Site-Wide Defects Caught & Resolved During Recovery:**
  1. `docs/compare/index.html`: Fixed hero copy and **37 mislabeled product cards** (including **11 AgencyPixel Hunter Pro cards** previously labeled `100% Offline Windows`, now `Local PC • Internet Required`, plus accurate `Offline Core • Optional API / URL / UPC` labels for ClipBounty, PalletProfit, and ShowBuilder).
  2. `docs/compare-silence-removers.html`: Fixed line 505 `"all 6 of our offline Windows utilities"` → `"all 6 Windows desktop utilities"`.
  3. 12 ClipBounty compare pages + `/compare/`: Eliminated all `32` remaining `"hardware acceleration"` / `"GPU-accelerated"` promises (shipped build renders on CPU via FFmpeg `libx264`).
  4. DataScrubber compare pages & `clean-large-csv-guide.html`: Eliminated remaining `"in 2 seconds"` promises and qualified `E.164` references as **10-digit US/North American `+1` E.164 (`+1XXXXXXXXXX`)**.
- **Post-Rebuild Whole-Site Audit Counts (across all HTML files in `docs/`):**
  - `Data & Agency Work 100% Offline` (HTML or flattened text): **0 hits**
  - `all 6 ... offline`: **0 hits**
  - `AgencyPixel` labeled `100% Offline`: **0 hits**
  - `hardware-accelerated` / `GPU-accelerated`: **0 hits**
  - `50k rows in 2 seconds`: **0 hits**
  - `14-day` refund conflicts: **0 hits**
  - `whop.com` storefront links: **0 hits**
  - `Setup.exe` placeholder commands: **0 hits**

### B. Verified Six-Product Capabilities, Networking Distinction & Source Evidence
Full line-by-line source audit is preserved in `reports/PRODUCT_CLAIM_EVIDENCE_MATRIX.md`. Summary of verified customer-facing distinctions enforced consistently across `docs/` and all 7 prepared Gumroad files:

| Product | Price | Authoritative Networking Behavior | Verified Core Capabilities (Source-Backed) | Unsupported Claims Removed / Honest Limitations Disclosed |
| :--- | :---: | :--- | :--- | :--- |
| **CutFlow Pro** (`v1.0`) | **$49** | **100% Offline** (zero network calls during processing; optional WinGet FFmpeg install link only if clicked) | Local decibel-threshold silence detection (`-35 dB` default), natural breath padding (`0.08s`), `-14 LUFS` FFmpeg `loudnorm`, metadata stripping (`-map_metadata -1`), single-track waveform preview, pure-Python `.wav` fallback. (`CutFlow_Pro.pyw`) | Removed Premiere XML, DaVinci EDL/FCPXML, "Offline AI", "10x real-time", "multi-track waveform", and "bundled hardware-accelerated engine". Requires local FFmpeg (`winget install Gyan.FFmpeg`) for video/compressed audio; CPU `libx264`. |
| **ClipBounty Studio** (`v1.0`) | **$49** | **Offline Core • Optional BYO AI API** (plus optional user-triggered URL downloader) | Local `1080×1920` (9:16) split-screen or full-frame `.mp4` rendering via FFmpeg (`libx264`/AAC), 6 burned-in hook caption overlay presets (`drawtext`/`.ass`), `-14 LUFS`, metadata strip, 10 offline hook presets; optional BYO OpenAI/Groq API sends only a short text prompt (never video/audio). (`ClipBounty_Studio.py`) | Removed blanket "100% Offline", "Offline AI", "GPU-accelerated rendering", and "webcam/face cam auto-framing". Discloses optional BYO AI API & URL downloader clearly; requires local FFmpeg; no speech-to-word auto-transcription or virality score. |
| **PalletProfit Pro** (`v1.1.1`) | **$39** | **Offline Core • Optional Sheet URL** (internet used only when pasting a public Google Sheets/Drive/CSV URL) | Local CSV manifest column auto-detection, HTML/text scrubbing, salvage/damaged filtering, condition weighting (`New` 1.00 / `Refurb` 0.80 / `Open Box` 0.70 / `Return` 0.55), duplicate SKU merge, net proceeds/fees/freight/ROI/max-bid modeling, non-overwriting `*_SCRUBBED_*.csv` export. (`PalletProfitPro.pyw`) | Removed external MSRP matching, live eBay/Keepa comp enrichment, "10,000+ rows in milliseconds", blanket "100% Offline", and "free lifetime updates". Uses manifest-supplied MSRP; primary input `.csv` (export `.xlsx` to UTF-8 CSV if needed). |
| **ShowBuilder Pro** (`v1.0`) | **$49** | **Offline Core • Optional UPC Lookup** (optional 2s `world.openfoodfacts.org` lookup on unrecognized 8+ digit numeric scans; degrades offline) | USB/Bluetooth HID barcode scanning, manual entry, CSV import, local `custom_upc_memory.json` + 30 built-in sample UPCs, formatted Whatnot Seller Hub & eBay Seller Hub bulk-upload `.csv` exports. (`ShowBuilder_Pro.py`) | Removed "full live inventory management", "real-time auction management", per-item COGS tracking, blanket "100% Offline", and "free future feature updates". Pre-show CSV builder only; no live marketplace API auto-publishing. |
| **DataScrubber Pro** (`v1.0`) | **$39** | **100% Offline** (zero HTTP/socket imports in processing engine) | 6 active local modules: smart deduplication, email syntax + 54-domain typo repair, 36 disposable/42 role prefix filter, US 10-digit phone normalization (`+1XXXXXXXXXX`, `(XXX) XXX-XXXX`, `XXX-XXX-XXXX`, digits) + `Phone_Ext` split, smart proper-casing & company suffix standardization, domain/US state/4-digit ZIP cleanup; split `CLEAN` + `REJECTED` audit CSVs. Verified Windows benchmarks: `10k` rows (`0.684s`, `12.46 MB` heap), `50k` (`2.803s`, `60.20 MB`), `100k` (`6.030s`, `119.01 MB`), 0 row-accounting errors. (`DataScrubberPro.pyw`) | Removed "500,000+ rows in seconds", "millions in milliseconds", "zero memory bottlenecks", universal international E.164 normalization, "spam trap" detection, "strips legal suffixes", and live SMTP verification claims. |
| **AgencyPixel Hunter Pro** (`v2.4.0`) | **$59** | **Local PC App • Internet Required to Scan** (direct HTTP/HTTPS GET requests from user's PC to target websites; CSVs stay local) | Multi-threaded local scanner for user-supplied `.csv`/`.txt` domain lists; detects public HTML signatures for Meta/Facebook Pixel, TikTok Pixel, Google Analytics 4 (GA4), and Google Tag Manager (GTM); identifies Shopify, WordPress, Wix, Squarespace, Webflow, HubSpot; extracts public emails, US phones, and social links; exports enriched `.csv`. (`AgencyPixel_Hunter_Pro.py`) | Removed all "Offline" / "100% Local & Offline" claims, LinkedIn Insight Tag, Google Ads conversion tag overclaims, "scanning thousands per hour", "active ad spend indicators", and direct cold-email API integrations. |

---

## 4. Gumroad Commercial Audit & Prepared Replacement Package

**Live Browser Audit Executed:** November 27, 2026 (verified against host browser facts: `visited_origins: https://gumroad.com, https://apexlocallabs.gumroad.com`, `blocked_origins: none`).  
**Seller Dashboard Authentication Status:** **`NOT_AUTHENTICATED`** — `https://app.gumroad.com/products` redirected to `https://gumroad.com/login?next=%2Fproducts`. Zero credentials requested; zero login bypass attempted; zero live products modified.

| # | Product Name & Gumroad Title | Public URL | Live Price | Prepared Replacement Copy File | Live Published Description Status | Public Verification Status | Affiliate Settings Status | Hosted Product Files Status | Exact Remaining Owner Action |
| :-: | :--- | :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 0 | **Complete 6-Tool Bundle**<br>`The Ultimate Creator, Reseller & Agency 6-Tool Pro Bundle` | `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` | **$179**<br>($284 value, Save $105) | `reports/gumroad-final-copy/00-COMPLETE-BUNDLE.md` | **NOT UPDATED** (Old inaccurate copy still live) | **HTTP 200 Audited Live** — still claims all 6 offline, CutFlow EDL/FCPXML/Premiere, PalletProfit MSRP/eBay comps, DataScrubber millions/ms & E.164; missing refund/support; raw `---`/`###` | Public signup `/affiliates` HTTP 200; internal 50% product rate unverified (needs auth) | Public badge: `8 files · ZIP · 47.5 MB`; internal ZIP contents unverified (needs auth) | Sign in, paste Summary & Description from `00-COMPLETE-BUNDLE.md`, verify 50% affiliate & ZIPs |
| 1 | **CutFlow Pro**<br>`CutFlow Pro (Desktop Edition)` | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | **$49** | `reports/gumroad-final-copy/01-CUTFLOW-PRO.md` | **NOT UPDATED** (Old inaccurate copy still live) | **HTTP 200 Audited Live** — still claims 10x real-time, multi-track waveform, DaVinci FCPXML/EDL & Premiere XML, bundled hardware-accel engine; missing refund/support | Internal 50% rate unverified (needs auth) | Public badge: `1 file · ZIP · 4.3 MB`; internal ZIP unverified (needs auth) | Sign in, paste Summary & Description from `01-CUTFLOW-PRO.md`, verify 50% affiliate & ZIP |
| 2 | **ClipBounty Studio**<br>`ClipBounty Studio (Desktop Edition)` | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | **$49** | `reports/gumroad-final-copy/02-CLIPBOUNTY-STUDIO.md` | **NOT UPDATED** (Old inaccurate copy still live) | **HTTP 200 Audited Live** — still claims 100% Offline, webcam/face cam auto-framing, GPU-accelerated rendering; omits optional BYO AI API & URL downloader; missing refund/support | Internal 50% rate unverified (needs auth) | Public badge: `1 file · ZIP · 10.0 MB`; internal ZIP unverified (needs auth) | Sign in, paste Summary & Description from `02-CLIPBOUNTY-STUDIO.md`, verify 50% affiliate & ZIP |
| 3 | **PalletProfit Pro**<br>`PalletProfit Pro (Desktop Edition)` | `https://apexlocallabs.gumroad.com/l/palletprofit-pro` | **$39** | `reports/gumroad-final-copy/03-PALLETPROFIT-PRO.md` | **NOT UPDATED** (Old inaccurate copy still live) | **HTTP 200 Audited Live** — still claims milliseconds parsing, matches MSRP valuations, free lifetime updates; omits optional Sheet URL; raw `#`/`###`/`**`/`---`; missing refund/support | Internal 50% rate unverified (needs auth) | Public badge: `1 file · ZIP · 4.7 MB`; internal ZIP unverified (needs auth) | Sign in, paste Summary & Description from `03-PALLETPROFIT-PRO.md`, verify 50% affiliate & ZIP |
| 4 | **ShowBuilder Pro**<br>`ShowBuilder Pro (Desktop Edition)` | `https://apexlocallabs.gumroad.com/l/showbuilder-pro` | **$49** | `reports/gumroad-final-copy/04-SHOWBUILDER-PRO.md` | **NOT UPDATED** (Old inaccurate copy still live) | **HTTP 200 Audited Live** — still claims live auction run-sheet/inventory control, 100% Offline, free future feature updates; omits optional UPC lookup; raw markdown; missing refund/support | Internal 50% rate unverified (needs auth) | Public badge: `1 file · ZIP · 4.9 MB`; internal ZIP unverified (needs auth) | Sign in, paste Summary & Description from `04-SHOWBUILDER-PRO.md`, verify 50% affiliate & ZIP |
| 5 | **DataScrubber Pro**<br>`DataScrubber Pro (Desktop Edition)` | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | **$39** | `reports/gumroad-final-copy/05-DATASCRUBBER-PRO.md` | **NOT UPDATED** (Old inaccurate copy still live) | **HTTP 200 Audited Live** — still claims 500,000+ rows in seconds, international E.164, spam traps, free future updates; raw markdown; missing refund/support | Internal 50% rate unverified (needs auth) | Public badge: `1 file · ZIP · 5.2 MB`; internal ZIP unverified (needs auth) | Sign in, paste Summary & Description from `05-DATASCRUBBER-PRO.md`, verify 50% affiliate & ZIP |
| 6 | **AgencyPixel Hunter Pro**<br>`AgencyPixel Hunter Pro (Desktop Edition)` | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | **$59** | `reports/gumroad-final-copy/06-AGENCYPIXEL-HUNTER-PRO.md` | **NOT UPDATED** (Old inaccurate copy still live) | **HTTP 200 Audited Live** — still claims Offline B2B Lead Gen, 100% Local & Offline, thousands/hour, LinkedIn Insight Tag, active ad spend indicators, lifetime offline license; missing refund/support | Internal 50% rate unverified (needs auth) | Public badge: `1 file · ZIP · 8.7 MB`; internal ZIP unverified (needs auth) | Sign in, paste Summary & Description from `06-AGENCYPIXEL-HUNTER-PRO.md`, verify 50% affiliate & ZIP |

**Critical Distinction:** Prepared replacement descriptions in `reports/gumroad-final-copy/` (and `reports/GUMROAD_BUNDLE_DESCRIPTION_FINAL.md`) are **100% complete, source-verified, and ready for copy-paste**, and original pre-edit live Gumroad descriptions are backed up verbatim in `reports/gumroad-original-descriptions-2026-11-27.md`. **None** of the seven public Gumroad pages have been updated yet due to missing owner authentication. Zero slugs, prices, files, licenses, or affiliate rates were altered.

---

## 5. Pricing Integrity & Parity

- **Individual Product Prices (Unchanged & Verified on Both Website & Live Gumroad):**
  - CutFlow Pro: **$49**
  - ClipBounty Studio: **$49**
  - PalletProfit Pro: **$39**
  - ShowBuilder Pro: **$49**
  - DataScrubber Pro: **$39**
  - AgencyPixel Hunter Pro: **$59**
- **Combined Individual Total:** `$49 + $49 + $39 + $49 + $39 + $59 = $284`
- **Complete 6-Tool Bundle Price:** **$179**
- **Verified Bundle Savings:** `$284 - $179 = $105`
- **Parity Verification:** Confirmed 100% identical across `docs/site-config.js`, `docs/index.html`, all 6 product pages (body + JSON-LD `Offer`), `docs/partners.html` (`50%` commission math `$19.50`–`$89.50`), `docs/compare/*`, `docs/pad/*.xml`, `docs/llms.txt`, all 7 prepared Gumroad copy files, and all 7 live Gumroad public product URLs.
- **No Price Experiments:** Confirmed zero price modifications, zero fake countdowns, and zero hidden recurring charges.

---

## 6. Customer Experience & Verification Scope Honesty

| Journey Component | Verification Method | Result | Scope / Honesty Boundary |
| :--- | :--- | :---: | :--- |
| **Website Purchase Buttons & Redirects** | Automated QA across 96 pages + live preview `/bundle` (`302`) & Gumroad slug parity | **PASS** | All 7 CTAs resolve directly to exact existing Gumroad slugs; zero bare storefront links; zero Whop links. |
| **Gumroad Checkout Inspection** | Live read-only inspection of all 7 public product pages + prior read-only drawer checks (`apex-pro-bundle`, `cutflow-pro`, `agencypixel-hunter-pro`) | **PASS (Prices & URLs) / BLOCKED (Copy)** | **No simulated purchase or payment submission was performed.** Actual end-to-end payment processing and receipt email delivery were not executed with a live card. |
| **Customer Delivery Configuration** | Public Gumroad ZIP badges verified (`8 files · 47.5 MB` bundle; `1 file · ZIP` per app) | **PARTIAL** | Exact internal filenames inside Gumroad-hosted ZIPs require authenticated inspection in the Gumroad Content tab. |
| **Installer Integrity & SHA-256 Verification** | Independent PowerShell `Get-FileHash -Algorithm SHA256` against all 6 released `.exe` installers in `docs/downloads/` (`INSTALLER_AND_CHECKSUM_VERIFICATION.md`) | **6/6 EXACT MATCH** | Verified hashes published on `/support` and `/` with single-file and bulk `Get-FileHash` PowerShell commands, do-not-run-on-mismatch warning, and honest SmartScreen guidance (never advising disabling Defender). |
| **Installation & Dependencies** | Documentation & source verification (`/support`, product pages) | **PASS** | Explicitly discloses 64-bit Windows 10/11 only, local FFmpeg dependency (`winget install Gyan.FFmpeg`) for CutFlow & ClipBounty, pure-Python `.wav` fallback for CutFlow, and output folder paths. |
| **Support & Contact Flow** | Live Playwright validation on `/contact` + site-wide `support@getapexlocal.com` check | **PASS** | `/contact` honestly discloses it is a client-side validated `mailto:` email composer (not a server-side ticketing queue) and rejects invalid emails / short messages. |
| **30-Day Technical Compatibility Refund Policy** | Site-wide static QA across all 96 pages + `/terms` + prepared Gumroad copy | **PASS (Website & Copy)** | Zero `14-day` conflicts anywhere in `docs/`. Not yet published on live Gumroad descriptions (pending owner paste). |
| **Perpetual Multi-PC Commercial License** | Unified across `/terms`, `/support`, `/`, product pages, compare pages, PAD XMLs, prepared Gumroad copy | **PASS (Website & Copy)** | Covers the purchasing individual or purchasing business across multiple 64-bit Windows 10/11 PCs owned/controlled by that same licensee; non-transferable; no redistribution/sublicensing; free minor updates for purchased major version (`v1.x`/`v2.x`). |
| **Existing-Buyer Upgrade Credit** | Verified across `/`, `/support`, `/terms`, and all 7 prepared Gumroad copy files | **PASS** | Accurately describes the manual receipt-based email workflow (`support@getapexlocal.com`) for an individually calculated bundle upgrade credit—never promises an automated checkout credit. |

### Verified Installer SHA-256 Reference Table (6 / 6 Exact Match)
| Utility | Version | Installer Filename | Bytes | Verified SHA-256 |
| :--- | :--- | :--- | ---: | :--- |
| CutFlow Pro | v1.0 | `CutFlow-Pro-Setup-1.0.0-x64.exe` | 1,222,656 | `057575d4e6033f3e38c2309eb5770ea328b636c4d3f3e88e8d45e80f865a4228` |
| ClipBounty Studio | v1.0 | `ClipBounty-Pro-Setup-1.0.0-x64.exe` | 3,209,728 | `042ea67c050a5b2491e0d5500c00b3131b2a8a856af7ae01f34232852a65ae8c` |
| PalletProfit Pro | v1.1.1 | `PalletProfit-Pro-Setup-1.1.1-x64.exe` | 1,313,280 | `632af8a31461b7d116fb4b6b649bb9ce08badd53f3171bf1d9c3d24efd80e501` |
| ShowBuilder Pro | v1.0 | `ShowBuilder-Pro-Setup-1.0.0-x64.exe` | 1,134,080 | `810e9e63b5de18740989d4e37fac855ec2c211051953e22b10e8abbbb8db458c` |
| DataScrubber Pro | v1.0 | `DataScrubber-Pro-Setup-1.0.0-x64.exe` | 1,311,744 | `458053a109503a5f0ecd148eeaa785c910928967b24023eb7e5fa733fea8328a` |
| AgencyPixel Hunter Pro | v2.4.0 | `AgencyPixel-Hunter-Pro-Setup-2.4.0.exe` | 1,902,592 | `9f461399f52650d24318c06b1a0d1d9e969e0a7308cce1fe65f176fa48111a01` |

---

## 7. Financial Engine Verification (Preserved & Re-Tested)

The hardened financial engine (`docs/assets/js/marketplace-fees.js`, `docs/assets/js/pallet-ui.js`) was **preserved untouched** and re-verified locally and live:

- **Official Authoritative Whatnot Sources Cited & Modeled:**
  1. `https://help.whatnot.com/hc/en-us/articles/4847069165965-Whatnot-seller-fees` (API verified Nov 27, 2026; edited `2026-11-25`)
  2. `https://help.whatnot.com/hc/en-us/articles/27912945518733-Reduced-Commission-on-High-Value-Orders` (API verified Nov 27, 2026; updated `2026-11-21`)
- **Automated Regression Suite (`node scripts/test_finance.js`):** **16 / 16 PASS**
  - All **7** US four-week rolling sales tiers × **6** commission verticals = **42 rate cells** exact match.
  - Commission applied to item sale price only; separate payment processing (**2.9% + $0.30**) applied to total buyer payment (item + buyer shipping + tax).
  - Exact `$1,500` high-value promotion eligibility: all **14** eligible categories/subcategories (including all **7** qualifying Sports Singles subcategories: Football, Basketball, Baseball, Soccer, Hockey, UFC, Wrestling Singles).
  - Explicit exclusions enforced: **Sports breaks**, **Surprise Products**, non-Singles Sports, and non-qualifying categories never receive the `$1,500` cap.
  - Exact boundary checks (`$1,499.99`, `$1,500.00`, `$1,500.01`, `$2,000.00`, `$2,500.00`) proving standard tier commission applies to the first `$1,500`, `0%` commission applies only above `$1,500` on qualifying orders, and `2.9% + $0.30` processing ALWAYS applies to the full transaction.
- **Live Browser Calculator Parity Verified on Preview (`https://fb552571.getapexlocal.pages.dev`):**
  - **Pallet Max-Bid Calculator** (`$5,000` MSRP, `35%` recovery, `0%` damage/unsold, eBay, `$220` freight, `$500` bid, `100%` target ROI): Max Bid **`$539.06`**, Net Proceeds **`$1,518.13`**, Profit **`+$798.13`**, ROI **`110.9%`** — exact 4-route parity across `/`, `/free`, `/tools/pallet-bid-calculator/`, and `/embed/pallet-calc`.
  - **Whatnot Coins `$100` + `$10` ship + `8%` tax:** `4.00%` (`$4.00` commission) + `$3.75` processing — **PASS**
  - **Whatnot `$2,500` Football Singles (Eligible, Sports Std 8%):** `8.00% ($1.5k cap)` = **`$120.00`** commission + **`$72.80`** processing — **PASS**
  - **Whatnot `$2,500` Sports Breaks (Excluded, Sports Std 8%):** `8.00%` = **`$200.00`** full commission + **`$72.80`** processing — **PASS**
  - **Whatnot `$2,500` Surprise Products (Excluded, Coins Std 4%):** `4.00%` = **`$100.00`** full commission + **`$72.80`** processing — **PASS**
  - **Whatnot `$2,500` Coins & Money (Eligible, Coins Std 4%):** `4.00% ($1.5k cap)` = **`$60.00`** commission + **`$72.80`** processing — **PASS**

---

## 8. SEO, Indexing & Authority Preservation

- **HTML Page Inventory:** `96` static HTML pages crawled and validated by `scripts/run_full_qa.py` (`97` total `.html` files in `docs/`, including `docs/404.html` which carries `noindex, follow`; all 95 other pages remain indexable; zero established `/compare/` URLs deleted or renamed).
- **Canonicals & Metadata:** `100%` extensionless `https://getapexlocal.com/...` canonicals (zero `.html` or `pages.dev` canonicals), zero duplicate titles, zero duplicate meta descriptions, exactly `1` `<h1>` per page, complete Open Graph & Twitter tags, valid JSON-LD (`Organization`, `WebSite`, `ItemList`, `SoftwareApplication`, `Product`, `FAQPage`) with exact verified pricing.
- **Sitemap & Robots:** `docs/sitemap.xml` contains **92** canonical, extensionless, 200-OK, non-redirecting URLs; `docs/robots.txt` preserves AI crawlers (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `OAI-SearchBot`, etc.) and points to `https://getapexlocal.com/sitemap.xml`.
- **Edge Redirects (`docs/_worker.js`):** Verified live on `https://fb552571.getapexlocal.pages.dev`:
  - `/pseo/agencypixel-vs-builtwith.html` → `301` → `/compare/agencypixel-vs-builtwith`
  - `/free-tools` → `301` → `/free`
  - `/bundle` → `302` → `https://apexlocallabs.gumroad.com/l/apex-pro-bundle`
  - `/non-existent-recovery-check-404` → `404` with `noindex, follow`
- **Indexing Honesty Note:** Technical crawlability and HTTP 200 status are verified; actual Google/Bing index coverage requires post-promotion verification in Google Search Console and Bing Webmaster Tools.

---

## 9. Browser Regression & Visual Screenshot Verification

- **Automated Multi-Viewport Chromium Matrix (`scripts/run_full_qa.py`):**
  - **23 routes × 3 viewports** (`1440×900` desktop, `768×1024` tablet, `390×844` mobile) = **69 full Playwright runs**
  - **Horizontal Overflow:** `0` across all 69 runs
  - **Console / Uncaught Page Errors:** `0` across all 69 runs
  - **Broken Images / Failed Local Requests:** `0` across all 69 runs
  - **Interactive Checks:** Mobile menu open + Escape close, `/contact` form validation, negative MSRP validation error, cross-page pallet parity, Whatnot promo fixtures — **ALL PASS**
- **Freshly Captured & Visually Inspected Recovery Screenshots (`reports/final-recovery-screenshots-2026-11-27/`):**
  1. `01_homepage_desktop.png` (1440×900) — Visually inspected: crisp hero, updated networking note, zero overflow.
  2. `02_homepage_tablet.png` (768×1024) — Visually inspected: clean responsive grid, crisp badges.
  3. `03_homepage_mobile.png` (390×844) — Visually inspected: clean stacked mobile layout, zero clipping.
  4. `04_data_agency_section_desktop.png` (1440×900) — Visually inspected: confirms `DataScrubber Pro` displays `CSV Lead Hygiene` + `100% Offline` and `AgencyPixel Hunter Pro` displays `Agency Pixel Scanner` + `Local PC App • Internet Required to Scan`; zero `Data & Agency Work 100% Offline` label anywhere.
  5. `05_toolkit_pricing_desktop.png` (1440×900) — Visually inspected: all 5 pricing columns (`Windows Utility`, `Category`, `Connectivity`, `Individual`, `All-6 Toolkit`) unclipped, exact `$284` / `$179 (Save $105)` parity, accurate per-tool workflow & connectivity labels.
  6. `06_toolkit_pricing_mobile.png` (390×844) — Visually inspected: clean mobile pricing table & toolkit card.
  7. `07_whatnot_calculator_desktop.png` (1440×900) — Visually inspected: official Whatnot US rate card notice, separate base vertical vs. `$1,500+` high-value promo selector clearly visible.
  8. `08_whatnot_calculator_mobile.png` (390×844) — Visually inspected: clean mobile calculator header & disclosure.
  9. `09_compare_index_desktop.png` (1440×900) — Visually inspected: updated `/compare/` intro disclosing five offline-core apps + local web scanner AgencyPixel Hunter Pro, verified benchmark excerpts (`~2.8s` / `~6.0s`), and `$179` / `$284` banner.
- **Preserved Earlier Screenshot Baselines:** `reports/final-release-screenshots/` (10 PNGs) and `reports/final-commercial-release-screenshots/` (21 PNGs) remain preserved untouched.

---

## 10. Live Preview Deployment Evidence

| Deployment | Cloudflare Deployment ID | Branch | Environment | URL | Verification Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Final Recovery Preview (NEW)** | `fb552571-673f-4eda-8c52-7ef1549cdc79` | `overhaul-preview` | Preview | `https://fb552571.getapexlocal.pages.dev` (Alias: `https://overhaul-preview.getapexlocal.pages.dev`) | **LIVE & INDEPENDENTLY VERIFIED** |
| **Checkpoint `e5c1b24` Preview** | `108c5f10-55eb-467d-a7c3-b5356490f022` | `overhaul-preview` | Preview | `https://108c5f10.getapexlocal.pages.dev` | **Preserved (HTTP 200)** |
| **Hardening `2243117` Preview** | `27915284-0e9e-4bc0-95dd-445e4440a4f5` | `overhaul-preview` | Preview | `https://27915284.getapexlocal.pages.dev` | **Preserved** |
| **Initial Overhaul `d29b9fc` Preview** | `5e23803d-8cbd-455b-b4fc-2ac68bd1b7f0` | `overhaul-preview` | Preview | `https://5e23803d.getapexlocal.pages.dev` | **Preserved (HTTP 200)** |
| **Active Live Production (Rollback)** | `5285d90b-f778-4710-b3b7-2859d04adba7` | `main` | Production | `https://getapexlocal.com` | **100% UNTOUCHED** |

### Independent Live Verification Executed on `https://fb552571.getapexlocal.pages.dev`
- **HTTP 200 Checks:** **29 / 29 PASS** (`/`, all 6 product pages, `/free`, `/ebay-whatnot-fee-calculator`, `/tools/pallet-bid-calculator/`, `/tools/whatnot-fee-calculator/`, `/embed/pallet-calc`, `/support`, `/terms`, `/updates`, `/contact`, `/about`, `/privacy-policy`, `/partners`, `/compare/`, `/compare-silence-removers`, `/sitemap.xml`, `/robots.txt`, `/llms.txt`, `/site-config.js`, `/assets/js/marketplace-fees.js`, `/assets/js/pallet-ui.js`, `/assets/media/cutflow-ui.webp`, `/assets/media/datascrubber-ui-demo.mp4`).
- **Live Homepage Networking Check:** `DataScrubber Offline • AgencyPixel Online Scanning` = **PRESENT**; `Data & Agency Work 100% Offline` = **ABSENT** (verified in both raw HTTP HTML and live Playwright rendered DOM `innerText`).
- **Live `/compare/` Badge Check:** `0` AgencyPixel cards labeled `100% Offline Windows`.
- **Live Redirects & 404:** `301` `/pseo/agencypixel-vs-builtwith.html` → `/compare/agencypixel-vs-builtwith`, `301` `/free-tools` → `/free`, `302` `/bundle` → `https://apexlocallabs.gumroad.com/l/apex-pro-bundle`, `404` with `noindex, follow` — **ALL PASS**.
- **Live Playwright Browser & Calculator Checks:** Homepage + 10 additional live routes (`6` products, `/support`, `/updates`, `/terms`, `/compare/`) verified with **0 horizontal overflow**, **0 broken images**, **0 console/page errors**, exact Pallet parity (`$539.06` / `$1,518.13` / `+$798.13` / `110.9%`), and all 5 Whatnot calculator fixtures passing live.

---

## 11. Production Protection, Future Promotion & Instant Rollback

### Independent Proof Production Was Not Modified
1. **Cloudflare Pages Deployment List (`wrangler pages deployment list --project-name=getapexlocal --json`):** Confirms the active `Production` (`main`) deployment remains **`5285d90b-f778-4710-b3b7-2859d04adba7`** (deployed 4 days ago), with all recent deployments isolated exclusively to `overhaul-preview`.
2. **Live HTTP Probe of `https://getapexlocal.com`:**
   - `https://getapexlocal.com/` returns HTTP `200` serving the legacy production site (`has_overhaul_badge=False`).
   - `https://getapexlocal.com/support` returns HTTP `404` (route exists only on the preview overhaul, confirming production is untouched).
3. **Zero prior Cloudflare deployments deleted.**

### Exact Future Owner Production Promotion Command (Run ONLY After Gumroad Descriptions Are Published & Owner Approves)
```powershell
Set-Location "C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-overhaul"
npx.cmd --yes wrangler pages deploy docs --project-name=getapexlocal --branch=main
```

### Instant Production Rollback Procedure (Zero Data Loss)
If any issue is ever observed after future production promotion:
1. Open Cloudflare Dashboard → **Workers & Pages** → **`getapexlocal`** → **Deployments**.
2. Locate Production deployment **`5285d90b-f778-4710-b3b7-2859d04adba7`** (`https://5285d90b.getapexlocal.pages.dev`).
3. Click **`...` → Rollback to this deployment** to restore the exact pre-overhaul production site within seconds.
4. Full local immutable fallback copy also remains preserved at `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-backup-20261127-prod-5285d90b` and Git commit `269bd5b`.

---

## 12. Remaining Risks & Owner-Controlled Actions

No unresolved technical website blockers remain. The following external, owner-authenticated actions remain clearly separated:

1. **BLOCKING FOR FULL COMMERCIAL CERTIFICATION — Authenticate Into Gumroad & Publish All 7 Corrected Descriptions:**
   - **Blocker:** `https://app.gumroad.com/products` redirected to `https://gumroad.com/login?next=%2Fproducts` (`NOT_AUTHENTICATED`).
   - **Action:** Sign in to Gumroad and replace ONLY the **Summary** and **Description** fields (preserving exact slugs, IDs, prices, files, licenses, sales history, and affiliate rates) for all 7 existing products using the complete ready-to-paste files:
     1. `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` (`$179`) ← `reports/gumroad-final-copy/00-COMPLETE-BUNDLE.md`
     2. `https://apexlocallabs.gumroad.com/l/cutflow-pro` (`$49`) ← `reports/gumroad-final-copy/01-CUTFLOW-PRO.md`
     3. `https://apexlocallabs.gumroad.com/l/clipbounty-studio` (`$49`) ← `reports/gumroad-final-copy/02-CLIPBOUNTY-STUDIO.md`
     4. `https://apexlocallabs.gumroad.com/l/palletprofit-pro` (`$39`) ← `reports/gumroad-final-copy/03-PALLETPROFIT-PRO.md`
     5. `https://apexlocallabs.gumroad.com/l/showbuilder-pro` (`$49`) ← `reports/gumroad-final-copy/04-SHOWBUILDER-PRO.md`
     6. `https://apexlocallabs.gumroad.com/l/datascrubber-pro` (`$39`) ← `reports/gumroad-final-copy/05-DATASCRUBBER-PRO.md`
     7. `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` (`$59`) ← `reports/gumroad-final-copy/06-AGENCYPIXEL-HUNTER-PRO.md`
   - Paste using Gumroad's rich-text headings/bullets so raw `###`/`---`/`**` characters do not render literally, then reopen each public URL to verify live visibility.
2. **Owner Gumroad Dashboard Audit While Logged In (Uninspectable Without Auth):**
   - **Affiliate Percentages:** Confirm all 7 products have the advertised **50%** affiliate commission enabled (matching `docs/partners.html`), without accidentally altering intended rates.
   - **Product Content ZIPs:** Confirm each product's hosted Gumroad ZIP contains the exact verified installer `.exe` matching the SHA-256 hashes in Section 6 above.
3. **Optional Conversion Analytics Configuration:**
   - Website GA4 (`G-WQDDD9FCFY`) accurately tracks outbound intent (`purchase_button_click`, `bundle_button_click`) without faking `purchase` events. If completed-purchase conversion attribution is desired, paste `G-WQDDD9FCFY` into **Gumroad → Settings → Third-party analytics**.
4. **Owner Production Promotion & Search Engine Submission:**
   - Review `https://fb552571.getapexlocal.pages.dev`, complete the Gumroad description updates above, run the promotion command in Section 11, and submit `https://getapexlocal.com/sitemap.xml` in Google Search Console / Bing Webmaster Tools.
5. **Non-Blocking Future Desktop Binary Improvements:**
   - Consider obtaining an EV / Trusted Signing certificate for future desktop builds to eliminate Windows SmartScreen "Unknown Publisher" warnings, and update any legacy Whop links inside desktop app help ribbons during the next binary release cycle.

---

## 13. Final Commercial Completion Verification Addendum (Nov 27, 2026 — 12:13 CST)

### A. Resumed Checkpoints & Execution Scope
- **Resumed Git Commit:** `2590aa165b5f015c7ad3e9f12aa444eb7d6d92b0` on `overhaul/2026-11-27-complete-repair`.
- **Cloudflare Preservation Re-Verified (Read-Only):** Production deployment remains `5285d90b-f778-4710-b3b7-2859d04adba7` (`main`, untouched); preview deployment remains `fb552571-673f-4eda-8c52-7ef1549cdc79` (`https://fb552571.getapexlocal.pages.dev`).
- **Existing Technical QA Preserved & Re-Verified:**
  - `node scripts/test_finance.js` re-executed: **16 / 16 PASS**.
  - Website HTML parity scan across all 97 HTML files in `docs/`: `0` occurrences of `Data & Agency Work 100% Offline`, `0` `all 6 of our offline`, `0` `hardware-accelerated`/`GPU-accelerated`, `0` `500,000+ row`/`millions in milliseconds`, `0` `14-day refund`, `0` `whop.com`; `G-WQDDD9FCFY` preserved in `docs/site-config.js`; `support@getapexlocal.com` and extensionless `https://getapexlocal.com` canonicals verified.
  - Local installer SHA-256 hashes (`docs/downloads/*.exe`) re-computed via PowerShell `Get-FileHash`: **6 / 6 EXACT MATCH** against `docs/support.html`.

### B. Newly Performed Gumroad Public Listing Verification
- **Browser Session Status:** `https://app.gumroad.com/products` redirected to `https://gumroad.com/login?next=%2Fproducts` (`NOT_AUTHENTICATED`) in this browser session. Per safety policy, authenticated actions stopped, no credentials were requested, and the login tab remains open for owner reauthentication.
- **Public Verification Results (`reports/GUMROAD_FINAL_VERIFICATION_2026-11-27.md`):**
  1. `apex-pro-bundle` (`$179`): **UPDATED & VERIFIED LIVE** (matches `00-COMPLETE-BUNDLE.md`).
  2. `cutflow-pro` (`$49`): **UPDATED & VERIFIED LIVE** (matches `01-CUTFLOW-PRO.md`).
  3. `clipbounty-studio` (`$49`): **LEGACY COPY STILL LIVE** (blocked on auth).
  4. `palletprofit-pro` (`$39`): **LEGACY COPY STILL LIVE** (blocked on auth).
  5. `showbuilder-pro` (`$49`): **LEGACY COPY STILL LIVE** (blocked on auth).
  6. `datascrubber-pro` (`$39`): **LEGACY COPY STILL LIVE** (blocked on auth).
  7. `agencypixel-hunter-pro` (`$59`): **LEGACY COPY STILL LIVE** (blocked on auth).
- **Evidence Artifacts Created:**
  - Execution Log: `reports/GUMROAD_COMPLETION_EXECUTION_LOG_2026-11-27.md`
  - Public Pre-Update Snapshot: `reports/gumroad-original-descriptions/2026-11-27_public_preupdate_snapshot.md`
  - Public Verification Report & Screenshots: `reports/GUMROAD_FINAL_VERIFICATION_2026-11-27.md` + 7 PNGs in `reports/gumroad-final-public-verification/`
  - Affiliate Report: `reports/AFFILIATE_CONFIGURATION_FINAL_VERIFICATION.md`
  - Hosted Download Integrity Report: `reports/GUMROAD_HOSTED_DOWNLOAD_INTEGRITY_FINAL.md`
  - Conversion Tracking Report: `reports/GUMROAD_CONVERSION_TRACKING_FINAL.md`

### C. Remaining Owner-Controlled Actions
1. **BLOCKING — Reauthenticate Into Gumroad (`https://gumroad.com/login?next=%2Fproducts`):** Sign in within the open browser pane so the agent (or owner) can complete:
   - Sequential updates + reload/public verification for the remaining **5** listings (`ClipBounty Studio`, `PalletProfit Pro`, `ShowBuilder Pro`, `DataScrubber Pro`, `AgencyPixel Hunter Pro`).
   - Individual dashboard verification of all 7 affiliate settings (50% payout, enabled state).
   - Authenticated download, safe extraction, and SHA-256 verification of all hosted Gumroad ZIP packages (6 individual + bundle).
   - Direct inspection of Gumroad Settings -> Third-party analytics (Google Analytics Property ID field).
2. **OPTIONAL — Gumroad GA4 Measurement ID:** Completed-purchase conversion tracking remains unconfigured/unverified until `G-WQDDD9FCFY` is intentionally saved in Gumroad Third-Party Analytics and a live transaction is verified.
3. **OWNER APPROVAL — Production Promotion:** Only after all 7 public Gumroad listings and hosted downloads are verified complete, run `npx.cmd --yes wrangler pages deploy docs --project-name=getapexlocal --branch=main`.


---

## 14. Final Five-Listing Completion & Commercial Release Certification Addendum (Nov 27, 2026 — 13:07 CST)

### A. Execution Checkpoint & Isolation
- **Resumed From:** `cf0ce7132c76adacf3fcbce1f116b7b4fcbd991c` on `overhaul/2026-11-27-complete-repair`.
- **Environment Isolation:** Single dedicated browser worker; zero interference with other Antigravity jobs, browser servers, cookies, or global settings.
- **Website & Production Preservation:** Zero website files modified; `node scripts/test_finance.js` re-verified **16 / 16 PASS**; homepage badge `DataScrubber Offline • AgencyPixel Online Scanning` verified intact; preview `https://fb552571.getapexlocal.pages.dev` preserved; live production `5285d90b-f778-4710-b3b7-2859d04adba7` **100% UNTOUCHED**.

### B. Completed Authenticated Gumroad Verifications & Updates
1. **All 7 / 7 Public Listings Verified Live (`reports/GUMROAD_FINAL_VERIFICATION_2026-11-27.md`):**
   - `apex-pro-bundle` (`nvaeer`, `$179`): Preserved untouched; re-verified live + fresh screenshot.
   - `cutflow-pro` (`txxkel`, `$49`): Preserved untouched; re-verified live + fresh screenshot.
   - `clipbounty-studio` (`mvotk`, `$49`): Original backed up → Summary & Description updated (`PUT` 200) → reload-verified → publicly verified + screenshot.
   - `palletprofit-pro` (`qmmcoba`, `$39`): Original backed up → Summary & Description updated (`PUT` 200) → reload-verified → publicly verified + screenshot.
   - `showbuilder-pro` (`qlony`, `$49`): Original backed up → Summary & Description updated (`PUT` 200) → reload-verified → publicly verified + screenshot.
   - `datascrubber-pro` (`usbok`, `$39`): Original backed up → Summary & Description updated (`PUT` 200) → reload-verified → publicly verified + screenshot.
   - `agencypixel-hunter-pro` (`lukbvy`, `$59`): Original backed up → Summary & Description updated (`PUT` 200) → reload-verified → publicly verified + screenshot.
2. **All 7 / 7 Checkout Flows Inspected Read-Only:** Exact titles, exact prices (`$179` / `$49` / `$49` / `$39` / `$49` / `$39` / `$59`), seller `Apex Local Labs`, one-time payment (no recurring language), no auto-discounts, no outdated refund/license wording; no payment info entered and cart cleared.
3. **All 7 / 7 Affiliate Settings Verified (`reports/AFFILIATE_CONFIGURATION_FINAL_VERIFICATION.md`):** Every product enabled at **50%** (`$89.50` / `$24.50` / `$24.50` / `$19.50` / `$24.50` / `$19.50` / `$29.50` gross), `0` existing affiliates, Gumroad Affiliate Program (Discover 10%) opted in. Nothing modified.
4. **Hosted Download Integrity & SHA-256 Verification (`reports/GUMROAD_HOSTED_DOWNLOAD_INTEGRITY_FINAL.md`):** All 14 hosted ZIPs (6 individual + 8 bundle) downloaded and verified read-only (zero binaries/scripts executed). **6 / 6** hosted setup `.exe` installers match official SHA-256 hashes bit-for-bit; **6 / 6** Bundle Folder-1 ZIPs are byte-identical to the individual product ZIPs.
5. **GA4 Conversion Tracking Documented (`reports/GUMROAD_CONVERSION_TRACKING_FINAL.md`):** Settings → Third-party analytics is ON, `Google Analytics Property ID` (placeholder `G-ABCD232DSE`, expects GA4 measurement ID) is **empty**, no pixels/snippets configured. Left blank per instructions; completed purchases are not yet sent to `G-WQDDD9FCFY`.

### C. Remaining Non-Blocking Owner-Optional Items
1. **Production Promotion (Owner-Controlled):** Run `npx.cmd --yes wrangler pages deploy docs --project-name=getapexlocal --branch=main` when ready to promote preview `fb552571` to `https://getapexlocal.com` (instant rollback `5285d90b-f778-4710-b3b7-2859d04adba7` preserved).
2. **Optional Gumroad GA4 ID:** Enter `G-WQDDD9FCFY` in Gumroad Settings → Third-party analytics if completed-purchase GA4 tracking is desired.
3. **Optional Bundle Folder 2 Cleanup:** Remove the 2 byte-identical duplicate ZIPs (`PalletProfit`, `ShowBuilder`) in Folder 2 of `nvaeer/edit/content` so Bundle buyers see 6 files instead of 8.
4. **Optional CutFlow Cover Gallery Replacement:** `docs/assets/media/cutflow-cover.webp` still contains legacy graphic claims (`"3 seconds flat"`, `"CPU/GPU"`, `"Direct NLE Export"`), so it was not uploaded; generate a clean replacement graphic or fresh cursor-free UI capture before updating the Gumroad gallery cover.

---

## 15. Final Master Completion & Release Certification Addendum (Nov 27, 2026 — 15:15 CST)

### A. Execution Checkpoint, Isolation & Production Preservation
- **Resumed Commit:** `1bf921c6d6770a5a464ab79180f6b5bf4d6835f7` on `overhaul/2026-11-27-complete-repair`.
- **Absolute Isolation:** Executed via a single dedicated Gumroad browser worker (`206f6cc3-840e-4fbf-99b7-a55377aa07ef`); zero parallel browser workers; zero interaction with the owner's two other active Antigravity jobs, their repositories, browser profiles, cookies, or global settings.
- **Preview & Website Verification:** Latest preview `https://64321397.getapexlocal.pages.dev` (`64321397-f8f8-4840-8f39-f632877066e0`, branch `overhaul-preview`) independently verified: 11/11 key routes HTTP 200, `DataScrubber Offline • AgencyPixel Online Scanning` present, `Data & Agency Work 100% Offline` absent, `/assets/media/cutflow-cover.webp` served with exact SHA-256 `829B796EC55A7805073E05A1A2B54E20989CB13387B494337014FF06209683B8` (`94,448` B), `node scripts/test_finance.js` **16 / 16 PASS**, 0 console errors and 0 horizontal overflow on freshly captured preview screenshots. No website source rebuild required.
- **Production Preservation:** `https://getapexlocal.com` remains **100% UNTOUCHED** at protected production rollback `5285d90b-f778-4710-b3b7-2859d04adba7` (verified `/` serves legacy site `has_overhaul_badge=False`, `/support` HTTP 404).

### B. Completed Final Commercial Cleanup Items
1. **Complete Bundle (`nvaeer`) Duplicate ZIP Cleanup — COMPLETED (`reports/bundle-cleanup/FINAL_BUNDLE_CONTENTS_VERIFICATION.md`):**
   - Backed up and hash-verified both Folder 2 duplicates (`PalletProfit-Pro-Desktop-1.1.1-FIXED.zip` `4,950,895` B SHA-256 `D4A0300156C5F1011E1C176FCAB5D54980952212FC7E375A455E42E49D8C8840`; `ShowBuilder-Pro-Desktop-Download.zip` `5,179,401` B SHA-256 `981C66EB218DC65DE8DCCA6234E276DAEB0FDF9CD9F7861595C0D0C33CA9535E`), confirming bit-for-bit match to Folder 1.
   - Safely removed ONLY the two Folder 2 duplicates (zero customer-entitlement warnings; Folder 1 untouched; empty Folder 2 removed automatically).
   - Reload-verified **1 folder (`Untitled`) with all 6 unique ZIPs** and publicly verified `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` badge updated from `8 files · 47.5 MB` → **`Includes: 6 files · ZIP · 37.8 MB`**.
2. **Gumroad GA4 Purchase Tracking Configured — COMPLETED (`reports/GA4_GUMROAD_PURCHASE_TRACKING_FINAL.md`):**
   - Entered `G-WQDDD9FCFY` into `https://gumroad.com/settings/third_party_analytics` (`Google Analytics Property ID`), saved, and reload-verified persistence (all other pixels/snippets untouched).
   - Verified live on `apexlocallabs.gumroad.com/l/apex-pro-bundle`, `cutflow-pro`, and `gumroad.com/checkout`: `googletagmanager.com/gtag/js?id=G-WQDDD9FCFY` loads (HTTP 200) and fires `en=page_view` (HTTP 204). Observed honestly that Gumroad's native tag did not emit `view_item` or `add_to_cart`; `purchase` requires a real completed sale (not simulated); test cart item was removed cleanly.
3. **All Seven Public Gumroad Galleries & Checkouts Audited — COMPLETED (`reports/ALL_SEVEN_GUMROAD_GALLERY_AUDIT.md`):**
   - All 7 public listings verified HTTP 200, 0 broken images, exact pricing (`$179` / `$49` / `$49` / `$39` / `$49` / `$39` / `$59`), one-time payment, Perpetual Multi-PC commercial license, 30-day compatibility refund, and `support@getapexlocal.com`.
   - Visually inspected screenshots for all 7 galleries and documented legacy screenshot discrepancies vs. corrected descriptions.
4. **Final Affiliate Audit Re-Verified — COMPLETED (`reports/AFFILIATE_CONFIGURATION_FINAL_VERIFICATION.md`):**
   - Re-confirmed all 7 products ON at **50%** (`$89.50` / `$24.50` / `$24.50` / `$19.50` / `$24.50` / `$19.50` / `$29.50` gross) and Discover 10% opted IN; zero changes made.
5. **CutFlow Creative Assets Re-Verified — COMPLETED (`reports/CUTFLOW_GALLERY_CORRECTION_FINAL.md`):**
   - Original backup (`53,152` B, `6A2D5380...`), Cover PNG (`1280×720`, `272,484` B, `F74E419E...`), Thumbnail PNG (`600×600`, `94,643` B, `E823F48B...`), and live preview WebP (`1280×720`, `94,448` B, `829B796E...`) all verified and visually inspected.

### C. Exact Remaining Owner-Only Actions (2 Non-Technical Browser Auth / Upload Gates)
1. **Upload CutFlow Cover & Thumbnail in Gumroad (`txxkel` — ~2 minutes):** Automated upload was blocked by `webview_browser` returning `browser_sandbox/uploads/ is not provisioned for this request` (and per safety gate, the old cover was NOT removed first). Open `https://gumroad.com/products/txxkel/edit`, upload `reports/creative-assets/cutflow-pro-cover-final.png` as Cover and `reports/creative-assets/cutflow-pro-thumbnail-final.png` as Thumbnail, save, reload, then delete the single legacy cover (`Export Timeline XML / EDL`) and save.
2. **Optional — Configure GA4 Cross-Domain Domains (~2 minutes):** Automated edit was blocked when GA4's embedded `tagmanager.google.com` settings iframe redirected to `https://accounts.google.com` (protected auth origin). Open GA4 Admin → Data Streams → **GetApexLocal** (`16323207084` / `G-WQDDD9FCFY`) → **Configure tag settings** → **Configure your domains** → add `getapexlocal.com`, `apexlocallabs.gumroad.com`, and `gumroad.com` and save.
3. **Owner-Approved Production Promotion:** When ready to promote preview `64321397` to `https://getapexlocal.com`, run `npx.cmd --yes wrangler pages deploy docs --project-name=getapexlocal --branch=main` (instant rollback `5285d90b-f778-4710-b3b7-2859d04adba7` preserved).

---

## 16. Final Closeout Master Execution Addendum (Nov 27, 2026 — 16:08 CST)

### A. Checkpoint, Isolation & Production Preservation
- **Resumed Commit:** `ab64287081d68a8da56676eddd6dfbf625fd0ce4` on `overhaul/2026-11-27-complete-repair`.
- **Two Other Active Antigravity Jobs:** **100% UNTOUCHED** — single dedicated GetApexLocal browser worker, sequential execution, zero process kills, zero global `~/.gemini/config/mcp_config.json` modifications, zero shared cookie/profile modifications.
- **New Preview Deployment:** Staged verified `cutflow-cover-final.png` (`272,484` B, SHA-256 `F74E419EC3409B0350696C957DE5057771ADB40F1B419B544AD5719096A85AB4`) and `cutflow-thumbnail-final.png` (`94,643` B, SHA-256 `E823F48B5BB39AEB3A02DF160C503BE5BA052108F30807A5170F30BF2D68945F`) to `docs/assets/media/` and deployed to `--branch=overhaul-preview`: **`https://36f8e439.getapexlocal.pages.dev`** (Deployment ID **`36f8e439-29a3-4bfd-93f7-d5abefe17d50`**). Verified HTTP 200, `image/png`, exact bytes, dimensions, and SHA-256 hashes over HTTP. Prior preview `64321397-f8f8-4840-8f39-f632877066e0` preserved.
- **Production Preservation:** Live production `https://getapexlocal.com` remains **100% UNTOUCHED** at rollback deployment **`5285d90b-f778-4710-b3b7-2859d04adba7`** (`main`).

### B. Newly Completed Closeout Milestones
1. **CutFlow Pro (`txxkel`) Main Gumroad Cover Replaced & Legacy Cover Removed — `COMPLETE` & `VERIFIED` (`reports/CUTFLOW_GALLERY_CORRECTION_FINAL.md`):**
   - Gumroad MCP (`https://gumroad.com/antigravity/v1/mcp`) returned `401 Unauthorized` (requires interactive OAuth setup; global MCP config intentionally untouched).
   - Used Gumroad's native Cover **External link** uploader with `https://36f8e439.getapexlocal.pages.dev/assets/media/cutflow-cover-final.png` (`POST /links/txxkel/asset_previews` HTTP 200). Gumroad fetched and stored its own hosted copy (`https://public-files.gumroad.com/jjlkb3d55htr28jjt8ouv93wuv58` / public `wxjmcqxifmmtfylwnhs4i8tbhbj7`), reordered to position #1, saved, reload-verified, and publicly verified.
   - **After verification**, safely removed ONLY the legacy misleading cover (`ir2eueddlvjpbm1me2kup6d5y0fc` showing `Export Timeline XML / EDL` / `GPU Encode`), saved, reload-verified, and visually verified public `https://apexlocallabs.gumroad.com/l/cutflow-pro` (`$49`, 0 broken images, 0 carousel tabs; screenshot `reports/final-commercial-release-screenshots/gumroad_public_01_cutflow_gallery_updated_2026-11-27.png`).
2. **All Seven Listings, Complete Bundle (`nvaeer`), and Affiliates Re-Verified Read-Only — `VERIFIED`:**
   - Complete Bundle (`nvaeer`): 1 folder (`Untitled`), 6 unique ZIPs, 0 duplicates, `$179`, `Includes: 6 files · ZIP · 37.8 MB`.
   - All 7/7 public listings: HTTP 200, exact preserved prices (`$179` / `$49` / `$49` / `$39` / `$49` / `$39` / `$59`), 0 broken images, intact descriptions.
   - All 7/7 affiliate settings: enabled at `50%`, Discover `10%` opted in.
3. **Dual-Context GA4 Event Diagnostics — `VERIFIED` (Root Cause Documented in `reports/GA4_GUMROAD_PURCHASE_TRACKING_FINAL.md`):**
   - Tested in both authenticated browser and clean isolated headless Chromium context. `gtag/js?id=G-WQDDD9FCFY` loads (`HTTP 200`) and delivers `en=page_view` (`HTTP 204`) with 0 adblock/consent issues on product pages and checkout.
   - **Confirmed root cause:** Gumroad's built-in GA4 property ID integration does NOT emit `view_item` or `add_to_cart` (even for Gumroad's own `G-6LJN6D94N6`). Purchase event remains `NOT TESTED` (no fake sale generated); test cart item was removed cleanly.
4. **Full Website QA & Live Preview (`36f8e439`) Visual Inspection — `VERIFIED`:**
   - `node scripts/test_finance.js`: **16 / 16 PASS**.
   - `python scripts/run_full_qa.py`: **ALL CHECKS PASS (0 failures)** across 6 JS syntax checks, 16 financial groups, 96 HTML pages, and 69 Playwright desktop/tablet/mobile viewport runs.
   - Live preview `https://36f8e439.getapexlocal.pages.dev`: 8/8 checked routes HTTP 200, 0 console/page errors, 0 broken images, 0 horizontal overflow, homepage badge `DataScrubber Offline • AgencyPixel Online Scanning` verified; 4 fresh screenshots visually inspected.

### C. Exact Remaining Optional Owner Actions (0 Blocking Commercial or Website Defects)
1. **`OPTIONAL` / `BLOCKED` — CutFlow Pro Separate `600×600` Thumbnail (~30 seconds):** Gumroad's Thumbnail uploader has no External link option and `browser_sandbox/uploads/` is not provisioned. Upload `reports/creative-assets/cutflow-pro-thumbnail-final.png` on `https://gumroad.com/products/txxkel/edit` and save.
2. **`OPTIONAL` / `BLOCKED` — GA4 Cross-Domain Measurement (~2 minutes):** Open GA4 Admin → Data Streams → **GetApexLocal** (`16323207084` / `G-WQDDD9FCFY`) → **Configure tag settings** → **Configure your domains** in a normal desktop browser and add `getapexlocal.com`, `apexlocallabs.gumroad.com`, and `gumroad.com`, then save.
3. **`OWNER-CONTROLLED` — Production Promotion:** When ready to promote preview `36f8e439` to `https://getapexlocal.com`, run:
   `npx.cmd --yes wrangler pages deploy docs --project-name=getapexlocal --branch=main`
   (Instant rollback deployment `5285d90b-f778-4710-b3b7-2859d04adba7` remains preserved.)

---

## 17. Final Last-Mile Thumbnail, GA4 Event & Release Certification Addendum (Nov 27, 2026 — 17:19 CST)

### A. Checkpoint, Isolation & Production Preservation
- **Resumed Commit:** `4e58d042f3030bcf3e4d173a6b0706c297f60107` on `overhaul/2026-11-27-complete-repair`.
- **Fresh Pre-Edit Binary Patch:** `C:\Users\Shawn\.gemini\antigravity\brain\5d30ea39-5dab-4834-a5af-44b70c87d8c4\scratch\backup-pre-final-2026-11-27\overhaul_269bd5b_to_4e58d04.patch`.
- **Two Other Active Antigravity Jobs:** **100% UNTOUCHED** — single dedicated sequential GetApexLocal browser worker, zero parallel browser workers, zero global `mcp_config.json` edits, zero process kills, zero shared cookie/profile resets.
- **Preview & Website Health (`https://36f8e439.getapexlocal.pages.dev`, `36f8e439-29a3-4bfd-93f7-d5abefe17d50`):** Re-verified HTTP `200` on key routes (`/`, `/cutflow-pro`, `/support`, `/terms`, `/partners`, `/ebay-whatnot-fee-calculator`, `/tools/pallet-bid-calculator/`), homepage badge `DataScrubber Offline • AgencyPixel Online Scanning` present (`Data & Agency Work 100% Offline` absent), all three CutFlow assets (`cutflow-cover.webp`, `cutflow-cover-final.png`, `cutflow-thumbnail-final.png`) returning exact MIME types, dimensions, and SHA-256 hashes, and `node scripts/test_finance.js` passing **`16 / 16`**. No website rebuild or new deployment required.
- **Production Preservation:** `https://getapexlocal.com` remains **100% UNTOUCHED** at rollback deployment **`5285d90b-f778-4710-b3b7-2859d04adba7`** (`/` serves legacy production `has_overhaul_badge=False`, `/support` returns HTTP `404`).

### B. Completed Last-Mile Milestones
1. **CutFlow Pro (`txxkel`) Separate `600×600` Gumroad Thumbnail — `COMPLETE` & `VERIFIED` (`reports/CUTFLOW_THUMBNAIL_FINAL_STATUS.md`):**
   - Verified `reports/creative-assets/cutflow-pro-thumbnail-final.png` (`600 × 600`, `94,643` B, SHA-256 `E823F48B5BB39AEB3A02DF160C503BE5BA052108F30807A5170F30BF2D68945F`).
   - Staged into `browser_sandbox/uploads/` and uploaded via `setInputFiles` into Gumroad's Thumbnail `<input type="file">` (`POST /links/txxkel/thumbnails` → HTTP `200`, hosted at `https://public-files.gumroad.com/xofe5ysgsue91me45b9uzasrxim1`).
   - Saved (`PUT /links/txxkel` → HTTP `200`), reload-verified persistence with primary Cover (`https://public-files.gumroad.com/jjlkb3d55htr28jjt8ouv93wuv58`) untouched and primary, and verified visually in `https://gumroad.com/products` and `https://apexlocallabs.gumroad.com/l/cutflow-pro`.
2. **GA4 Native Events, Custom Snippet Runtime Architecture & Cross-Domain Verification (`reports/GA4_GUMROAD_PURCHASE_TRACKING_FINAL.md`):**
   - **Native Events (`VERIFIED`):** `gtag/js?id=G-WQDDD9FCFY` loads (HTTP `200`) and fires `en=page_view` (HTTP `204`) on product pages and checkout; native `view_item` and `add_to_cart` are not emitted by Gumroad.
   - **Custom Snippets Pilot Test (`DIAGNOSED` — `UNSUPPORTED` without duplicate `gtag.js`):** Pilot-tested `GA4 Product Events - CutFlow Pro (txxkel)` on `txxkel` (`Location: Product page`). Empirically verified that Gumroad loads custom snippets inside a bare cross-origin `https://gumroad-analytics.com/txxkel?location=product` iframe with **zero `gtag.js` loaded** and **zero access to the parent `apexlocallabs.gumroad.com` DOM/CTA**. Per strict no-duplicate-`gtag.js` and no-cross-origin-DOM-access rules, removed the pilot snippet cleanly (`0` custom snippets, `G-WQDDD9FCFY` ON, `0` duplicate tags) instead of installing dead no-op Product/Receipt snippets.
   - **Cross-Domain & `_gl=` (`BLOCKED` — 2-minute owner action):** GA4 Admin → Data Streams → GetApexLocal (`16323207084`) → **Configure tag settings** opened `<iframe title="Google Tag Manager" src="https://tagmanager.google.com/lite/...">`, which redirected to protected auth origin `https://accounts.google.com` (`401. That's an error`). Live click test from `https://getapexlocal.com/` → `https://apexlocallabs.gumroad.com/l/cutflow-pro` confirmed clean HTTP `200` navigation with `hasGl: false` (separate `cid`s across domains).
   - **Purchase Event (`NOT TESTED`):** No fake purchase created; requires a real future transaction.
3. **All Seven Galleries, Bundle (`nvaeer`), Pricing & Affiliates Re-Verified Read-Only (`VERIFIED`):**
   - `7 / 7` public listings HTTP `200`, `0` broken images, exact preserved prices (`$179` / `$49` / `$49` / `$39` / `$49` / `$39` / `$59`).
   - Complete Bundle (`nvaeer`): `1` folder (`Untitled`), `6` unique ZIPs, `0` duplicates, `Includes: 6 files · ZIP · 37.8 MB`.
   - `7 / 7` affiliate settings enabled at `50%` (`$89.50` / `$24.50` / `$24.50` / `$19.50` / `$24.50` / `$19.50` / `$29.50` gross), Discover `10%` opted IN.

### C. Final Remaining Owner Actions (0 Blocking Commercial or Website Defects)
1. **`OPTIONAL` / `BLOCKED` — GA4 Cross-Domain Measurement (~2 minutes in desktop browser):** Open GA4 Admin → Data Streams → **GetApexLocal** (`16323207084` / `G-WQDDD9FCFY`) → **Configure tag settings** → **Configure your domains** → add `getapexlocal.com`, `apexlocallabs.gumroad.com`, and `gumroad.com`, then click **Save** and verify `_gl=` on outbound Gumroad clicks.
2. **`NOT TESTED` (Passive Observation) — Live GA4 `purchase` Event:** Verify upon the first legitimate future customer sale (Gumroad's sales ledger remains authoritative).
3. **`OWNER-CONTROLLED` — Production Promotion:** When ready to promote preview `36f8e439` (`docs/`) to `https://getapexlocal.com`, run:
   `npx.cmd --yes wrangler pages deploy docs --project-name=getapexlocal --branch=main`
   *(Instant production rollback `5285d90b-f778-4710-b3b7-2859d04adba7` remains preserved.)*
