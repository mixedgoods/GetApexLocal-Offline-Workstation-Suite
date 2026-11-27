# GETAPEXLOCAL.COM — COMPLETE FIX LOG

**Branch:** `overhaul/2026-11-27-complete-repair`  
**Baseline Snapshot Commit:** `269bd5b` (exact working-tree copy of Cloudflare Pages production deployment `5285d90b`)  
**Overhaul Implementation Commit:** `d29b9fc`

---

## 1. Financial Model & Calculator Overhaul (Critical Fixes)

| File Modified / Added | Before | After |
| :--- | :--- | :--- |
| `docs/assets/js/marketplace-fees.js` *(new)* | Fragmented, inconsistent inline formulas across 6+ pages; ignored freight in invested capital; flat Whatnot `10.9%`/`11.5%` rates. | Single dual-environment (Browser + Node.js) `ApexFinance` engine implementing exact `ROI = Profit / Total Invested Capital` and `Max Bid = (Net Proceeds / (1 + r) - Other Acquisition Costs) / (1 + Buyer's Premium)` with zero double counting, damage & unsold allowances, and official US Whatnot rolling 4-week commission tiers (6 categories × 7 tiers, `$1,500` high-value cap) + separate `2.9% + $0.30` payment processing on total buyer payment. |
| `docs/assets/js/pallet-ui.js` *(new)* | Homepage, `/free`, `/tools/pallet-bid-calculator/`, and `/embed/pallet-calc` disagreed mathematically. | Unified interactive calculator binder mounting identical Pallet Max-Bid and Whatnot US Tiered Fee calculators across all pages with transparent line-item breakdown tables, validation error alerts, and `"Estimated maximum bid based on your assumptions"` wording. |
| `docs/assets/js/flex-calculator.js` | Computed broken `maxSafeBid = netPayout / 2` and `roi = netProfit / cost`. | Refactored to delegate directly to `window.ApexFinance.calculatePalletMetrics()`. |
| `docs/free.html`, `docs/free-tools.html`, `docs/ebay-whatnot-fee-calculator.html`, `docs/tools/pallet-bid-calculator/index.html`, `docs/tools/whatnot-fee-calculator/index.html`, `docs/embed/pallet-calc.html` | Outdated fees, mobile horizontal overflow (`152px–167px`), inconsistent math. | Rebuilt on `unified.css` + `ApexFinance` + `ApexCalcUI`; verified `0px` mobile overflow and exact penny-for-penny cross-page parity (`$539.06` max bid, `110.9%` ROI on the `$5,000` MSRP fixture). |
| `docs/b-stock-manifest-guide.html` | HowTo schema & article body instructed `"Divide Net Payout by 2 for 100% ROI"`. | Updated formula in both HowTo JSON-LD and prose to the exact target-ROI max-bid equation. |

---

## 2. Homepage & Six Product Pages Rebuild

| File Modified | Key Improvements Implemented |
| :--- | :--- |
| `docs/assets/unified.css` | Replaced overly bright neon-pink gradients with a cohesive dark slate workstation design system (`#080d17` / `#111c30`), WCAG AA contrast, refined Segoe UI Bold (`700`) typography, visible `:focus-visible` focus rings, `@media (prefers-reduced-motion: reduce)`, responsive `.u-table-wrap` scroll wrappers, and zero horizontal overflow at 390px/768px/1440px. |
| `docs/index.html` | Rebuilt hero (`"Practical Windows software. One-time pricing. No mandatory subscriptions."`), primary & secondary CTAs, 3 clear audience entry points (Video Creation, Reselling & Liquidation, Data & Agency Work), 6 consistent product cards grouped by audience, real local MP4 demo video switcher for all 6 tools, unified Pallet Max-Bid calculator, `$284` vs `$179` Complete Toolkit comparison, honest publisher signing & SHA-256 checksum table, non-fabricated verification section, FAQ accordion, and structured footer. |
| `docs/cutflow-pro.html`, `docs/clipbounty-studio.html`, `docs/palletprofit-pro.html`, `docs/showbuilder-pro.html`, `docs/datascrubber-pro.html`, `docs/agencypixel-hunter.html` | Rebuilt all 6 pages with all 18 required elements: audience, problem, verified capabilities, step-by-step workflow, real input/output formats, hardware/OS requirements, real screenshots, real per-product local MP4 demo video, realistic worked example, honest known limitations (removing false CutFlow XML export claims and clarifying AgencyPixel internet requirement), privacy/network table, SHA-256 verification & installation guide, license/update policy, `$39–$59` & `$179` bundle pricing, unified 30-day refund policy, support path, and valid `SoftwareApplication` + `FAQPage` + `BreadcrumbList` JSON-LD. |
| `docs/assets/media/datascrubber-ui-demo.mp4`, `docs/assets/media/showbuilder-scanner-live.mp4` *(added)* | Restored missing local UI demo videos from backup media so all 6 products have working local MP4 demonstrations (`0` 404s). |

---

## 3. Retention, Documentation, Policy & Analytics Fixes

| File Modified / Added | Key Improvements Implemented |
| :--- | :--- |
| `docs/support.html` *(new)* | Added complete post-purchase onboarding hub: 3-step Windows installation guide, PowerShell `Get-FileHash` SHA-256 verification, 5-minute first-use walkthroughs for all 6 utilities, troubleshooting checklist, lifetime update explanation, individual-to-toolkit bundle upgrade credit path, consent-based Gumroad release notifications, and honest verified Gumroad review/feedback pathway. |
| `docs/updates.html` *(new)* | Added public Release Notes & Changelog covering all 6 desktop utilities and the November 2026 unified financial/Whatnot US fee schedule update. |
| `docs/terms.html`, `docs/contact.html`, `docs/about.html`, `docs/privacy-policy.html`, `docs/partners.html`, `docs/404.html` | Resolved the 14-day vs 30-day refund contradiction into one consistent **30-Day Technical Compatibility Refund Policy** across all pages; rebuilt Contact page with accessible client-side email/message validation; cleaned Partner page of exaggerated reply-rate claims; ensured `404.html` is `noindex, follow`. |
| `docs/site-config.js` | Consolidated pricing, checkout mappings, refund policy, and single-load GA4 (`G-WQDDD9FCFY`, guarded against duplicate pageviews) with semantic events (`view_product_page`, `free_tool_use`, `product_demo_play`, `purchase_button_click`, `bundle_button_click`, `affiliate_referral_click`, `support_request_submit`) clearly distinguishing outbound clicks from completed purchases. |

---

## 4. Technical SEO, Comparison Pages & Infrastructure Fixes

| File Modified / Removed | Key Improvements Implemented |
| :--- | :--- |
| `docs/pseo/` *(removed)* + `docs/_worker.js` + `docs/_redirects` | Eliminated 60 exact-duplicate pages by consolidating `/pseo/<slug>` and `/pseo/<slug>.html` via single-hop **301 Permanent Redirect** to canonical extensionless `/compare/<slug>`, preserving 100% of external backlink equity. |
| `docs/compare/*.html` (65 files) + guides & remaining `/tools/*` pages | Fixed extensionless canonicals (`/compare/<slug>`), added missing `og:title`/`og:description`/`og:image`, replaced all 382 bare Gumroad storefront URLs with mapped product checkout URLs, removed false CutFlow XML export claims (and added explicit Factual Scope Notes on XML-titled comparison pages), corrected AgencyPixel "offline" language, normalized refund/pricing references, fixed UTF-8 mojibake, and added mobile table overflow protection. |
| `docs/sitemap.xml` | Rebuilt with **92** clean, canonical, extensionless (or trailing-slash directory) `200 OK` URLs — zero `.html` redirects, zero `/pseo/` duplicates, zero `/free-tools`, zero `404`s; added `/support` and `/updates`. |
| `docs/robots.txt`, `docs/llms.txt`, `docs/llms-full.txt` | Preserved all legitimate search and AI crawler directives (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `OAI-SearchBot`, etc.), fixed UTF-8 encoding in `robots.txt`, and updated `llms.txt` / `llms-full.txt` with 100% accurate pricing, capabilities, and networking disclosures. |
| `scripts/` *(build & QA toolchain)* | Created reproducible single-source-of-truth build and QA scripts: `site_data.py`, `build_home_and_products.py`, `build_tools_and_support.py`, `repair_remaining_pages.py`, `sync_pricing.py`, `test_finance.js`, and `run_full_qa.py`. |
