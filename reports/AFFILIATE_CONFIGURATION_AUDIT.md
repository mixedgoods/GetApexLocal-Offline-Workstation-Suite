# Affiliate Program & Partner Configuration Audit

**Audit Date:** November 27, 2026  
**Audited Surfaces:** Website Affiliate Page (`docs/partners.html`), Site Config (`docs/site-config.js`), Public Gumroad Affiliate Signup (`https://apexlocallabs.gumroad.com/affiliates`), and Gumroad Seller Dashboard (`https://app.gumroad.com/products` / `affiliates`).

---

## 1. Website Affiliate Page Audit (`docs/partners.html`)

| Audit Check | Observed State | Status |
| :--- | :--- | :---: |
| Page route & canonical | `https://getapexlocal.com/partners` (extensionless canonical, HTTP 200) | **PASS** |
| Commission wording | `50%` gross revenue share tracked and paid directly via Gumroad Affiliates; explicitly notes Gumroad deducts standard payment processing fees according to Gumroad's affiliate payout terms before net disbursement | **PASS** |
| Pricing & commission math parity | CutFlow (`$49` → `$24.50`), ClipBounty (`$49` → `$24.50`), PalletProfit (`$39` → `$19.50`), ShowBuilder (`$49` → `$24.50`), DataScrubber (`$39` → `$19.50`), AgencyPixel (`$59` → `$29.50`), Complete 6-Tool Toolkit (`$179` → `$89.50`) | **PASS** |
| Honest promotion guidelines | Explicitly requires affiliates to disclose Windows 10/11 64-bit scope and AgencyPixel internet requirement, follow FTC disclosure rules, and prohibits guaranteed income/viral/reply-rate promises, self-referrals, cookie stuffing, and brand keyword bidding | **PASS** |
| Media kit link | `/assets/media/Apex_Local_Labs_Affiliate_Media_Kit.zip` — verified present locally | **PASS** |
| Onboarding CTA destination | `https://apexlocallabs.gumroad.com/affiliates` (`data-product="affiliate"`) | **PASS** |
| Stale Whop links | Zero Whop URLs remain anywhere in `docs/` (`0` hits) | **PASS** |
| Contact & support link | `support@getapexlocal.com` in footer and `/contact` | **PASS** |

---

## 2. Public Gumroad Affiliate Signup Verification (`https://apexlocallabs.gumroad.com/affiliates`)

Independently inspected in live Chromium browser (verified via host facts):
- **HTTP Status & Final URL:** `HTTP 200` at `https://apexlocallabs.gumroad.com/affiliates`
- **Page Heading:** `Become an affiliate for Apex Local Labs`
- **Form Fields Verified:** `Name`, `Email`, `Promotion` textarea, and `Submit affiliate request` button (not submitted).
- **Commission Rate Publicly Displayed:** None (Gumroad's standard public affiliate request template does not display per-product percentages).
- **Broken Links / Stale Whop Links:** Zero broken links, zero Whop references.
- **Checkout Parity:** All 7 product CTAs across the website point directly to exact Gumroad product slugs (`apex-pro-bundle`, `cutflow-pro`, `clipbounty-studio`, `palletprofit-pro`, `showbuilder-pro`, `datascrubber-pro`, `agencypixel-hunter-pro`) without bypassing intended checkout.

---

## 3. Authenticated Gumroad Product Affiliate Settings (Owner Check Required)

- **Dashboard Access Status:** `NOT_AUTHENTICATED` (`https://app.gumroad.com/products` redirected to `https://gumroad.com/login?next=%2Fproducts`). No settings were modified.
- **Exact Remaining Owner Verification Action:** Sign in to the **Apex Local Labs** Gumroad dashboard (`Affiliates` / per-product affiliate settings) and confirm—**without unintentionally altering established rates**—that:
  1. Affiliate promotion is enabled across all 7 products (`apex-pro-bundle`, `cutflow-pro`, `clipbounty-studio`, `palletprofit-pro`, `showbuilder-pro`, `datascrubber-pro`, `agencypixel-hunter-pro`).
  2. Each enabled product's configured Gumroad payout percentage matches the **50%** rate advertised on `https://getapexlocal.com/partners` (or, if any individual product or the `$179` bundle intentionally carries a different percentage, update `docs/partners.html` to reflect the exact configured rate before promoting).
  3. Any product-specific restrictions or affiliate terms match the partner guidelines on `/partners`.
