# Gumroad Conversion Tracking & GA4 Final Verification Report

**Verification Date:** November 27, 2026 (authenticated dashboard inspection ~12:35 CST)  
**Account:** Apex Local Labs (`apexlocallabs`)  
**Dashboard page:** Settings → **Third-party analytics** (`https://gumroad.com/settings/third_party_analytics`). Note: it is not under Settings → Advanced (Advanced contains custom domain, mass-block emails, ping endpoint, applications, danger zone).  
**Evidence:** `reports/gumroad-final-public-verification/dashboard/settings_third_party_analytics.png`  
**Website source:** `docs/site-config.js`

---

## 1. Website GA4 Tracking (Preserved, Unchanged)

- GA4 Measurement ID: `G-WQDDD9FCFY` (`docs/site-config.js`, single `initGA4()` loader).
- Events: `purchase_button_click`, `bundle_button_click` (`event_category: "checkout_intent"`), `affiliate_referral_click`, `free_tool_use`, `product_demo_play`, `support_request_submit`. **No `purchase` events are fired on getapexlocal.com** — these are outbound checkout *intent* clicks, not completed purchases.

## 2. Gumroad Third-Party Analytics — Actual Dashboard State

| Setting | Observed Value |
| :--- | :--- |
| "Enable third-party analytics services" | **ON** |
| **Google Analytics Property ID** (label) | **Empty** — placeholder `G-ABCD232DSE` |
| Facebook Pixel | Empty (placeholder `9127380912836192`) |
| TikTok Pixel | Empty (placeholder `CFH83AJC77UUUGLE2TJG`) |
| "Send 'Purchase' events for free ($0) sales" | Checked |
| Domain verification ("Verify domain in third-party services") | Off |
| Snippets (custom JS in checkout flow) | **None configured** |

**Field format:** Although labelled "Property ID", the placeholder `G-ABCD232DSE` is a GA4 **measurement ID** format (`G-XXXXXXXXXX`). The website's ID `G-WQDDD9FCFY` is the correct format for this field. A GTM container ID (`GTM-…`) or numeric GA property number would not be appropriate.

## 3. Can Completed Purchases Be Tracked Today?

**No.** With the Google Analytics field empty and no snippets/pixels, Gumroad sends no completed-purchase data to GA4 (`G-WQDDD9FCFY`). GA4 currently sees only website page views and outbound checkout-intent clicks. These must not be reported as sales.

## 4. Owner-Controlled Action (Not Performed — Requires Explicit Authorization)

1. In Settings → Third-party analytics, enter `G-WQDDD9FCFY` in "Google Analytics Property ID" and click **Update settings**.
2. After the next real (or $0 test) purchase, confirm a `purchase` event appears in GA4 Realtime/DebugView for the `apexlocallabs.gumroad.com` checkout.
3. Optionally mark `purchase` as a key event in GA4.

The field was intentionally left blank in this execution. No Gumroad or website analytics settings were modified.
