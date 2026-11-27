# All Seven Gumroad Product Galleries — Final Visual & Accuracy Audit

**Audit Date:** November 27, 2026  
**Storefront:** Apex Local Labs (`https://apexlocallabs.gumroad.com`)  
**Verification Method:** Live authenticated & public inspection of all 7 product listings via dedicated Gumroad browser worker + direct visual inspection of all captured screenshots in `reports/final-commercial-release-screenshots/`.

---

## 1. Executive Summary

All **7 of 7** public Gumroad listings returned **HTTP 200**, had **0 broken images**, and confirmed intact updated product descriptions, exact pricing (`$179` / `$49` / `$49` / `$39` / `$49` / `$39` / `$59`), one-time payment terms, Perpetual Multi-PC commercial license, 30-day technical compatibility refund policy, and `support@getapexlocal.com`.

However, the **visual cover images** across the listings are legacy UI/web-prototype screenshots that contain discrepancies relative to the corrected product descriptions. Automated image replacement in Gumroad was blocked by the `webview_browser` sandbox (`browser_sandbox/uploads/ is not provisioned for this request`), so no live gallery images were deleted or replaced during this session.

---

## 2. Product-by-Product Gallery Audit Results

### 1. Complete 6-Tool Bundle (`nvaeer` — `$179`)
- **Public URL:** `https://apexlocallabs.gumroad.com/l/apex-pro-bundle`
- **Public File Badge:** `Includes: 6 files · ZIP · 37.8 MB` *(confirmed updated from 8 files after duplicate cleanup)*
- **Gallery Slides:** **6 slides** (one cover per included utility: AgencyPixel, ClipBounty, CutFlow, DataScrubber, PalletProfit, ShowBuilder)
- **Screenshots:** `reports/final-commercial-release-screenshots/gumroad_public_00_bundle_gallery_slide1.png` through `slide6.png`
- **Visual Discrepancies Found:** Inherits the same legacy UI screenshot discrepancies identified on the 6 individual product pages below (most materially CutFlow's `Export Timeline XML / EDL` + `GPU Encode`, DataScrubber's `Excel` + `E.164`, and ClipBounty's `Activate Windows` watermark).
- **Recommended Action:** Replace Slide 3 with `reports/creative-assets/cutflow-pro-cover-final.png` and refresh remaining slides during the next owner visual pass.

### 2. CutFlow Pro (`txxkel` — `$49`) — **UPDATED & VERIFIED (Nov 27, 2026 — 15:40 CST)**
- **Public URL:** `https://apexlocallabs.gumroad.com/l/cutflow-pro`
- **Public File Badge:** `Includes: 1 file · ZIP · 4.3 MB`
- **Gallery Slides:** **1 slide** — **NEW PRIMARY COVER LIVE** (`https://public-files.gumroad.com/wxjmcqxifmmtfylwnhs4i8tbhbj7`, uploaded via Gumroad External link from `https://36f8e439.getapexlocal.pages.dev/assets/media/cutflow-cover-final.png`). Legacy misleading cover (`Export Timeline XML / EDL` / `GPU Encode`) **REMOVED** after verification.
- **Thumbnail:** **COMPLETE & VERIFIED (Nov 27, 2026 — 16:52 CST)** — Separate `600×600` PNG (`reports/creative-assets/cutflow-pro-thumbnail-final.png`, `94,643` B, SHA-256 `E823F48B5BB39AEB3A02DF160C503BE5BA052108F30807A5170F30BF2D68945F`) uploaded via `POST /links/txxkel/thumbnails`, hosted at `https://public-files.gumroad.com/xofe5ysgsue91me45b9uzasrxim1`, saved, reload-verified, and confirmed in `https://gumroad.com/products`. See `reports/CUTFLOW_THUMBNAIL_FINAL_STATUS.md`.
- **Updated Screenshot:** `reports/final-commercial-release-screenshots/gumroad_public_01_cutflow_gallery_updated_2026-11-27.png` *(prior pre-update screenshot preserved at `gumroad_public_01_cutflow_gallery.png`)*
- **Visual Discrepancies Remaining:** **NONE** on primary cover (zero NLE XML/EDL, zero GPU encode, zero 3-second claims; 100% aligned with `$49` description).

### 3. ClipBounty Studio (`mvotk` — `$49`)
- **Public URL:** `https://apexlocallabs.gumroad.com/l/clipbounty-studio`
- **Public File Badge:** `Includes: 1 file · ZIP · 10.0 MB`
- **Gallery Slides:** **1 slide** (`https://public-files.gumroad.com/m1c0wg687kv9xo6j6dqh2oiecgrt`)
- **Screenshot:** `reports/final-commercial-release-screenshots/gumroad_public_02_clipbounty_gallery.png`
- **Visual Discrepancies Found (NON-BLOCKING / POLISH):**
  - Authentic Windows desktop app screenshot, but bottom-right shows an **"Activate Windows — Go to Settings to activate Windows"** OS watermark.
  - App footer displays `"Earn 50% Cash ($89.50/Sale)"` (Bundle affiliate payout amount shown on a `$49` individual product where 50% is `$24.50`).
- **Recommended Action:** Optional future clean screenshot capture without Windows activation watermark.

### 4. PalletProfit Pro (`qmmcoba` — `$39`)
- **Public URL:** `https://apexlocallabs.gumroad.com/l/palletprofit-pro`
- **Public File Badge:** `Includes: 1 file · ZIP · 4.7 MB`
- **Gallery Slides:** **1 slide** (`https://public-files.gumroad.com/l84smvpz48zjzei33gmpn6723nqh`)
- **Screenshot:** `reports/final-commercial-release-screenshots/gumroad_public_03_palletprofit_gallery.png`
- **Visual Discrepancies Found (MODERATE):**
  - Dropzone reads `"CSV, TSV, XLSX, XLS · 100% offline processing"` whereas the corrected description specifies primary `.csv` input (advising users to export `.xlsx`/PDF to UTF-8 `.csv` first) and discloses optional public Google Sheets/CSV URL fetch.
  - Condition sliders show `New/Retail 45%`, `Open Box 35%`, `Customer Returns 25%`, `Salvage 0%` (legacy prototype UI) instead of the shipped desktop default weights (`New 1.00`, `Refurb 0.80`, `Open Box 0.70`, `Customer Return 0.55`).
- **Recommended Action:** Replace with authentic current `PalletProfitPro.pyw` v1.1.1 desktop screenshot in a future owner upload pass.

### 5. ShowBuilder Pro (`qlony` — `$49`)
- **Public URL:** `https://apexlocallabs.gumroad.com/l/showbuilder-pro`
- **Public File Badge:** `Includes: 1 file · ZIP · 4.9 MB`
- **Gallery Slides:** **1 slide** (`https://public-files.gumroad.com/6c5yafe8tub1e5748iuy89ixx47z`)
- **Screenshot:** `reports/final-commercial-release-screenshots/gumroad_public_04_showbuilder_gallery.png`
- **Visual Discrepancies Found (MINOR):**
  - Legacy web-prototype UI showing `"Load 50-Item Sample"` (shipped app includes 30 built-in sample retail UPCs), `"Pull-Number Sheet"`, `"Add to Desktop"`, and `"After 10.9%+$0.30 fees"`.
- **Recommended Action:** Replace with authentic current `ShowBuilder_Pro.py` v1.0 desktop screenshot in a future owner upload pass.

### 6. DataScrubber Pro (`usbok` — `$39`)
- **Public URL:** `https://apexlocallabs.gumroad.com/l/datascrubber-pro`
- **Public File Badge:** `Includes: 1 file · ZIP · 5.2 MB`
- **Gallery Slides:** **1 slide** (`https://public-files.gumroad.com/az98ij30ca2odfa3d8xdngzvpewi`)
- **Screenshot:** `reports/final-commercial-release-screenshots/gumroad_public_05_datascrubber_gallery.png`
- **Visual Discrepancies Found (MATERIAL):**
  - Displays `"Load CSV / Excel / TXT (Merge Multi)"` / `"Upload messy CSV, TSV, TXT, or Excel files"` (shipped app processes CSV, TSV, and delimited TXT — not `.xlsx` Excel workbooks).
  - Displays `"SMS & Cold Calling: E.164 phone dedupe"` without US 10-digit qualification (description explicitly clarifies US 10-digit `+1XXXXXXXXXX` only, not global non-US E.164).
  - Displays `"Add to Desktop"` web-prototype button.
- **Recommended Action:** Replace with authentic current `DataScrubberPro.pyw` v1.0 desktop screenshot in a future owner upload pass.

### 7. AgencyPixel Hunter Pro (`lukbvy` — `$59`)
- **Public URL:** `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro`
- **Public File Badge:** `Includes: 1 file · ZIP · 8.7 MB`
- **Gallery Slides:** **1 slide** (`https://public-files.gumroad.com/rf74y19vstxmzxmsl1yd16fb01mh`)
- **Screenshot:** `reports/final-commercial-release-screenshots/gumroad_public_06_agencypixel_gallery.png`
- **Visual Discrepancies Found (MODERATE):**
  - Displays a `"Local Lead Finder"` tab and copy `"use the Local Lead Finder"` (description explicitly clarifies it is NOT a hosted prospect database; users supply their own `.csv`/`.txt` domain list).
  - Displays `"No GTM / GA4 / Ads tag"` (description clarifies it detects Meta Pixel, TikTok Pixel, GA4, and GTM — not Google Ads conversion tags).
  - Displays `"Add to Desktop"` web-prototype button.
- **Recommended Action:** Replace with authentic current `AgencyPixel_Hunter_Pro.py` v2.4.0 desktop screenshot in a future owner upload pass.
