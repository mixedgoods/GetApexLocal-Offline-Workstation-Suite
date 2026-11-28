# CutFlow Pro â€” First-Sale GA4 Purchase Monitoring Checklist & Verification Template

**Product:** `CutFlow Pro` (Gumroad Product ID `txxkel`, shortlink `cutflow-pro`)
**Public Product URL:** `https://apexlocallabs.gumroad.com/l/cutflow-pro`
**GA4 Property:** `GetApexLocal` (`a165308318` / `p563870384`)
**GA4 Web Data Stream:** `GetApexLocal` (`16323207084`)
**Expected Measurement ID:** `G-WQDDD9FCFY`
**Instrumentation Mode:** Gumroad Native Third-Party Analytics (`0` custom snippets, `0` duplicate `gtag.js` loaders)
**First-Party Website Funnel:** `page_view` → `view_item` (`txxkel`, `CutFlow Pro`, `49 USD`) → `begin_checkout` (`txxkel`, `CutFlow Pro`, `49 USD`) via `docs/site-config.js`
**Native Purchase Instrumentation Status:** **PASS** (Gumroad GA4 enabled, `G-WQDDD9FCFY` verified, `$0` free-sale toggle enabled, `0` custom receipt snippets, `0` duplicate loaders)
**Actual Purchase-Event Delivery Status:** **PENDING LEGITIMATE SALE** (no self-purchase or synthetic event generated; re-verified `2026-11-28 11:15 CST` — GA4 `purchase: 0`, revenue `$0.00`)

### Event Attribution & Platform Distinction

| Event | Source / Platform | Status |
| :--- | :--- | :--- |
| First-party `page_view` | `getapexlocal.com` (`docs/site-config.js`) | **DEPLOYED & VERIFIED LIVE** (`192e31c4-24ab-4562-bb73-ab56b877bcb1`, `HTTP 204`) |
| First-party `view_item` | `getapexlocal.com/cutflow-pro` (`docs/site-config.js`) | **DEPLOYED & VERIFIED LIVE** (`192e31c4-24ab-4562-bb73-ab56b877bcb1`, `cu=USD` `HTTP 204`) |
| First-party `begin_checkout` | `getapexlocal.com/cutflow-pro` (`docs/site-config.js`) | **DEPLOYED & VERIFIED LIVE** (`192e31c4-24ab-4562-bb73-ab56b877bcb1`, `cu=USD` `HTTP 204`) |
| Gumroad native `page_view` | `apexlocallabs.gumroad.com/l/cutflow-pro` & `gumroad.com/checkout` | **PASS (OBSERVED)** (`HTTP 204`, `0` duplicates) |
| Gumroad native `view_item` | `apexlocallabs.gumroad.com/l/cutflow-pro` | **NOT OBSERVED** (upstream Gumroad runtime gap; unsent support draft ready) |
| Gumroad native `add_to_cart` | `apexlocallabs.gumroad.com/l/cutflow-pro` → `gumroad.com/checkout` | **NOT OBSERVED** (upstream Gumroad runtime gap; never fabricated first-party) |
| Native `purchase` instrumentation | Gumroad Third-Party Analytics (`G-WQDDD9FCFY`) | **PASS (CONFIGURED)** (`0` custom snippets, `0` duplicate loaders) |
| Actual `purchase`-event delivery | Gumroad completed order → GA4 `G-WQDDD9FCFY` | **PENDING LEGITIMATE SALE** (verify with checklist below after first real order) |

> **Policy:** Gumroad's own sales records are authoritative for revenue and order accounting. Do **not** purchase the product yourself, send fabricated `purchase` requests, invent transaction IDs, create dummy revenue in GA4, or ask a customer to purchase solely for analytics testing. Do **not** record customer PII (names, emails, physical addresses, IP addresses, client IDs, session IDs, payment details, full order IDs, or tokens) in this repository.

---

## 12-Step First-Sale Verification Procedure

### 1. Locate the first legitimate CutFlow Pro sale in Gumroad
1. Sign in to Gumroad as **Apex Local Labs (`apexlocallabs`)**.
2. Open **Sales** (`https://gumroad.com/customers` or **Analytics â†’ Sales**).
3. Filter by product **CutFlow Pro (Desktop Edition)** (`cutflow-pro` / `txxkel`).

### 2. Confirm successful transaction status
1. Verify the order is a real, paid, completed, non-refunded customer transaction.
2. Confirm the sale value and currency from the genuine Gumroad transaction record (expected `$49.00 USD`, or applicable discounted/regional amount if a legitimate promo applied).

### 3. Record the sale time without customer-identifying details
1. Record only the exact Gumroad sale date/time (including timezone, e.g., UTC or CST) in the monitoring template below.
2. Keep the customer's name, email address, billing details, and full Gumroad order ID inside Gumroad only â€” never copy them into repository logs or screenshots.

### 4. Open GA4 Realtime
1. Open Google Analytics (`https://analytics.google.com/analytics/web/`) for property **GetApexLocal** (`G-WQDDD9FCFY`).
2. If checking within **30 minutes** of the sale, open **Reports â†’ Realtime** (`Reports â†’ Realtime overview`).

### 5. Look for the `purchase` event
1. Inspect **Event count by Event name** in GA4 Realtime for the exact event name `purchase`.
2. Inspect only the actual parameters present in real GA4 data â€” do **not** assume parameters exist unless observed live.

### 6. Check Events reporting after reasonable processing time
1. Allow normal GA4 standard reporting latency (**24â€“48 hours**) before concluding an event is missing.
2. Open **Reports â†’ Engagement â†’ Events** (and **Reports â†’ Monetization â†’ Ecommerce purchases**) filtered to the transaction date and inspect `purchase`.

### 7. Check product association
1. Confirm whether the GA4 `purchase` event is associated with `CutFlow Pro` (via `items` / item name / page context as actually reported by GA4).

### 8. Check currency
1. Verify the reported `currency` parameter matches the genuine Gumroad transaction currency (expected `USD`).

### 9. Compare value with the genuine sale record
1. Compare the GA4 `purchase` event's reported `value` against the authoritative Gumroad sale amount.
2. Record only whether the value is consistent (`YES` / `NO`). If GA4 differs or is absent due to ad blockers, tracking-prevention browsers (Brave, Safari ITP, Firefox ETP), or declined consent, document the gap â€” Gumroad sales data remains authoritative.

### 10. Check event duplication
1. Confirm the `purchase` event count for that single order equals `1` (not `2+` from receipt refresh or duplicate tags).
2. If `2+` events occur for one order, verify Gumroad Third-Party Analytics (`https://gumroad.com/settings/third_party_analytics`) still has `0` custom snippets and `G-WQDDD9FCFY` configured once.

### 11. Record delivery status
1. Fill out the blank reusable monitoring record below using only sanitized `YES` / `NO` / status values.
2. If `purchase` is still `0` after 48 hours on an unblocked/normal sale, re-check Gumroad Third-Party Analytics (`G-WQDDD9FCFY` enabled) and document the discrepancy for verification on the next legitimate sale.

### 12. Preserve sanitized evidence
1. Capture a redacted screenshot of the GA4 Realtime or Engagement â†’ Events `purchase` row (blur/crop all customer details, emails, IPs, raw client/session IDs, and order IDs).
2. Save the sanitized screenshot under `reports/gumroad-cutflow-2026-11-27/` and update `reports/gumroad-cutflow-2026-11-27/EXECUTION_REPORT.md` to change **Actual purchase event** from `PENDING LEGITIMATE SALE` to `PASS` once confirmed.

---

## Reusable First-Sale Monitoring Record

*(Leave blank until the first legitimate customer order occurs â€” do not pre-populate with fictional data or customer PII.)*

| Field | Recorded Value |
| :--- | :--- |
| **Sale date/time** | `PENDING` |
| **Gumroad sale verified** | `YES / NO` |
| **GA4 purchase observed** | `NOT YET OBSERVED` *(update to `YES` or `NO`)* |
| **Product association correct** | `YES / NO` |
| **Currency correct** | `YES / NO` |
| **Value consistent** | `YES / NO` |
| **Duplicate events** | `UNKNOWN` *(update to `YES` or `NO`)* |
| **Evidence filename** | `TBD (sanitized screenshot, no PII)` |
| **Final result** | `PENDING LEGITIMATE SALE` |


---

## November 28, 2026 Re-Verification Note (`11:44–12:00 CST`)

- **Live Deployment Confirmed:** `192e31c4-24ab-4562-bb73-ab56b877bcb1` (`4db67271`), live `/site-config.js` exact SHA-256 match (`15453E2566D21FBDB2EF51615E248AB23F731358ABF1A393BBEFB93144C9886E`), `test_analytics.js` `15/15 PASS`.
- **Gumroad Public Product Page:** `https://apexlocallabs.gumroad.com/l/cutflow-pro` verified live HTTP `200` at `$49` (`1 file · ZIP · 4.3 MB`); Gumroad creator dashboard signed out (login page left open).
- **GA4 & First-Sale Status:** Controlled GA4 webview check timed out (`OP_TIMEOUT` on `Loading...`); prior verified totals preserved (`purchase: 0`, revenue `$0.00`). Reusable First-Sale Monitoring Record above remains intentionally blank (`PENDING LEGITIMATE SALE`) with zero fabricated transactions.
- **Final Closeout Recheck (`12:14 CST`):** `docs/site-config.js` updated in repo with live-verified Gumroad product IDs for all 6 products + bundle (`test_analytics.js`: `17/17 PASS`; production `192e31c4` untouched). Live Gumroad cart test (`12:05 CST`) confirmed `page_view` only (`0` `view_item`, `0` `add_to_cart`), test item removed (`0` items remaining), no payment submitted.

- **Consolidated Closeout Re-Check (`2026-11-28 12:14–12:22 CST`):** Production (`192e31c4`), public Gumroad page (`HTTP 200`), and Gumroad creator dashboard signed-out state confirmed unchanged. Zero sales recorded (`PENDING LEGITIMATE SALE`); zero test/synthetic purchases created.


- **Final Master Closeout Re-Verification (`2026-11-28 12:33–12:43 CST`):** Live Gumroad public pages verified `7/7` HTTP `200`; local `docs/site-config.js` verified `17/17` analytics regression PASS; live Hop-1 browser test confirmed `_gl=` absent pending owner GA4 Admin save. Reusable First-Sale Monitoring Record remains truthfully blank (`PENDING LEGITIMATE SALE`, `0` sales, `$0.00` revenue, zero fabricated purchases).
