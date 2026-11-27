# GETAPEXLOCAL.COM — QA, AUTOMATED TESTING & VERIFICATION RESULTS

**Verification Date:** November 27, 2026  
**Tested Repository & Branch:** `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-overhaul` (`overhaul/2026-11-27-complete-repair`, commit `d29b9fc`)  
**Tested Live Preview Deployment:** `https://5e23803d.getapexlocal.pages.dev` (`https://overhaul-preview.getapexlocal.pages.dev`)  
*Every test result below was actually executed; zero results were inferred or assumed.*

---

## 1. Build & JavaScript Syntax Checks

| Check | Command Executed | Result | Details |
| :--- | :--- | :---: | :--- |
| Full static site rebuild & pricing sync | `python scripts/sync_pricing.py` | **PASS** | Rebuilt homepage, 6 product pages, free hub, 4 dedicated calculators, support/updates/legal pages, repaired 65 compare pages + 10 guides/tools, rebuilt `sitemap.xml` (92 URLs) & `llms.txt` with 0 errors and 0 warnings. |
| JavaScript syntax (`docs/_worker.js`) | `node --check` | **PASS** | Valid ES module Worker syntax. |
| JavaScript syntax (`docs/assets/js/marketplace-fees.js`) | `node --check` | **PASS** | Valid UMD financial engine. |
| JavaScript syntax (`docs/assets/js/pallet-ui.js`) | `node --check` | **PASS** | Valid browser UI binder. |
| JavaScript syntax (`docs/assets/js/flex-calculator.js`) | `node --check` | **PASS** | Valid compatibility layer. |
| JavaScript syntax (`docs/site-config.js`) | `node --check` | **PASS** | Valid config & single-load analytics engine. |
| JavaScript syntax (`docs/sw.js`) | `node --check` | **PASS** | Valid Service Worker syntax. |

---

## 2. Financial Engine & Whatnot US Fee Unit Tests (`node scripts/test_finance.js`)

| # | Test Fixture Executed | Expected | Observed | Status |
| :---: | :--- | :--- | :--- | :---: |
| 1 | Core formula at **0%, 50%, 100%, 200% target ROI** (`$5,000` MSRP, `35%` recov, eBay `13.25%`, `$220` freight, `0%` BP) | Max Bids: `$1,298.13` (0%), `$792.08` (50%), `$539.06` (100%), `$286.04` (200%) + exact round-trip ROI match | Exact match within `<0.05%` round-trip across all 4 targets | **PASS** |
| 2 | Full cost cascade with `10%` damage, `10%` unsold, `20` orders, `$50` seller ship, `10%` buyer's premium, `$200` freight, `$60` prep | Gross `$1,417.50`, Net Proceeds `$1,171.68`, Capital `$700.00`, Profit `$471.68`, ROI `67.38%`, BP round-trip `100.0%` | Exact match (zero double counting) | **PASS** |
| 3 | Negative-profit & unachievable target ROI (`$1,000` MSRP, `20%` recov, `$300` freight) | Negative profit & ROI; `maxBid = $0.00`; `isTargetRoiAchievable = false` | Exact match | **PASS** |
| 4 | Zero values (`$0` MSRP, `$0` freight, `$0` bid) | `0` revenue/profit/maxBid, `roiPct = null`, zero `NaN`/`Infinity` | Exact match | **PASS** |
| 5 | Invalid negative / non-numeric inputs (`-500` MSRP, `"abc"`, `150%` damage) | `valid = false` with explicit human-readable validation error messages | Exact match | **PASS** |
| 6 | Official Whatnot US 4-week tiers & categories + separate `2.9% + $0.30` processing on total buyer payment (`$100` item + `$10` buyer ship + `8%` tax = `$118.80`) | Standard General `8.0%`, Coins `4.0%`, Tier 3 Fashion `5.5%`, Tier 6 Coins `3.5%`; Commission `$8.00` (item only), Processing `$3.75` (`2.9% × $118.80 + $0.30`) | Exact match | **PASS** |
| 7 | Whatnot `$1,500` high-value cap on eligible categories (`$2,500` Coin sale vs `$2,500` General sale) | Coins commission = `4% × $1,500 = $60.00` (cap applied); General = `8% × $2,500 = $200.00`; Processing on full `$2,500` (`$72.80`) | Exact match | **PASS** |

---

## 3. Site-Wide Static HTML, SEO, Asset & Policy Crawl (`scripts/run_full_qa.py`)

Crawled all **96** HTML files in `docs/`:
- Broken internal links: **0** (**PASS**)
- Broken local assets (`img`, `video`, `poster`, `css`, `js`): **0** (**PASS**)
- Missing image `alt` attributes: **0** (**PASS**)
- Duplicate HTML IDs: **0** (**PASS**)
- H1 structure (exactly 1 `<h1>` per page): **96/96** (**PASS**)
- Valid extensionless canonical URLs (`https://getapexlocal.com/...`, zero `.html`): **96/96** (**PASS**)
- Complete Open Graph metadata (`og:title`, `og:description`, `og:image`): **96/96** (**PASS**)
- Valid JSON-LD structured data: **96/96** (**PASS**)
- Duplicate page `<title>` tags (excluding 301-redirected `free-tools.html`): **0** (**PASS**)
- Duplicate meta descriptions: **0** (**PASS**)
- UTF-8 mojibake corruption: **0** (**PASS**)
- Bare storefront Gumroad links (`https://apexlocallabs.gumroad.com`): **0** (down from 382) (**PASS**)
- Conflicting 14-day refund mentions: **0** (unified 30-day technical compatibility policy across all pages) (**PASS**)
- `sitemap.xml` validation: **92/92** canonical, extensionless, 200-OK, non-redirecting URLs (**PASS**)
- `robots.txt` validation: Preserves `Googlebot`, `Google-Extended`, `Bingbot`, `OAI-SearchBot`, `ChatGPT-User`, `GPTBot`, `PerplexityBot`, `ClaudeBot`, `anthropic-ai`, `Applebot-Extended`, and `Sitemap:` directive (**PASS**)

---

## 4. Playwright Chromium Multi-Viewport, Interactive & Visual QA

Executed in real headless Chromium across **22 core routes × 3 viewports** (`1440×900` desktop, `768×1024` tablet, `390×844` mobile = **66 route×viewport executions**):

| QA Test | Baseline (Before) | Overhaul (After) | Status |
| :--- | :--- | :--- | :---: |
| Desktop/Tablet/Mobile horizontal overflow | **5 failures** (`424px` home mobile, `46px` home tablet, `167px` Whatnot calc, `152px` pallet/whatnot tools) | **0px overflow across all 66 route×viewport runs** | **PASS** |
| Console errors / uncaught page errors / failed local requests | 0 on tested subset (`datascrubber-ui-demo.mp4` 404 on live) | **0 console errors, 0 page errors, 0 failed local requests, 0 broken images** | **PASS** |
| Cross-page Pallet Calculator parity (`/`, `/free`, `/tools/pallet-bid-calculator/`, `/embed/pallet-calc`) | Disagreed (`$649.06` / `159.6%` broken formula) | **100% identical across all 4 pages** (`Max Bid $539.06`, `Net $1,518.13`, `Profit +$798.13`, `ROI 110.9%`) | **PASS** |
| Pallet Calculator invalid input handling (`-100` MSRP) | No error state | Visible `role="alert"` validation error displayed | **PASS** |
| Whatnot US Tiered Fee Calculator (`$100` Coin, Standard tier, `$10` buyer ship, `8%` tax) | Outdated flat `10.9%` | Displays `4.00%` commission rate and `$3.75` payment processing (`2.9% × $118.80 + $0.30`) | **PASS** |
| Mobile navigation menu (390px) | Unverified across unified nav | Opens on click (`aria-expanded="true"`), closes cleanly on `Escape` | **PASS** |
| Contact form validation (`/contact`) | No form validation | Rejects invalid email / short message with accessible `role="alert"` | **PASS** |
| Visual QA screenshot review | Cluttered neon gradients, heavy overflow | Inspected rendered PNG screenshots (`homepage_desktop.png`, `homepage_mobile.png`, `cutflow-pro_desktop.png`, `free_desktop.png`, `support_desktop.png`) — refined `h1`/`h2` weight to crisp Segoe UI Bold (`700`) | **PASS** |

---

## 5. Live Cloudflare Pages Preview Edge Verification (`https://5e23803d.getapexlocal.pages.dev`)

Executed **26 live HTTP checks** against the Cloudflare edge Worker deployment:
- All 6 product pages, `/`, `/free`, `/support`, `/updates`, `/ebay-whatnot-fee-calculator`, `/tools/pallet-bid-calculator/`, `/tools/whatnot-fee-calculator/`, `/embed/pallet-calc`, `/compare/`, `/compare/cutflow-pro-vs-timebolt`, `/sitemap.xml`, `/robots.txt`, `/assets/media/datascrubber-ui-demo.mp4`, `/assets/js/marketplace-fees.js` → **`200 OK`** (**PASS**)
- `/pseo/agencypixel-vs-builtwith.html` → **`301`** → `/compare/agencypixel-vs-builtwith` (**PASS**)
- `/pseo/agencypixel-vs-builtwith` → **`301`** → `/compare/agencypixel-vs-builtwith` (**PASS**)
- `/free-tools` → **`301`** → `/free` (**PASS**)
- `/agencypixel-hunter-pro` → **`301`** → `/agencypixel-hunter` (**PASS**)
- `/bundle` → **`302`** → `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` (**PASS**)
- `/nonexistent-404-verify` → **`404 Not Found`** (**PASS**)
