# GETAPEXLOCAL.COM — FINAL CONSOLIDATED RELEASE HARDENING & DEPLOYMENT REPORT

**Execution Date:** November 27, 2026  
**Scope:** One consolidated release-hardening pass preserving the existing overhaul, fixing every remaining factual, financial, policy, support, and visual issue, verifying locally and on the live Cloudflare preview, and preparing production promotion without touching live production.

---

## 1. Repository, Safeguards & Preservation

| Asset / Field | Verified Value | Status |
| :--- | :--- | :--- |
| **Isolated Overhaul Repository** | `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-overhaul` | Verified & Active |
| **Git Branch** | `overhaul/2026-11-27-complete-repair` | Verified |
| **Baseline Snapshot Commit** | `269bd5b` (exact prod working tree copy of `5285d90b`) | Preserved |
| **Overhaul Commit** | `d29b9fc` (`feat(overhaul)...`) | Preserved |
| **Starting Commit (HEAD at job start)** | `5d3c2c048f25dbe2790abfd967f8b8ab6c68fe40` (`5d3c2c0`) | Clean at start |
| **Hardening Implementation Commit** | `2243117` (66 files changed, deployed to preview `27915284`) | Committed on overhaul branch |
| **Pre-Hardening Backup & Binary Git Patch** | `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\brain\5c50bd1e-9b94-4af5-9230-1eb92761a6cf\scratch\backup-2026-11-27-pre-hardening` (`existing_overhaul_269bd5b_to_HEAD.patch`, 10.71 MB + commit patches + source backups) | Created & Preserved |
| **Original Authoritative Git Repo** | `C:\Users\Shawn\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite` | **100% Untouched** (LastWrite `11/22/2026 19:32:39`) |
| **Original Website Backup** | `C:\Users\Shawn\Desktop\websitesales\apex_local_website_backup` | **100% Untouched** (LastWrite `11/20/2026 06:50:36`) |
| **Immutable Pre-Overhaul Snapshot** | `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-backup-20261127-prod-5285d90b` | **100% Untouched** (LastWrite `11/22/2026 19:32:39`) |
| **Production Rollback Deployment** | `5285d90b-f778-4710-b3b7-2859d04adba7` (`https://getapexlocal.com`, branch `main`) | **100% Untouched** |

### Changed Files Summary (Commit `2243117`)
- **Financial Engine & UI:** `docs/assets/js/marketplace-fees.js`, `docs/assets/js/pallet-ui.js`, `scripts/test_finance.js`
- **Build & QA Scripts:** `scripts/site_data.py`, `scripts/build_home_and_products.py`, `scripts/build_tools_and_support.py`, `scripts/repair_remaining_pages.py`, `scripts/run_full_qa.py`
- **Styling Polish (from Screenshot Visual QA):** `docs/assets/unified.css`
- **Rebuilt Site Pages:** `docs/index.html`, all 6 product pages, `docs/free.html`, `docs/free-tools.html`, `docs/ebay-whatnot-fee-calculator.html`, `docs/tools/whatnot-fee-calculator/index.html`, `docs/support.html`, `docs/terms.html`, `docs/updates.html`, `docs/contact.html`
- **Site-Wide Factual Cleanup:** 16 files in `docs/compare/*.html`, `docs/b-stock-manifest-guide.html`, `docs/clean-large-csv-guide.html`, `docs/compare-silence-removers.html`, 4 tool pages in `docs/tools/*/index.html` (removed legacy Whop links & false XML claims), all 6 `docs/pad/*.xml` files (regenerated with real installer sizes/filenames & accurate claims), `docs/rss.xml`, `docs/llms.txt`, `docs/llms-full.txt`
- **Reports & Screenshots:** `reports/GUMROAD_BUNDLE_DESCRIPTION_FINAL.md`, 10 PNGs in `reports/final-release-screenshots/`

---

## 2. Authoritative Official Sources Verified (November 27, 2026)

Both official Whatnot Help Center policies were fetched directly from `help.whatnot.com` Zendesk API endpoints on **November 27, 2026**:

1. **Official Whatnot Seller Fees (US Rate Card):**
   - URL: `https://help.whatnot.com/hc/en-us/articles/4847069165965-Whatnot-seller-fees`
   - API Metadata: `edited_at: 2026-11-25T23:54:33Z`, `updated_at: 2026-11-27T10:09:30Z`
   - Verified: 7 four-week rolling sales tiers (`Standard` $0–$14,999 through `Tier 6` $500,000+) across 6 verticals (`Sports`, `TCG`, `Fashion`, `Other Collectibles`, `Coins`, `Other`); commission charged on item sale price only; separate US payment processing of **2.9% + $0.30** on total buyer payment (item + buyer-paid shipping + tax).
2. **Official Whatnot Reduced Commission on High-Value Orders:**
   - URL: `https://help.whatnot.com/hc/en-us/articles/27912945518733-Reduced-Commission-on-High-Value-Orders`
   - API Metadata: `updated_at: 2026-11-21T19:08:21Z`
   - Verified: 0% base commission on portion of qualifying individual orders above **$1,500 USD**; standard tier commission on first $1,500; payment processing still applies to the full transaction value; limited-time promotion subject to change/termination without prior notice.
   - Exact Eligible Categories: `Comics & Anime`, `Toys & Hobbies`, `Coins & Money`, `Trading Card Games`, `Entertainment Cards`, `Bags & Accessories`, `Jewelry & Watches`, and **ONLY** the 7 Sports Singles subcategories (`Football Singles`, `Basketball Singles`, `Baseball Singles`, `Soccer Singles`, `Hockey Singles`, `UFC Singles`, `Wrestling Singles`).
   - Exact Exclusions: **Sports breaks**, **Surprise Products**, and all other non-qualifying categories/show formats.

---

## 3. Corrections Completed

### A. Gumroad Checkout Audit & Replacement Copy
- Inspected live `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` (`HTTP 200`, `$179.00`) and all 6 individual Gumroad product pages (`HTTP 200`: CutFlow `$49`, ClipBounty `$49`, PalletProfit `$39`, ShowBuilder `$49`, DataScrubber `$39`, AgencyPixel `$59` = **$284 combined value**, **$105 savings**).
- Confirmed existing live Gumroad bundle copy currently contains inaccurate claims (`"100% offline"` for all 6 apps, `"Export directly to DaVinci Resolve (EDL/FCPXML) and Premiere Pro"` for CutFlow, `"enrich with MSRP/eBay comps"` for PalletProfit, `"millions of records ... in milliseconds"` for DataScrubber).
- Checked Gumroad seller dashboard (`https://app.gumroad.com/products`) via browser session: redirected to `https://gumroad.com/login?next=%2Fproducts` (**NOT_AUTHENTICATED**; no passwords/MFA requested, no listing modified without auth).
- Prepared complete, ready-to-copy replacement listing copy in **`reports/GUMROAD_BUNDLE_DESCRIPTION_FINAL.md`** preserving the `$179` price, `$284` combined value, `$105` savings, accurate per-app networking disclosures, accurate CutFlow FFmpeg output scope, benchmark-backed DataScrubber claims, perpetual multi-PC commercial license, 30-day technical compatibility refund policy, Windows 10/11 64-bit requirements, SHA-256 verification guidance, and support/upgrade workflow.

### B. DataScrubber Pro Real Synthetic Benchmarks
Executed directly against the real `DataScrubberPro.pyw` processing engine (Python 3.15.1 on Windows 64-bit, all 6 scrubbing modules enabled: deduplication, email syntax/typo repair, burner/role filtering, phone standardization + extension split, name/company proper-casing, domain/state/ZIP normalization, writing both `_CLEAN` and `_REJECTED` CSVs to disk):

| Dataset Size | Input File Size | Uninstrumented Wall Time | Throughput | Peak Python Heap (`tracemalloc` run) | Clean Rows | Rejected Rows | Integrity & Accounting (`Clean + Rej = Raw`, 0 Dupes, 0 Unfixed Typos) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **10,000 rows** | 1.14 MB | **0.684 s** | 14,609 rows/s | 12.46 MB *(4.05–4.45s w/ tracemalloc)* | 7,501 | 2,499 | **PASS (0 errors)** |
| **50,000 rows** | 5.72 MB | **2.803 s** | 17,839 rows/s | 60.20 MB *(22.40–23.15s w/ tracemalloc)* | 37,501 | 12,499 | **PASS (0 errors)** |
| **100,000 rows** | 11.45 MB | **6.030 s** | 16,584 rows/s | 119.01 MB *(46.39–47.09s w/ tracemalloc)* | 75,001 | 24,999 | **PASS (0 errors)** |

Removed all `"millions of records in milliseconds"` / `"millions of rows in seconds"` claims across website pages, PAD XML files, `llms.txt`, and the prepared Gumroad description, replacing them with reproducible benchmark figures.

### C. Whatnot Financial Calculator & Regression Suite
- Preserved all 42 official US commission cells (7 tiers × 6 verticals) in `docs/assets/js/marketplace-fees.js`.
- Removed overgeneralized `highValueCapEligible: true` flags from `sports`, `fashion`, `collectibles`, `tcg`, and `coins` verticals.
- Separated **Base Commission Vertical** (`categoryId`) from **High-Value Order Promotion Eligibility** (`highValuePromoCategory`) in both `marketplace-fees.js` and `pallet-ui.js`.
- Modeled all 14 eligible categories/subcategories (including all 7 Sports Singles subcategories), explicit exclusions (`sports_breaks`, `surprise_products`, `nonqualifying_sports`, `nonqualifying_other`), and override guards (`isSportsBreak`, `isSurpriseProduct`).
- Kept uncertain vertical mappings (`Entertainment Cards`, `Jewelry & Watches`) unassumed so users explicitly choose their base commission vertical separately.
- Added visible limited-time promotion disclosure and direct links to BOTH official Whatnot Help Center policy pages in `pallet-ui.js` and `WHATNOT_TIER_TABLE_HTML`.
- Expanded `scripts/test_finance.js` to **16 comprehensive test groups** covering all 42 tier×category cells, all 14 eligible promo categories, all exclusions, exact threshold boundaries (`$1,499.99`, `$1,500.00`, `$1,500.01`, `$2,000.00`, `$2,500.00`), proof that the promo cap never removes payment processing, zero-value orders, shipping/tax bases, missing/invalid categories, negative/NaN/fractional inputs, penny rounding, and cross-page parity.

### D. Support & Installation Center + Verified SHA-256 Hashes
- Independently calculated SHA-256 hashes from all 6 actual released `.exe` binaries in `downloads/` and confirmed **6/6 exact byte-size and SHA-256 matches** against `installers_meta.json` and published site tables:
  - `CutFlow-Pro-Setup-1.0.0-x64.exe` (`1,222,656` bytes): `057575d4e6033f3e38c2309eb5770ea328b636c4d3f3e88e8d45e80f865a4228` — **VERIFIED**
  - `ClipBounty-Pro-Setup-1.0.0-x64.exe` (`3,209,728` bytes): `042ea67c050a5b2491e0d5500c00b3131b2a8a856af7ae01f34232852a65ae8c` — **VERIFIED**
  - `PalletProfit-Pro-Setup-1.1.1-x64.exe` (`1,313,280` bytes): `632af8a31461b7d116fb4b6b649bb9ce08badd53f3171bf1d9c3d24efd80e501` — **VERIFIED**
  - `ShowBuilder-Pro-Setup-1.0.0-x64.exe` (`1,134,080` bytes): `810e9e63b5de18740989d4e37fac855ec2c211051953e22b10e8abbbb8db458c` — **VERIFIED**
  - `DataScrubber-Pro-Setup-1.0.0-x64.exe` (`1,311,744` bytes): `458053a109503a5f0ecd148eeaa785c910928967b24023eb7e5fa733fea8328a` — **VERIFIED**
  - `AgencyPixel-Hunter-Pro-Setup-2.4.0.exe` (`1,902,592` bytes): `9f461399f52650d24318c06b1a0d1d9e969e0a7308cce1fe65f176fa48111a01` — **VERIFIED**
- Replaced placeholder `Get-FileHash .\Setup.exe -Algorithm SHA256` on `/support` and product pages with real installer filenames (`Get-FileHash -Path ".\CutFlow-Pro-Setup-1.0.0-x64.exe" -Algorithm SHA256`), bulk folder command (`Get-FileHash -Path ".\*.exe" -Algorithm SHA256 | Format-Table Path, Hash -AutoSize`), and the full 6-step extraction/verification/do-not-run-on-mismatch procedure.
- Added per-product dependencies (including FFmpeg via `winget install Gyan.FFmpeg`), output directories, first-run steps, known limitations, honest Windows SmartScreen notice (never advising disabling Windows Defender), and honest disclosure that `/contact` is a client-side validated `mailto:` composer rather than a server-side ticketing system.

### E. Unified 30-Day Refund Policy, Multi-PC License & Site-Wide Factual Cleanup
- **Refund Policy:** Zero `14-day` conflicts anywhere in `docs/`. Unified on the **30-Day Technical Compatibility Refund Policy** (30 calendar days, supported 64-bit Windows 10/11, installation/launch/documented-feature defect, email `support@getapexlocal.com` with receipt & error details for support opportunity, full 100% refund via Gumroad if unresolved).
- **Multi-PC License:** Unified across homepage, all 6 product pages, `/support`, `/terms`, `/compare/*`, `llms.txt`, PAD XMLs, and prepared Gumroad copy: perpetual commercial license covering the individual purchaser or purchasing business across multiple 64-bit Windows 10/11 PCs owned or controlled by that same licensee; non-transferable; prohibits redistribution, reselling, sublicensing, or sharing with unrelated individuals, businesses, or third parties.
- **Site-Wide Factual Repairs:** Eliminated all remaining affirmative CutFlow XML/EDL/FCPXML export claims across 13 `docs/compare/*.html` files and `docs/tools/silence-retention-calculator/index.html`; removed all remaining `https://whop.com/apexlocallabs` store links from 4 `docs/tools/*/index.html` pages; fixed all `"All 6 Offline"` bundle references in guides, `compare/`, and `rss.xml`; regenerated all 6 `docs/pad/*.xml` files from verified metadata.
- **Visual QA Fixes (found during manual screenshot review):**
  1. Expanded `#toolkit` pricing layout (`u-grid-toolkit`) so all 5 table columns (`Windows Utility`, `Category`, `Connectivity`, `Individual`, `All-6 Toolkit`) display without clipping at 1440px.
  2. Added `.u-pre-wrap` on `/support` PowerShell `<pre>` blocks so both SHA-256 commands are completely visible without horizontal clipping.
  3. Added `white-space: nowrap; flex-shrink: 0;` to `.u-badge-offline`, `.u-badge-online`, and `.u-badge-subtle` so badges stay crisp on a single line across tablet and mobile viewports.

---

## 4. Testing Evidence

| Command Executed | Result | Details |
| :--- | :--- | :--- |
| `python -m py_compile scripts/*.py` | **PASS** | 6/6 Python build & QA scripts compiled with 0 syntax errors |
| `node --check docs/**/*.js` | **PASS** | 6/6 JS files (`_worker.js`, `flex-calculator.js`, `marketplace-fees.js`, `pallet-ui.js`, `site-config.js`, `sw.js`) passed |
| `node scripts/test_finance.js` | **PASS** | **16/16** comprehensive financial & Whatnot fee test groups passed (42 tier×category cells, 14 eligible promo categories, all exclusions, boundary thresholds) |
| `python scripts/sync_pricing.py` | **PASS** | Rebuilt homepage, 6 product pages, calculators, support/terms/updates, 65 compare pages, guides, 4 tool pages, 6 PAD XMLs, `rss.xml`, `sitemap.xml` (92 URLs), `llms.txt` |
| `python scripts/run_full_qa.py` | **PASS** | **0 failures** across 96 static HTML pages (0 broken links, 0 broken local assets, 0 missing alt, 0 duplicate IDs/titles/descriptions, 0 mojibake, 0 14-day conflicts, 0 Whop links, 0 `Setup.exe`, 0 All-6-Offline claims, valid JSON-LD, GA4 `G-WQDDD9FCFY` verified) |
| Playwright Multi-Viewport QA (`run_full_qa.py`) | **PASS** | **23 routes × 3 viewports (1440×900, 768×1024, 390×844) = 69 runs**: 0 horizontal overflow, 0 console/page errors, 0 broken images, 0 failed local requests; mobile menu, contact form validation, cross-page pallet parity (`$539.06` / `110.9%`), and live Whatnot eligible vs. excluded `$2,500` promo fixtures all passed |
| `git diff --check` | **PASS** | Exit code 0 (zero whitespace/patch errors) |
| Visual Screenshot Inspection | **PASS** | All **10/10** PNGs in `reports/final-release-screenshots/` manually inspected; 3 visual clipping/wrapping defects discovered, fixed, rebuilt, re-tested, and visually re-verified |

### Release Visual QA Screenshots (`reports/final-release-screenshots/`)
1. `01_homepage_desktop.png` (1440×900)
2. `02_homepage_mobile.png` (390×844)
3. `03_homepage_tablet.png` (768×1024)
4. `04_pallet_calculator_desktop.png` (1440×900)
5. `05_pallet_calculator_mobile.png` (390×844)
6. `06_whatnot_calculator_desktop.png` (1440×900)
7. `07_whatnot_calculator_mobile.png` (390×844)
8. `08_support_center_desktop.png` (1440×900)
9. `09_support_center_mobile.png` (390×844)
10. `10_bundle_purchase_section_desktop.png` (1440×900)

---

## 5. Preview Deployment & Independent Live Verification Evidence

| Deployment | Cloudflare Deployment ID | Branch | Environment | URL | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **New Hardened Preview** | `27915284-0e9e-4bc0-95dd-445e4440a4f5` | `overhaul-preview` | Preview | `https://27915284.getapexlocal.pages.dev` (Alias: `https://overhaul-preview.getapexlocal.pages.dev`) | **LIVE & VERIFIED** |
| **Previous Preview (Reference)** | `5e23803d-8cbd-455b-b4fc-2ac68bd1b7f0` | `overhaul-preview` | Preview | `https://5e23803d.getapexlocal.pages.dev` | **Preserved (HTTP 200)** |
| **Live Production (Rollback)** | `5285d90b-f778-4710-b3b7-2859d04adba7` | `main` | Production | `https://getapexlocal.com` (`https://5285d90b.getapexlocal.pages.dev`) | **100% UNTOUCHED** |

### Independent Live Preview Checks (`https://27915284.getapexlocal.pages.dev`)
- **28/28 routes & assets returned HTTP 200** (`/`, all 6 product pages, `/free`, `/ebay-whatnot-fee-calculator`, `/tools/pallet-bid-calculator/`, `/tools/whatnot-fee-calculator/`, `/embed/pallet-calc`, `/support`, `/terms`, `/updates`, `/contact`, `/about`, `/privacy-policy`, `/partners`, `/compare/`, `/sitemap.xml`, `/robots.txt`, `/llms.txt`, `/site-config.js`, `/assets/js/marketplace-fees.js`, `/assets/js/pallet-ui.js`, `/assets/media/cutflow-ui.webp`, `/assets/media/datascrubber-ui-demo.mp4`).
- **Redirects & 404 verified:**
  - `/pseo/agencypixel-vs-builtwith.html` → `301` → `/compare/agencypixel-vs-builtwith`
  - `/free-tools` → `301` → `/free`
  - `/bundle` → `302` → `https://apexlocallabs.gumroad.com/l/apex-pro-bundle`
  - `/non-existent-release-check-404` → `404` with `noindex, follow`
- **Live Playwright Calculator Verification on `https://27915284.getapexlocal.pages.dev`:**
  - Whatnot `$2,500` **Football Singles** (`sports` Standard 8%): `$120.00` commission (`$1.5k cap`) + `$72.80` processing — **PASS**
  - Whatnot `$2,500` **Sports Breaks** (`sports` Standard 8%, Excluded): `$200.00` full commission + `$72.80` processing — **PASS**
  - Whatnot `$2,500` **Surprise Products** (`coins` Standard 4%, Excluded): `$100.00` full commission + `$72.80` processing — **PASS**
  - Whatnot `$2,500` **Coins & Money** (`coins` Standard 4%, Eligible): `$60.00` commission (`$1.5k cap`) + `$72.80` processing — **PASS**
  - Homepage `/` Pallet Calculator (`$5,000` MSRP fixture): `$539.06` Max Bid, `$1,518.13` Net Proceeds, `+$798.13` Profit, `110.9%` ROI — **PASS**
- **Production Untouched Verification:** `https://getapexlocal.com/` returns HTTP 200 serving legacy production (`5285d90b`), and `https://getapexlocal.com/support` returns HTTP 404, independently confirming production has NOT been modified.

---

## 6. Remaining Owner-Controlled Actions (Clearly Separated)

The following items genuinely require authenticated owner account access and were **not** performed or falsely marked complete:

1. **Update Live Gumroad Bundle Listing Description (Priority — Owner Action Required):**
   - **Blocker:** Gumroad seller dashboard (`https://app.gumroad.com/products`) redirected to `https://gumroad.com/login?next=%2Fproducts` (not authenticated).
   - **Action:** Sign in to Gumroad, open **`apex-pro-bundle`** (`https://apexlocallabs.gumroad.com/l/apex-pro-bundle`), and paste the complete, verified replacement summary and description from **`reports/GUMROAD_BUNDLE_DESCRIPTION_FINAL.md`**. Keep the `$179` price, product slug, files, affiliate settings, and sales history untouched.
   - **Also recommended:** Review the 6 individual Gumroad product descriptions (`agencypixel-hunter-pro` currently says `"Offline B2B Lead Gen..."` in its short meta description) and align any remaining inaccurate offline/XML/benchmark wording while logged in.
2. **Promote Hardened Preview to Production (`getapexlocal.com`) When Ready:**
   - Review the live preview at `https://27915284.getapexlocal.pages.dev` (or `https://overhaul-preview.getapexlocal.pages.dev`).
   - When satisfied, promote `docs/` to Cloudflare Pages production:
     ```powershell
     Set-Location "C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-overhaul"
     npx.cmd --yes wrangler pages deploy docs --project-name=getapexlocal --branch=main
     ```
   - Instant rollback remains available at Cloudflare deployment `5285d90b-f778-4710-b3b7-2859d04adba7`.
3. **Optional Post-Release Follow-Ups:**
   - **Gumroad GA4 Purchase Tracking:** Paste `G-WQDDD9FCFY` into Gumroad Settings → Third-party analytics if you want server-side completed-purchase conversion tracking (website currently tracks outbound `purchase_button_click` / `bundle_button_click` accurately without misclassifying clicks as purchases).
   - **GitHub Remote Sync:** Merge/PR `overhaul/2026-11-27-complete-repair` to GitHub when ready (untouched during this execution).
   - **Future Desktop App Builds:** Replace legacy `whop.com/apexlocallabs/` links inside desktop app Python source ribbons/READMEs in the next binary release and consider EV/Trusted code-signing to remove Windows SmartScreen "Unknown Publisher" dialogs.
