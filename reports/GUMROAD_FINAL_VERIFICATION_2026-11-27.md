# Gumroad Final Listing Audit & Verification Report

**Audit Date:** November 27, 2026  
**Gumroad Account:** Apex Local Labs (`https://apexlocallabs.gumroad.com`)  
**Dashboard Authentication Status:** **NOT_AUTHENTICATED** (`https://app.gumroad.com/products` redirected to `https://gumroad.com/login?next=%2Fproducts`).  
*Per security and honesty rules, no credentials or MFA codes were requested, no authentication bypass was attempted, no live listings were modified without authentication, and no unperformed edits are claimed as complete.*

---

## 1. Status of All Seven Existing Public Gumroad Listings

| # | Product Name | Public URL & Checkout Code | Live Price | Delivery Metadata | Live Public Copy Audit Result | Replacement Copy Prepared | Live Update Published? |
| :-: | :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| 0 | **Complete 6-Tool Bundle**<br>(`The Ultimate Creator, Reseller & Agency 6-Tool Pro Bundle`) | `https://apexlocallabs.gumroad.com/l/apex-pro-bundle`<br>(`product=nvaeer`) | **$179**<br>($284 value, Save $105) | `8 files · ZIP · 47.5 MB` | **DEFECTIVE (Needs Owner Paste):** Claims all 6 apps are "100% offline", CutFlow exports DaVinci EDL/FCPXML & Premiere Pro, PalletProfit enriches with MSRP/eBay comps, DataScrubber cleans "millions of records in milliseconds" & E.164 international; literal `---` / `###` markdown at bottom | `reports/gumroad-final-copy/00-COMPLETE-BUNDLE.md` & `reports/GUMROAD_BUNDLE_DESCRIPTION_FINAL.md` | **NO — Owner Login Required** |
| 1 | **CutFlow Pro**<br>(`CutFlow Pro (Desktop Edition)`) | `https://apexlocallabs.gumroad.com/l/cutflow-pro`<br>(`product=txxkel`) | **$49** | `1 file · ZIP · 4.3 MB` | **DEFECTIVE (Needs Owner Paste):** Claims "Offline AI", "up to 10x real-time speed", "multi-track audio waveform analysis", DaVinci FCPXML/EDL & Premiere XML export, "bundled local hardware-accelerated engine" | `reports/gumroad-final-copy/01-CUTFLOW-PRO.md` | **NO — Owner Login Required** |
| 2 | **ClipBounty Studio**<br>(`ClipBounty Studio (Desktop Edition)`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio`<br>(`product=mvotk`) | **$49** | `1 file · ZIP · 10.0 MB` | **DEFECTIVE (Needs Owner Paste):** Claims "Offline AI", blanket "100% Offline" (omits optional URL fetcher & BYO AI API), "webcam/face cam auto-framing", "Fast GPU-accelerated local rendering" | `reports/gumroad-final-copy/02-CLIPBOUNTY-STUDIO.md` | **NO — Owner Login Required** |
| 3 | **PalletProfit Pro**<br>(`PalletProfit Pro (Desktop Edition)`) | `https://apexlocallabs.gumroad.com/l/palletprofit-pro`<br>(`product=qmmcoba`) | **$39** | `1 file · ZIP · 4.7 MB` | **DEFECTIVE (Needs Owner Paste):** Claims "parses multi-thousand row manifests in milliseconds", "matches MSRP valuations", blanket "100% Offline", "Free lifetime updates"; raw `#`/`###`/`**` markdown rendered literally | `reports/gumroad-final-copy/03-PALLETPROFIT-PRO.md` | **NO — Owner Login Required** |
| 4 | **ShowBuilder Pro**<br>(`ShowBuilder Pro (Desktop Edition)`) | `https://apexlocallabs.gumroad.com/l/showbuilder-pro`<br>(`product=qlony`) | **$49** | `1 file · ZIP · 4.9 MB` | **DEFECTIVE (Needs Owner Paste):** Claims live auction/real-time run-sheet management, COGS tracker, blanket "100% Offline" (omits optional OpenFoodFacts UPC lookup), "Free future feature updates"; raw markdown rendered literally | `reports/gumroad-final-copy/04-SHOWBUILDER-PRO.md` | **NO — Owner Login Required** |
| 5 | **DataScrubber Pro**<br>(`DataScrubber Pro (Desktop Edition)`) | `https://apexlocallabs.gumroad.com/l/datascrubber-pro`<br>(`product=usbok`) | **$39** | `1 file · ZIP · 5.2 MB` | **DEFECTIVE (Needs Owner Paste):** Claims "500,000+ row B2B lead lists in seconds", "zero memory bottlenecks", "E.164 international phone standardization", "spam traps", "strips legal suffixes", "Free future updates"; raw markdown rendered literally | `reports/gumroad-final-copy/05-DATASCRUBBER-PRO.md` | **NO — Owner Login Required** |
| 6 | **AgencyPixel Hunter Pro**<br>(`AgencyPixel Hunter Pro (Desktop Edition)`) | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro`<br>(`product=lukbvy`) | **$59** | `1 file · ZIP · 8.7 MB` | **DEFECTIVE (Needs Owner Paste):** Claims "Offline B2B Lead Gen", "100% Local & Offline execution", "scanning thousands of target websites per hour", "LinkedIn Insight Tag", "active ad spend indicators" | `reports/gumroad-final-copy/06-AGENCYPIXEL-HUNTER-PRO.md` | **NO — Owner Login Required** |

---

## 2. Public Checkout & Affiliate Integrity Verification (Verified Live)

- **Pricing Preservation Verified Live:** `$49 + $49 + $39 + $49 + $39 + $59 = $284` combined individual total; Bundle = `$179` (`$105` savings). Zero price changes, zero misleading discounts, zero recurring subscription billing.
- **Read-Only Checkout Drawer Inspections (Cart Cleared; Zero Orders Submitted):**
  - `apex-pro-bundle`: `US$179` single item, exact title, `Pay US$179`, zero recurring wording — **PASS**
  - `cutflow-pro`: `US$49` single item, exact title, `Pay US$49`, zero recurring wording — **PASS**
  - `agencypixel-hunter-pro`: `US$59` single item, exact title, `Pay US$59`, zero recurring wording — **PASS**
- **Public Affiliate Signup (`https://apexlocallabs.gumroad.com/affiliates`):** `HTTP 200`, `Become an affiliate for Apex Local Labs`, zero broken links, zero stale Whop URLs — **PASS**
- **Original Pre-Edit Descriptions Backed Up:** Saved verbatim to `reports/gumroad-original-descriptions-2026-11-27.md`.

---

## 3. Exact Owner Execution Checklist (Once Signed Into Gumroad)

For each of the 7 products in `https://app.gumroad.com/products`:
1. Open the product editor and confirm slug, price (`$179` / `$49` / `$49` / `$39` / `$49` / `$39` / `$59`), attached ZIP file(s), and affiliate settings are preserved untouched.
2. Replace the **Summary** field and **Description** field with the corresponding file in `reports/gumroad-final-copy/00-COMPLETE-BUNDLE.md` through `06-AGENCYPIXEL-HUNTER-PRO.md` (using Gumroad's rich-text headings/bullets so raw `###`/`---`/`**` do not appear literally).
3. Click **Save changes**, reopen the public URL in a separate tab, and confirm the updated copy is live.
4. While logged in, also verify:
   - **Affiliates:** All 7 products have the expected `50%` affiliate commission enabled (matching `https://getapexlocal.com/partners`).
   - **Content Tab:** Attached ZIP files contain the exact verified installer builds matching `reports/INSTALLER_AND_CHECKSUM_VERIFICATION.md`.
   - **Settings → Third-party analytics (Optional):** Add GA4 `G-WQDDD9FCFY` if server-side completed-purchase conversion tracking is desired.
