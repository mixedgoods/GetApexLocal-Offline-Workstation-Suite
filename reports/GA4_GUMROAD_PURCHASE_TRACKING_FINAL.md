# GA4 & Gumroad Purchase Tracking — Final Configuration, Custom Snippet Diagnosis & Cross-Domain Verification Report

**Final Verification Date:** November 27, 2026 (17:13 CST)  
**Measurement ID:** `G-WQDDD9FCFY` (verified identical in `docs/site-config.js` and Gumroad Third-Party Analytics)  
**Gumroad Account:** Apex Local Labs (`apexlocallabs`)  
**GA4 Property / Stream:** Account `a165308318` / Property `p563870384` / Web Stream **GetApexLocal** (`https://getapexlocal.com`, Stream ID `16323207084`, Measurement ID `G-WQDDD9FCFY`)

---

## 1. Website GA4 Verification (`docs/site-config.js`) — **`VERIFIED`**
- Confirmed `ga4MeasurementId: "G-WQDDD9FCFY"` with single-loader `initGA4()` (zero duplicate GA4 streams, zero fake `purchase` events on `getapexlocal.com`).
- Confirmed live on `https://getapexlocal.com/`: clicking outbound Gumroad CTAs fires `en=begin_checkout` (`value: 49`, `checkout_url: https://apexlocallabs.gumroad.com/l/cutflow-pro`) and outbound `en=click` to `G-WQDDD9FCFY` (HTTP `204`).

---

## 2. Gumroad Third-Party Analytics Configuration — **`COMPLETE` & `VERIFIED`**
- **URL:** `https://gumroad.com/settings/third_party_analytics`
- **Verified Final State (reloaded Nov 27, 2026 17:06 CST):**
  - `Enable third-party analytics services`: **ON** (`true`)
  - `Google Analytics Property ID`: **`G-WQDDD9FCFY`**
  - `Facebook Pixel`: empty (`""`)
  - `TikTok Pixel`: empty (`""`)
  - `Send 'Purchase' events for free ($0) sales`: **ON** (`true`)
  - `Verify domain in third-party services`: **OFF** (`false`)
  - `Custom Snippets`: **`0`** (pilot test snippet cleanly removed after empirical diagnosis below; zero duplicate Google tags)
- **Screenshot:** `reports/final-commercial-release-screenshots/gumroad_ga4_third_party_analytics_final_2026-11-27.png`

---

## 3. Final Native GA4 Event Diagnostic on Gumroad — **`VERIFIED` (Root Cause Confirmed)**
Re-verified on `https://apexlocallabs.gumroad.com/l/cutflow-pro` and `https://gumroad.com/checkout` (Nov 27, 2026 16:56 CST):
- `GET https://www.googletagmanager.com/gtag/js?id=G-WQDDD9FCFY` → **HTTP `200`** (loaded directly in top-level `apexlocallabs.gumroad.com` document; `0` iframes prior to adding any custom snippet; `0` console errors).
- `POST https://www.google-analytics.com/g/collect?...&tid=G-WQDDD9FCFY&en=page_view` → **HTTP `204`** on both product page and checkout (once each; zero duplicates).
- **`view_item`:** **NOT EMITTED** natively (0 requests for both `G-WQDDD9FCFY` and Gumroad's own `G-6LJN6D94N6`).
- **`add_to_cart`:** **NOT EMITTED** natively after clicking the real `"I want this!"` CTA (`<a href="https://gumroad.com/checkout?product=txxkel&quantity=1" target="_top">I want this!</a>`). Test cart item was immediately removed and cart verified empty.

---

## 4. Custom Snippet Pilot Test & Empirical `gumroad-analytics.com` Isolation Proof — **`BLOCKED / ARCHITECTURALLY UNSUPPORTED WITHOUT DUPLICATE TAG`**

Before installing 14 custom snippets (7 Product Page + 7 Receipt), a single pilot Product Page snippet (`GA4 Product Events - CutFlow Pro (txxkel)`) was saved in `https://gumroad.com/settings/third_party_analytics` (`Location: Product page`, `Products: CutFlow Pro (Desktop Edition)`), reload-verified, and tested live on `https://apexlocallabs.gumroad.com/l/cutflow-pro`:

### Observed Runtime Behavior
1. **Isolated Cross-Origin Iframe:** As soon as a custom snippet exists, Gumroad injects a hidden `<iframe>` (`visible: false`) that loads **`GET https://gumroad-analytics.com/txxkel?location=product`** (**HTTP `200`**).
2. **Direct HTTP Inspection of `https://gumroad-analytics.com/txxkel?location=product`:** Confirmed the iframe document is a **bare HTML shell** containing ONLY Gumroad's `alert`/`confirm`/`prompt`/`print` stubs and the raw custom `<script>` — **with ZERO `gtag.js` loaded inside `gumroad-analytics.com`**.
3. **Live Event Result:** Neither `view_item` nor `add_to_cart` fired (`0` `g/collect` events other than Gumroad's native `en=page_view`).
4. **Two Independent Architectural Constraints Confirmed:**
   - **CTA Click Tracking (`add_to_cart`) is Unsupported:** Inside the cross-origin `gumroad-analytics.com` iframe, `document.addEventListener("click", ...)` cannot observe clicks on `"I want this!"` in the parent `apexlocallabs.gumroad.com` DOM (and cross-origin parent DOM access is forbidden).
   - **Reusing Parent `window.gtag` is Impossible Without a Duplicate `gtag.js` Loader:** Inside `gumroad-analytics.com`, pushing to `window.dataLayer` without loading a second `gtag/js?id=G-WQDDD9FCFY` inside the iframe is a silent no-op. Per strict release rules (**"Do not create a competing Google tag. Do not insert another `gtag.js` loader."**), no duplicate `gtag.js` loader was injected.
5. **Clean Rollback of Pilot Snippet:** The pilot snippet `GA4 Product Events - CutFlow Pro (txxkel)` was deleted, settings were saved and reload-verified, leaving Gumroad Third-Party Analytics completely clean (`G-WQDDD9FCFY` ON, `0` snippets, `0` dead/no-op scripts, `0` duplicate tags).
6. **Receipt Snippets (`$VALUE`, `$CURRENCY`, `$ORDER`):** Gumroad's Receipt snippet documentation confirms `$VALUE`, `$CURRENCY`, and `$ORDER` placeholder syntax, but Receipt snippets execute in the same `gumroad-analytics.com/<id>?location=receipt` isolated iframe (which has no `gtag.js`). Installing `window.dataLayer.push`-only Receipt snippets without a competing `gtag.js` loader would likewise be a no-op, so none were installed.

- **Screenshots:**
  - Snippets UI inspected: `reports/final-commercial-release-screenshots/gumroad_snippets_ui_inspected_2026-11-27.png`
  - Final cleaned Third-Party Analytics: `reports/final-commercial-release-screenshots/gumroad_ga4_third_party_analytics_final_2026-11-27.png`

---

## 5. GA4 Cross-Domain Measurement & Live `_gl=` Verification — **`BLOCKED (OWNER DESKTOP BROWSER ACTION REQUIRED)`**
- Opened `https://analytics.google.com/analytics/web/#/a165308318p563870384/admin/streams/table/16323207084` signed in to **GetApexLocal** (`p563870384`, Web Stream `16323207084`, `G-WQDDD9FCFY`).
- **Exact Blocker:** Clicking **Configure tag settings** opened `<iframe title="Google Tag Manager" src="https://tagmanager.google.com/lite/?app=GAFE&hl=en-US&instanceId=1&origin=https%3A%2F%2Fanalytics.google.com">`, which redirected inside the iframe to protected auth origin `https://accounts.google.com` and returned **`401. That's an error. The server cannot process the request because it is malformed. It should not be retried.`** Zero auth bypass was attempted.
- **Live `_gl=` Linker Test (`https://getapexlocal.com/` → `https://apexlocallabs.gumroad.com/l/cutflow-pro`):**
  - Outbound click opened `https://apexlocallabs.gumroad.com/l/cutflow-pro` cleanly (HTTP `200`, `$49`, zero redirect loops, valid query string).
  - **`_gl=` present?** **`NO` (`hasGl: false`)**.
  - **Client ID Continuity:** `getapexlocal.com` fired `cid=602344412.1795820967`; `apexlocallabs.gumroad.com` fired a separate `cid=1728276815.1795818245`.
- **Screenshots:**
  - GA4 Tag Settings iframe blocker: `reports/final-commercial-release-screenshots/ga4_cross_domain_iframe_blocked_2026-11-27.png`
  - Live linker test landing page: `reports/final-commercial-release-screenshots/ga4_linker_test_cutflow_2026-11-27.png`
- **Exact 2-Minute Owner Action (Normal Desktop Browser):**
  1. Open GA4 Admin → Data Streams → **GetApexLocal** (`16323207084` / `G-WQDDD9FCFY`) → **Configure tag settings** → **Configure your domains**.
  2. Add exact domain conditions for `getapexlocal.com`, `apexlocallabs.gumroad.com`, and `gumroad.com` (preserving any existing legitimate rules) and click **Save**.
  3. Verify `_gl=` appears when clicking from `https://getapexlocal.com/` to `https://apexlocallabs.gumroad.com/l/apex-pro-bundle`.

---

## 6. Purchase-Event Validation Limitation — **`NOT TESTED`**
- **No fake or simulated purchase was created, no card details were entered, and no refund was issued.**
- A live GA4 `purchase` event can only be verified after an actual legitimate future customer transaction generates a Gumroad receipt. Gumroad's sales records remain authoritative.

---

## 7. Summary Status Matrix
| Component | Status |
| :--- | :---: |
| Website GA4 (`G-WQDDD9FCFY`, `page_view`, outbound `begin_checkout` / `click`) | **VERIFIED** |
| Gumroad Third-Party Analytics (`G-WQDDD9FCFY` ON, `0` duplicate tags, `0` broken snippets) | **COMPLETE & VERIFIED** |
| Gumroad Native `page_view` on Product & Checkout | **VERIFIED** |
| Gumroad Native `view_item` & `add_to_cart` | **DIAGNOSED — NOT EMITTED BY GUMROAD** |
| Gumroad Custom Product/Receipt Snippets (without competing `gtag.js`) | **UNSUPPORTED (`gumroad-analytics.com` isolated iframe)** |
| GA4 Cross-Domain (`Configure your domains` + `_gl=`) | **BLOCKED (2-min owner action in desktop browser)** |
| Live GA4 `purchase` Event | **NOT TESTED (requires real future sale)** |
