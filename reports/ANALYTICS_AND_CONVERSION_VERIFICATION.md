# Analytics & Conversion Tracking Verification Report

**Audit Date:** November 27, 2026  
**Source Audited:** `docs/site-config.js`, `docs/contact.html`, `docs/assets/js/pallet-ui.js`, and all 96 HTML pages in `docs/`.

---

## 1. GA4 Measurement ID & Single-Load Initialization

- **Preserved GA4 Measurement ID:** `G-WQDDD9FCFY` (`docs/site-config.js` line 26).
- **Single-Load Guard:** `initGA4()` checks `window.__apexGa4Initialized` and `document.querySelector('script[src*="googletagmanager.com/gtag/js"]')` before injecting `gtag/js`, and `repair_remaining_pages.py` stripped all legacy duplicate inline `gtag.js` blocks across all 96 HTML pages.
- **Privacy Configuration:** Configured with `{ send_page_view: true, anonymize_ip: true }`. No AdSense script is injected (`adsensePublisherId: ""`). No third-party ad pixels or retargeting trackers are injected on GetApexLocal.com.

---

## 2. Verified Event Taxonomy (Honest Outbound Intent vs. Completed Purchases)

| Event Name | Trigger | Parameters Sent | Honest Distinction Verified |
| :--- | :--- | :--- | :---: |
| `view_product_page` | Auto-fires once on the 6 individual product pages | `product_id`, `product_name`, `price`, `currency: "USD"` | **PASS** |
| `purchase_button_click` | Click on any individual Gumroad product link | `event_category: "checkout_intent"`, `product_id`, `product_name`, `listed_price`, `currency: "USD"`, `link_label`, `destination_url`, `source_page` | **PASS** (Intent click, NOT `purchase`) |
| `bundle_button_click` | Click on the `$179` Complete Toolkit Gumroad link | `event_category: "checkout_intent"`, `product_id: "bundle"`, `listed_price: 179`, `currency: "USD"`, `link_label`, `destination_url`, `source_page` | **PASS** (Intent click, NOT `purchase`) |
| `affiliate_referral_click` | Click on `https://apexlocallabs.gumroad.com/affiliates` links | `event_category: "partner"`, `link_label`, `destination_url`, `source_page` | **PASS** |
| `free_tool_use` | First debounced interaction per calculator (`toolFired[toolName]` guard) | `event_category: "engagement"`, `tool_name`, `page_path` | **PASS** (No duplicate spam firing) |
| `product_demo_play` | First `<video>` play per demo element or screenshot lightbox open | `event_category: "engagement"`, `product_id`, `demo_type`, `page_path` | **PASS** |
| `support_request_submit` | Click on `mailto:` link or validated `/contact` composer submission | `event_category: "support"`, `support_channel`, `support_topic`, `page_path` | **PASS** (Never sends email body, user email, or order ID to GA4) |

---

## 3. Prohibited False-Conversion Practices Confirmed Absent

- Zero calls to `gtag("event", "purchase", ...)` or `sendEvent("purchase", ...)` anywhere in `docs/`.
- Zero fabricated transaction IDs, fake order confirmations, or duplicate conversion firing.
- No sensitive user input (calculator financials, contact message text, customer emails, or Gumroad order IDs) is transmitted to Google Analytics.

---

## 4. Gumroad Server-Side Analytics Setting (Owner-Controlled)

- Because the Gumroad seller dashboard (`https://app.gumroad.com`) is `NOT_AUTHENTICATED`, Gumroad Settings → Third-party analytics could not be inspected.
- **Owner Action (Optional):** If true completed-purchase conversion tracking in GA4 is desired, sign in to Gumroad → **Settings → Third-party analytics** and paste Measurement ID `G-WQDDD9FCFY`. No setting was altered during this audit.
