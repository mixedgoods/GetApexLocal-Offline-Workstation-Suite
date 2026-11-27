# Affiliate Configuration Final Verification Report

**Verification Date:** November 27, 2026 (12:12 CST)  
**Website Surface Verified:** `docs/partners.html` (`https://getapexlocal.com/partners`) and `docs/site-config.js`  
**Gumroad Dashboard Authentication Status:** **`NOT_AUTHENTICATED`** (`https://app.gumroad.com/products` redirected to `https://gumroad.com/login?next=%2Fproducts`).

---

## 1. Website Affiliate Page Verification (`docs/partners.html`)

Confirmed directly in repository source (`docs/partners.html`):
- **Canonical URL:** `https://getapexlocal.com/partners`
- **Program Copy:** Advertises **50% revenue share** tracked and paid via Gumroad Affiliates, explicitly noting Gumroad deducts standard payment processing fees according to Gumroad's affiliate payout terms before net disbursement.
- **Honest Promotion Guidelines:** Requires affiliates to disclose Windows 10/11 64-bit requirements and that AgencyPixel Hunter Pro requires internet to scan target websites; prohibits income/viral/reply guarantees, self-referrals, cookie stuffing, and brand keyword bidding.
- **Onboarding Link:** `https://apexlocallabs.gumroad.com/affiliates` (`data-product="affiliate"`).
- **Commission Math on Website:** Matches 50% gross payout across all 7 products (see table below).

---

## 2. Per-Product Affiliate Settings Verification Table

*Note: Individual Gumroad dashboard affiliate toggles, percentages, and opt-out flags could NOT be re-inspected in this execution because the Gumroad seller dashboard returned `NOT_AUTHENTICATED`. Prior read-only audit findings cited in the assignment brief are listed for reference only and marked `UNVERIFIED IN THIS SESSION` until authenticated inspection completes.*

| Product | Public URL | Verified Live Price | Expected 50% Gross Payout | Website (`/partners`) Payout | Gumroad Dashboard Affiliate Status (This Session) | Discrepancy / Action Needed |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Complete 6-Tool Bundle** | `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` | `$179` | `$89.50` | `$89.50` | **UNVERIFIED (`NOT_AUTHENTICATED`)** *(Prior audit reported enabled @ 50%)* | Inspect per-product setting once signed in; preserve configured rate |
| **CutFlow Pro** | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | `$49` | `$24.50` | `$24.50` | **UNVERIFIED (`NOT_AUTHENTICATED`)** *(Prior audit reported enabled @ 50%)* | Inspect per-product setting once signed in; preserve configured rate |
| **ClipBounty Studio** | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | `$49` | `$24.50` | `$24.50` | **UNVERIFIED (`NOT_AUTHENTICATED`)** *(Prior audit reported enabled @ 50%)* | Inspect per-product setting once signed in; preserve configured rate |
| **PalletProfit Pro** | `https://apexlocallabs.gumroad.com/l/palletprofit-pro` | `$39` | `$19.50` | `$19.50` | **UNVERIFIED (`NOT_AUTHENTICATED`)** *(Prior audit reported enabled @ 50%)* | Inspect per-product setting once signed in; preserve configured rate |
| **ShowBuilder Pro** | `https://apexlocallabs.gumroad.com/l/showbuilder-pro` | `$49` | `$24.50` | `$24.50` | **UNVERIFIED (`NOT_AUTHENTICATED`)** *(Prior audit reported enabled @ 50%)* | Inspect per-product setting once signed in; preserve configured rate |
| **DataScrubber Pro** | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | `$39` | `$19.50` | `$19.50` | **UNVERIFIED (`NOT_AUTHENTICATED`)** *(Prior audit reported enabled @ 50%)* | Inspect per-product setting once signed in; preserve configured rate |
| **AgencyPixel Hunter Pro** | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | `$59` | `$29.50` | `$29.50` | **UNVERIFIED (`NOT_AUTHENTICATED`)** *(Prior audit reported enabled @ 50%)* | Inspect per-product setting once signed in; preserve configured rate |

---

## 3. Compliance & Safety Summary

- No affiliate percentage, eligibility toggle, or `Opt out of the Gumroad Affiliate Program` setting was clicked or modified.
- **Required Owner / Post-Login Step:** Authenticate into Gumroad and verify each of the 7 products' individual affiliate settings (and `https://app.gumroad.com/affiliates`) without modifying rates.
