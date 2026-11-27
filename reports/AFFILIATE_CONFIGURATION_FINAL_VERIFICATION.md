# Affiliate Configuration Final Verification Report

**Verification Date:** November 27, 2026 (authenticated dashboard inspection ~12:35 CST)  
**Account:** Apex Local Labs — subdomain `apexlocallabs` (`apexlocallabs.gumroad.com`) — confirmed signed in (a different, empty account `montyshawn` was logged out first at the owner's request; no settings were changed on either account).  
**Dashboard pages inspected (read-only):** `https://gumroad.com/affiliates` (Affiliates tab) and **Affiliate Signup Form** tab (per-product Enable toggle, Commission %, Destination URL).  
**Evidence:** `reports/gumroad-final-public-verification/dashboard/affiliates_main.png`, `reports/gumroad-final-public-verification/dashboard/affiliates_signup_form_per_product.png`  
**Website surface:** `docs/partners.html` (`https://getapexlocal.com/partners`), `docs/site-config.js`

---

## 1. Account-Level Affiliate Settings (Dashboard)

| Setting | Observed |
| :--- | :--- |
| Affiliate signup link | `https://apexlocallabs.gumroad.com/affiliates` |
| Existing affiliates / pending requests | **0** ("No affiliates found" / "No requests yet") |
| Gumroad Affiliate Program (Discover, 10% Gumroad-network commission) | Opted **IN** ("Opt out of the Gumroad Affiliate Program" checkbox unchecked) — separate from the 50% direct affiliate program below |
| Product-level "Share" tabs | No separate affiliate toggle; Discover eligibility notice only (needs ≥1 sale + Risk Review) |

## 2. Per-Product Affiliate Settings (Affiliate Signup Form — Dashboard)

| Product | Price | Dashboard Enabled | Dashboard Commission | Expected | Calculated Payout (gross, before Gumroad fees) | Website `/partners` | Result |
| :--- | ---: | :---: | :---: | :---: | ---: | ---: | :---: |
| Complete 6-Tool Bundle | $179 | ON | 50% | 50% | $89.50 | $89.50 | **PASS** |
| CutFlow Pro | $49 | ON | 50% | 50% | $24.50 | $24.50 | **PASS** |
| ClipBounty Studio | $49 | ON | 50% | 50% | $24.50 | $24.50 | **PASS** |
| PalletProfit Pro | $39 | ON | 50% | 50% | $19.50 | $19.50 | **PASS** |
| ShowBuilder Pro | $49 | ON | 50% | 50% | $24.50 | $24.50 | **PASS** |
| DataScrubber Pro | $39 | ON | 50% | 50% | $19.50 | $19.50 | **PASS** |
| AgencyPixel Hunter Pro | $59 | ON | 50% | 50% | $29.50 | $29.50 | **PASS** |

Destination URL (optional) is empty for all 7 (affiliate links land on the Gumroad product page).  
Six rows were visually confirmed in the captured screenshot; the Bundle row (below the screenshot fold) was read from the same page's DOM by the browser worker.

## 3. Discrepancies

**None.** Dashboard configuration (7/7 enabled at 50%) matches the website's `/partners` 50% revenue-share copy and payout math. Payouts are gross; Gumroad deducts its fees per its affiliate terms (already disclosed on `/partners`).

## 4. Compliance

- No affiliate toggle, commission percentage, destination URL, or Gumroad Affiliate Program opt-out was modified. "Save changes" was not clicked on the Affiliates pages.
- No commissions are promised beyond what the dashboard verifies.

---

## 5. Post-Cleanup Re-Verification Addendum (Nov 27, 2026 — 14:47 CST)

Re-inspected `https://gumroad.com/affiliates` and `https://gumroad.com/affiliates/onboarding` after completing the Complete Bundle (`nvaeer`) duplicate ZIP removal and Gumroad GA4 (`G-WQDDD9FCFY`) configuration:
- **All 7 / 7 products confirmed ENABLED (`true`) at `50%` commission** (`$89.50` / `$24.50` / `$24.50` / `$19.50` / `$24.50` / `$19.50` / `$29.50` gross).
- **Gumroad Affiliate Program (Discover 10%):** `Opt out of the Gumroad Affiliate Program` remains **OFF** (opted **IN**).
- **Existing affiliates / pending requests:** `0` (`No affiliates found` / `No requests yet`).
- **Website `/partners` parity:** Confirmed intact on preview `https://64321397.getapexlocal.pages.dev/partners` (HTTP 200).
- **Fresh Evidence Screenshots:** `reports/final-commercial-release-screenshots/gumroad_affiliates_50pct_top.png`, `reports/final-commercial-release-screenshots/gumroad_affiliates_50pct_bottom.png`.

---

## 6. Final Closeout Read-Only Recheck (Nov 27, 2026 — 15:47 CST)
- Re-inspected `https://gumroad.com/affiliates` and `https://gumroad.com/affiliates/onboarding` read-only after completing the CutFlow Pro cover replacement.
- Confirmed **7 / 7 products enabled at 50%**, **Discover 10% opted IN**, and **0 settings modified**.

---

## 7. Final Last-Mile Read-Only Recheck (Nov 27, 2026 — 17:15 CST)
- Re-inspected `https://gumroad.com/affiliates/onboarding` and `https://gumroad.com/products` read-only after completing the CutFlow Pro 600×600 thumbnail upload and GA4 verification.
- Confirmed **7 / 7 products enabled (`checked: true`) at 50%** (`$89.50` / `$24.50` / `$24.50` / `$19.50` / `$24.50` / `$19.50` / `$29.50` gross), exact prices preserved, Discover 10% opted IN, and **0 settings modified**.
- **Fresh Screenshot:** `reports/final-commercial-release-screenshots/gumroad_affiliates_50pct_reverified_2026-11-27.png`
