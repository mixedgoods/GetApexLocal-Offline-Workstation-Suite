# GETAPEXLOCAL.COM — COMPLETE TECHNICAL, CONVERSION, SEO & PRODUCT AUDIT

**Audit Date:** November 27, 2026  
**Target Website:** `https://getapexlocal.com/`  
**Live Production Deployment Audited:** Cloudflare Pages `5285d90b-f778-4710-b3b7-2859d04adba7` (`https://5285d90b.getapexlocal.pages.dev`)  
**Authoritative Repository Identified:** `C:\Users\Shawn\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite` (GitHub remote: `mixedgoods/GetApexLocal-Offline-Workstation-Suite`, local HEAD `5030518` with 48 unpushed commits + 372 modified & 45 untracked working-tree files matching live production `docs/`).  
**Immutable Pre-Overhaul Backup Created:** `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-backup-20261127-prod-5285d90b`  
**Isolated Overhaul Working Copy & Branch:** `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-overhaul` on branch `overhaul/2026-11-27-complete-repair`  
**Untouched Production Backup Preserved:** `C:\Users\Shawn\Desktop\websitesales\apex_local_website_backup` (never overwritten).

---

## 1. Executive Summary of Verified Baseline Defects

A full static crawl of all 155 baseline HTML files in `docs/`, live HTTP/redirect checks against `https://getapexlocal.com/` and `https://www.getapexlocal.com/`, live Gumroad checkout verification, source-code inspection of all six Windows desktop applications, and 57 multi-viewport Playwright Chromium tests (1440px, 768px, 390px) verified the following defects:

| Severity | Category | Verified Defect |
| :--- | :--- | :--- |
| **Critical** | Calculators (Math & Parity) | Pallet calculators used conflicting, mathematically broken formulas. `flex-calculator.js` divided `Profit / Bid` (ignoring `$220` freight in invested capital, inflating ROI from **110.9%** to **159.6%**) and computed `Max Bid = Net Payout / 2` (**$649.06** instead of **$539.06**), telling buyers to overbid by **$110** on a `$5,000` MSRP pallet. |
| **Critical** | Whatnot Fees | Calculators and copy used outdated flat Whatnot rates (`10.9%` / `11.5%`), omitting the `$0.30/order` fee, misapplying `2.9%` to item price instead of total buyer payment (item + shipping + tax), and ignoring Whatnot's US rolling 4-week volume tiers, category differences (Coins & Money `4%`), and `$1,500` high-value cap. |
| **Critical** | Product Accuracy | Multiple pages (`cutflow-pro.html`, `compare/cutflow-pro-vs-timebolt.html`, `compare/davinci-resolve-silence-cut-xml-generator.html`, `compare/premiere-pro-jump-cut-xml-export.html`) promised **Premiere Pro / DaVinci Resolve XML timeline export**, which does **not** exist in `CutFlow_Pro.pyw` (`CutFlow_Pro.pyw` renders cut MP4/audio via FFmpeg). |
| **Critical** | Privacy / Network Accuracy | `AgencyPixel Hunter Pro` and site-wide trust copy implied "100% offline" execution even though `AgencyPixel_Hunter_Pro.py` requires an active internet connection to fetch and scan target websites. |
| **Critical** | Mobile Usability | Severe horizontal overflow confirmed via Playwright Chromium: Homepage `/` overflowed by **424px** on mobile (390px) and **46px** on tablet (768px); `/ebay-whatnot-fee-calculator` overflowed **167px**; `/tools/pallet-bid-calculator/` and `/tools/whatnot-fee-calculator/` overflowed **152px**. |
| **High** | Technical SEO (Duplicate Content & Redirecting Sitemap) | All 60 pages in `docs/pseo/` were exact duplicates of `docs/compare/` (duplicate titles and meta descriptions). Worse, `sitemap.xml` listed 60 `/pseo/<slug>.html` URLs that all returned **HTTP 308 Permanent Redirect** to extensionless URLs on Cloudflare Pages. |
| **High** | Legal / Policy Conflict | Homepage and all 6 product pages advertised a **"14-Day 'Runs on Your PC' Refund Guarantee"**, directly conflicting with `terms.html` and `contact.html` (**"30-Day Technical Support & Refund Policy"**). |
| **High** | Pricing Parity | Live Gumroad checkout for `apex-pro-bundle` is **$179.00** (verified via live HTTP inspection), while `about.html`, `free.html`, and `free-tools.html` still contained stale `$149` bundle references alongside `$179`. |
| **High** | Security / Installer Trust | Product pages and homepage instructed users to click Windows SmartScreen *"More info → Run anyway"* while making unsupported *"100% clean, virus-scanned, sandbox-isolated"* assurances, without publishing SHA-256 verification checksums. |
| **High** | Product Demos & Media | Three product pages (`clipbounty-studio`, `showbuilder-pro`, `agencypixel-hunter`) reused the same generic YouTube video (`jDBiZeON0Ys`) instead of real per-product UI demos, `datascrubber-ui-demo.mp4` returned **404** on live production despite existing in local backup media, and product pages hardcoded `cutflow-ui.webp` in lightbox templates. |
| **Medium** | Conversion & Checkout Links | **382** outbound links pointed to bare `https://apexlocallabs.gumroad.com` storefront instead of exact product checkout pages. All 6 product pages failed to load `/site-config.js`, while `index.html` and legacy pages risked duplicate GA4 initialization. |
| **Medium** | Social Meta & Encoding | **139** pages lacked `og:image`; `og:url` on product pages pointed to `.html` URLs; UTF-8 mojibake (`Ã©`, `â€”`) appeared in 4 HTML files and `docs/robots.txt`. |
| **Medium** | Homepage IA & Retention | Homepage mixed products across unordered cards instead of grouping into the three target audiences (Video Creation, Reselling, Data & Agency), lacked a dedicated post-purchase onboarding/support hub (`/support`) or public changelog (`/updates`), and contained unsupported marketing copy (e.g., `"highest-converting cold email pitch"`). |

---

## 2. Live Production HTTP, Redirect & Checkout Verification (Baseline)

Verified directly against live endpoints on November 27, 2026:
- `https://getapexlocal.com/` → `200 OK`
- `https://www.getapexlocal.com/` → `301` → `https://getapexlocal.com/`
- `https://www.getapexlocal.com/cutflow-pro?test=1` → `301` → `https://getapexlocal.com/cutflow-pro?test=1` (preserves path & query string)
- `https://getapexlocal.com/pseo/agencypixel-vs-builtwith.html` → `308` → `/pseo/agencypixel-vs-builtwith` (confirmed redirecting sitemap defect)
- `https://getapexlocal.com/assets/media/datascrubber-ui-demo.mp4` → `404 Not Found`
- Live Gumroad checkout destinations & verified prices:
  - `https://apexlocallabs.gumroad.com/l/cutflow-pro` → `200 OK` (`$49.00`)
  - `https://apexlocallabs.gumroad.com/l/clipbounty-studio` → `200 OK` (`$49.00`)
  - `https://apexlocallabs.gumroad.com/l/palletprofit-pro` → `200 OK` (`$39.00`)
  - `https://apexlocallabs.gumroad.com/l/showbuilder-pro` → `200 OK` (`$49.00`)
  - `https://apexlocallabs.gumroad.com/l/datascrubber-pro` → `200 OK` (`$39.00`)
  - `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` → `200 OK` (`$59.00`)
  - `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` → `200 OK` (`$179.00`)
  - `https://apexlocallabs.gumroad.com/affiliates` → `200 OK`

---

## 3. Factual Desktop Application Audit (Verified from Source Code)

Every product capability was verified directly from source files in `scratch/`:
1. **CutFlow Pro (`CutFlow_Pro.pyw`, v1.0):** 100% offline (`0` network calls), FFmpeg `libx264` CPU silence cutting (`-35 dB` default, `0.08s` breath padding), `-14 LUFS` `loudnorm`, batch folder mode. Inputs: `.mp4/.mov/.mkv/.avi/.webm/.flv/.wav/.mp3/.m4a/.aac/.flac/.ogg`. Outputs: cut `.mp4`/audio. **Does NOT export Premiere/DaVinci XML/EDL.**
2. **ClipBounty Studio (`ClipBounty_Studio.py`, v1.0):** Local FFmpeg 9:16 split-screen stacking & burned caption rendering (`libx264` + AMD `amf`). Core rendering runs offline; strictly optional BYO-key OpenAI/Groq API hooks and optional URL download use network only if invoked.
3. **PalletProfit Pro (`PalletProfitPro.pyw`, v1.1.1):** Local CSV manifest cleaner, column auto-detection, condition classifier, bid calculator, scrubbed CSV export. Core runs offline; optional public Google Sheets/Drive CSV URL fetch uses network only if user pastes a URL.
4. **ShowBuilder Pro (`ShowBuilder_Pro.py`, v1.0):** Local USB/Bluetooth HID barcode scanner intake, custom SKU memory, CSV import, Whatnot Seller Hub & eBay bulk CSV export. Optional 2-second OpenFoodFacts public barcode lookup degrades gracefully offline.
5. **DataScrubber Pro (`DataScrubberPro.pyw`, v1.0):** 100% offline (`0` network calls). Deduplicates `.csv/.tsv/.txt`, cleans whitespace/encoding, normalizes names/companies/phones, validates email syntax, and exports both `CLEAN` and `REJECTED` audit CSVs. (Does not perform live SMTP mailbox pinging.)
6. **AgencyPixel Hunter Pro (`AgencyPixel_Hunter_Pro.py`, v2.4.0):** Multi-threaded local Windows HTTP/HTTPS scanner reading `.csv/.txt` domain lists to detect Meta/Facebook Pixel, TikTok Pixel, GA4, GTM, Shopify, WordPress, Wix, Squarespace, Webflow, HubSpot, and visible public contacts. **Requires active internet connection to fetch target URLs; zero cloud storage or per-credit billing.**
