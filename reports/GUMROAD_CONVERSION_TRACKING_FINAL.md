# Gumroad Conversion Tracking & GA4 Final Verification Report

**Verification Date:** November 27, 2026 (12:12 CST)  
**Website Source Verified:** `docs/site-config.js`  
**Gumroad Dashboard Authentication Status:** **`NOT_AUTHENTICATED`** (`https://app.gumroad.com/products` redirected to `https://gumroad.com/login?next=%2Fproducts`).

---

## 1. Website GA4 Tracking Status (Verified Preserved)

- **GA4 Measurement ID (`docs/site-config.js`):** `G-WQDDD9FCFY` (verified present, single-loader `initGA4()` preserved, `{ send_page_view: true, anonymize_ip: true }`).
- **Outbound Intent vs. Purchase Honesty:** Website tracks `purchase_button_click` and `bundle_button_click` (`event_category: "checkout_intent"`), `affiliate_referral_click`, `free_tool_use`, `product_demo_play`, and `support_request_submit`. It does **not** fire fake `purchase` events on outbound Gumroad clicks.

---

## 2. Gumroad Third-Party Analytics Configuration Status

| Setting / Check | Observed State (This Session) | Prior Read-Only Audit Reference | Notes |
| :--- | :--- | :--- | :--- |
| **Third-party analytics enabled status** | **UNVERIFIED (`NOT_AUTHENTICATED`)** | Reported enabled in prior account audit | Requires authenticated access to `app.gumroad.com/settings/advanced` |
| **Google Analytics Property ID field** | **UNVERIFIED (`NOT_AUTHENTICATED`)** | Reported empty in prior account audit | Must NOT be auto-populated without explicit owner approval |
| **`G-WQDDD9FCFY` configured in Gumroad?** | **UNCONFIGURED / UNVERIFIED** | Reported not configured | Website uses `G-WQDDD9FCFY`; Gumroad setting was not modified |
| **Pixel / snippet configuration** | **UNVERIFIED (`NOT_AUTHENTICATED`)** | Reported no pixel or snippet present | No pixel/snippet modified |
| **Completed Gumroad checkout purchases tracked in GA4?** | **NO — Unconfigured / Unverified** | Not tracked | Outbound click tracking on `getapexlocal.com` does NOT equal completed Gumroad purchases |

---

## 3. Owner-Controlled Action (Optional / Requires Approval & Login)

- **Completed-purchase conversion tracking remains unconfigured and unverified** until the correct GA4 measurement ID (`G-WQDDD9FCFY`, never a GTM container ID) is verified/saved in Gumroad's Third-Party Analytics settings (per Gumroad's documentation for GA4 measurement ID input) and real transaction reporting is verified after a live purchase.
- No analytics settings were modified on either `getapexlocal.com` or Gumroad during this execution.
