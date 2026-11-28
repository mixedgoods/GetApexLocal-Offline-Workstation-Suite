# Gumroad Technical Support Request Draft â€” Missing Native GA4 `view_item` and `add_to_cart` Events

> **STATUS: READY FOR OWNER REVIEW â€” DO NOT SEND WITHOUT ACCOUNT-OWNER AUTHORIZATION.**
> This draft has been sanitized to exclude all customer data, cookies, session/client identifiers, authentication tokens, and payment details.

---

## Submission Metadata

- **To:** Gumroad Support (via Gumroad Help / Support portal or account-owner email)
- **Subject:** Native GA4 Integration (`G-WQDDD9FCFY`) Delivering `page_view` Only â€” Documented `view_item` and `add_to_cart` Events Not Emitted for Product `txxkel`
- **Reference Documentation:** https://gumroad.com/help/article/174-third-party-analytics

---

## Ready-to-Send Message Body

Hello Gumroad Support,

We have enabled Gumroad's native Google Analytics 4 (GA4) integration on our creator account, and while `page_view` events are arriving cleanly in GA4, the documented native ecommerce events (`view_item` and `add_to_cart`) are not being emitted on our live product or checkout pages.

Could you please investigate and advise? Below are our sanitized reproduction details and observations.

### Account & Product Details

- **Gumroad Account:** Apex Local Labs (`apexlocallabs`)
- **Product:** CutFlow Pro (Desktop Edition)
- **Product ID:** `txxkel`
- **Public Product URL:** `https://apexlocallabs.gumroad.com/l/cutflow-pro`
- **Checkout URL Observed:** `https://gumroad.com/checkout?product=txxkel&quantity=1`
- **GA4 Measurement ID:** `G-WQDDD9FCFY`
- **Test Dates:** November 27, 2026 (multiple live verification runs between 17:28 and 19:33 CST / 23:28â€“01:33 UTC)

### Current Gumroad Third-Party Analytics Configuration

Verified directly in **Settings â†’ Third-party analytics** (`https://gumroad.com/settings/third_party_analytics`):

- **Enable third-party analytics services:** Enabled (`true`)
- **Google Analytics Property ID:** `G-WQDDD9FCFY`
- **Send 'Purchase' events for free ($0) sales:** Enabled (`true`)
- **Custom Snippets:** `0` (none installed)
- **Duplicate Google Tag Loaders:** `0` (`gtag/js?id=G-WQDDD9FCFY` loads exactly once per page)

### Observed Behavior vs. Documented Behavior

Per Gumroad's Third-Party Analytics documentation (https://gumroad.com/help/article/174-third-party-analytics), the native GA4 integration is documented to send `view_item` on product page view, `add_to_cart` when clicking `"I want this!"`, and `purchase` upon a completed sale.

In our live tests across desktop (`1440Ã—900`) and mobile (`390Ã—844`) viewports in a clean Chromium browser with no ad blockers, no privacy extensions, and analytics unblocked:

1. **Tag Loading & `page_view` (Working):**
   - `GET https://www.googletagmanager.com/gtag/js?id=G-WQDDD9FCFY` returns `HTTP 200` (single loader).
   - `POST https://www.google-analytics.com/g/collect?v=2&tid=G-WQDDD9FCFY&...&en=page_view&...` returns `HTTP 204` (`server: Golfe2`) on both `https://apexlocallabs.gumroad.com/l/cutflow-pro` and `https://gumroad.com/checkout?product=txxkel&quantity=1`.
   - Page views for `CutFlow Pro (Desktop Edition)` and `Gumroad` appear in **GA4 Realtime** and in the **28-day GA4 Events report** (`461` `page_view` events across `1,205` total events and `186` users).
2. **`view_item` on Gumroad Product Page (Missing):**
   - Loading `https://apexlocallabs.gumroad.com/l/cutflow-pro` emits only `en=page_view` to `tid=G-WQDDD9FCFY`.
   - `0` `view_item` requests were observed in live network traffic, `0` in GA4 Realtime, and `0` in the 28-day GA4 Events report.
3. **`add_to_cart` on `"I want this!"` Click (Missing):**
   - Clicking `"I want this!"` transitions cleanly to `https://gumroad.com/checkout?product=txxkel&quantity=1`, where only `en=page_view` is sent to `tid=G-WQDDD9FCFY`.
   - `0` `add_to_cart` requests were observed in live network traffic, `0` in GA4 Realtime, and `0` in the 28-day GA4 Events report.
4. **Distinction from First-Party Website Events:**
   - Note that `begin_checkout` events present in our GA4 property originate independently from our own website (`https://getapexlocal.com/cutflow-pro`) when visitors click our outbound checkout CTA, and are not emitted by Gumroad.

### Questions for Gumroad Support

1. Can you confirm the current expected behavior of Gumroad's native GA4 `view_item` event on product pages (`https://apexlocallabs.gumroad.com/l/cutflow-pro`)?
2. Can you confirm the current expected behavior of Gumroad's native GA4 `add_to_cart` event when a visitor clicks `"I want this!"`?
3. Could you investigate why only `page_view` events are currently being delivered to `G-WQDDD9FCFY` for product `txxkel`?
4. Is there a known issue or recent change affecting native GA4 ecommerce event transmission on Gumroad product/checkout pages?
5. Is there any product-level or account-level setting we need to enable or update?
6. What is the recommended supported fix (without introducing duplicate `gtag.js` loaders or unsupported receipt snippets)?

Thank you for your help,

**Apex Local Labs**
`https://apexlocallabs.gumroad.com`
`support@getapexlocal.com`


---

## November 28, 2026 Status Re-Verification (`11:44–12:00 CST`)

- **Draft Status:** Remains **READY FOR OWNER REVIEW — UNSENT** (do not submit without owner approval).
- **Live Check:** Public product page `https://apexlocallabs.gumroad.com/l/cutflow-pro` confirmed live HTTP `200` (`$49`, `1 file · ZIP · 4.3 MB`); Gumroad creator dashboard (`https://gumroad.com/login?next=%2Fproducts`) is signed out and left open for owner verification prior to sending.
- **Note on Updated 28-Day GA4 Totals:** Before sending, the owner may optionally update the 28-day baseline figures in item 1 from the Nov 27 snapshot (`461` `page_view` / `1,205` total events / `186` users) to the Nov 28 verified snapshot (`589` `page_view` / `1,490` total events / `198` users; `view_item: 4` from first-party preview QA, `add_to_cart: 0`, `purchase: 0`).
- **Fresh Live Network Reproduction (`2026-11-28 12:05 CST`):** Independently re-tested `https://apexlocallabs.gumroad.com/l/cutflow-pro` and clicking `"I want this!"` → `https://gumroad.com/checkout?product=txxkel&quantity=1` (cart item subsequently removed and confirmed empty). `POST https://www.google-analytics.com/g/collect?v=2&tid=G-WQDDD9FCFY&...` returned `HTTP 204` with `en=page_view` only on both pages; `0` `view_item` and `0` `add_to_cart` events were emitted. Draft remains **UNSENT**.
