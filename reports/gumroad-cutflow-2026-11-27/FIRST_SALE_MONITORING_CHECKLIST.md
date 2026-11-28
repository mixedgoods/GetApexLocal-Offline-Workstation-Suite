# CutFlow Pro — First-Sale GA4 Purchase Monitoring Checklist & Verification Template

**Product:** `CutFlow Pro` (Gumroad Product ID `txxkel`, shortlink `cutflow-pro`)  
**Public Product URL:** `https://apexlocallabs.gumroad.com/l/cutflow-pro`  
**GA4 Property:** `GetApexLocal` (`a165308318` / `p563870384`)  
**GA4 Web Data Stream:** `GetApexLocal` (`16323207084`)  
**Expected Measurement ID:** `G-WQDDD9FCFY`  
**Instrumentation Mode:** Gumroad Native Third-Party Analytics (`0` custom snippets, `0` duplicate `gtag.js` loaders)

> **Policy:** Gumroad's own sales records are authoritative for revenue and order accounting. Do **not** purchase the product yourself, send fabricated `purchase` requests, invent transaction IDs, create dummy revenue in GA4, or ask a customer to purchase solely for analytics testing. Do **not** record customer PII (names, emails, IP addresses, client IDs, session IDs, payment details, or tokens) in this repository.

---

## 9-Step First-Sale Verification Procedure

### 1. Locate the first legitimate CutFlow Pro order in Gumroad
1. Sign in to Gumroad as **Apex Local Labs (`apexlocallabs`)**.
2. Open **Sales** (`https://gumroad.com/customers` or **Analytics → Sales**).
3. Filter by product **CutFlow Pro (Desktop Edition)** (`cutflow-pro` / `txxkel`) and confirm the order is a real, paid, non-refunded customer transaction.

### 2. Identify the actual transaction time
1. Record the exact Gumroad order timestamp (including timezone, e.g., UTC or CST) and the gross sale amount and currency (expected `$49.00 USD`, or applicable discounted/regional amount if a legitimate promo applied).
2. Keep the Gumroad order ID in Gumroad only — do **not** copy customer email or identifying metadata into repo logs.

### 3. Inspect GA4 Realtime or the Events report
1. Open Google Analytics (`https://analytics.google.com/analytics/web/`) for property **GetApexLocal** (`G-WQDDD9FCFY`).
2. If checking within **30 minutes** of the sale: open **Reports → Realtime** and inspect **Event count by Event name**.
3. If checking after **24–48 hours**: open **Reports → Engagement → Events** (and **Reports → Monetization → Ecommerce purchases**) filtered to the transaction date.

### 4. Identify the `purchase` event
1. Look for the exact event name `purchase` in **Realtime** or **Engagement → Events**.
2. Click into `purchase` and inspect only the actual parameters present in real GA4 data (e.g., `currency`, `value`, `transaction_id`, `items` / item name if populated). Do **not** assume a parameter exists unless observed in live GA4 data.

### 5. Compare actual product revenue without exposing customer information
1. Compare the GA4 `purchase` event's reported `value` and `currency` against the Gumroad order subtotal/total for `CutFlow Pro`.
2. Record only whether the currency (`USD`) and value are consistent (`YES`/`NO`), without pasting customer details, receipts, or full transaction payloads.

### 6. Detect duplicate purchases
1. Check whether the `purchase` event count for that sale window equals `1` (not `2+` for a single Gumroad order).
2. If using **Reports → Monetization → Ecommerce purchases** or **Explore** with `Transaction ID`, verify the same order did not fire multiple `purchase` events (e.g., on receipt page refresh).

### 7. Distinguish delayed analytics from missing instrumentation
1. **0–30 minutes after sale:** Check GA4 **Realtime**. If absent, wait before concluding failure — GA4 standard reports have a normal processing latency of **24–48 hours**.
2. **After 48 hours:** Re-check **Reports → Engagement → Events** for the sale date. If `purchase` is still `0` after 48 hours, verify that Gumroad Third-Party Analytics (`https://gumroad.com/settings/third_party_analytics`) still has `G-WQDDD9FCFY` enabled before assuming an instrumentation defect.

### 8. Record a privacy-related or ad-blocking discrepancy
1. Remember that GA4 legitimately undercounts orders when a buyer uses ad blockers, tracking-prevention browsers (Brave, Safari ITP, Firefox ETP), corporate firewalls, or declines analytics cookies.
2. A single missing GA4 `purchase` event when Gumroad's native `G-WQDDD9FCFY` integration is enabled is not by itself proof of broken instrumentation; document the discrepancy as a potential privacy/ad-blocker gap and re-verify on the next legitimate sale.
3. Never alter Gumroad sales/accounting records to match GA4.

### 9. Document the event without adding customer PII
1. Fill out the verification template below with sanitized `YES`/`NO` outcomes and a redacted screenshot (blur/crop any customer email, name, address, IP, or order PII before saving to `reports/gumroad-cutflow-2026-11-27/`).
2. Update `reports/gumroad-cutflow-2026-11-27/EXECUTION_REPORT.md` to change **Actual purchase observation** from `PENDING LEGITIMATE SALE` to `PASS` once confirmed.

---

## Reusable First-Sale Verification Record Template

*(Leave blank until the first legitimate customer order occurs — do not pre-populate with fictional data.)*

| Field | Recorded Value |
| :--- | :--- |
| **Date/time of legitimate sale** | `PENDING` |
| **Gumroad transaction verified** | `YES / NO` |
| **GA4 `purchase` event received** | `NOT YET OBSERVED` *(update to `YES` or `NO`)* |
| **Product association correct (`CutFlow Pro`)** | `YES / NO` |
| **Currency correct (`USD`)** | `YES / NO` |
| **Value consistent with applicable sale** | `YES / NO` |
| **Duplicate purchase event** | `UNKNOWN` *(update to `YES` or `NO`)* |
| **Final outcome** | `PENDING LEGITIMATE SALE` |
| **Evidence filename** | `TBD (sanitized screenshot, no PII)` |
