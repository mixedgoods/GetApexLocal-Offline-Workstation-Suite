# GA4 & Gumroad Purchase Tracking — Final Configuration & Verification Report

**Verification Date:** November 27, 2026  
**Measurement ID:** `G-WQDDD9FCFY` (verified identical in `docs/site-config.js` and Gumroad Third-Party Analytics)  
**Gumroad Account:** Apex Local Labs (`apexlocallabs`)  
**GA4 Property / Stream:** Account `a165308318` / Property `p563870384` / Web Stream **GetApexLocal** (`https://getapexlocal.com`, Stream ID `16323207084`, Measurement ID `G-WQDDD9FCFY`)

---

## 1. Website GA4 Verification (`docs/site-config.js`)
- Confirmed `ga4MeasurementId: "G-WQDDD9FCFY"` with single-loader `initGA4()` (zero duplicate GA4 streams, zero fake `purchase` events on `getapexlocal.com`).
- Preserved untouched.

---

## 2. Gumroad Third-Party Analytics Configuration — **COMPLETED & VERIFIED**
- **URL:** `https://gumroad.com/settings/third_party_analytics`
- **Before:** `Enable third-party analytics services` = `ON`; `Google Analytics Property ID` = empty (`""`).
- **Action:** Entered **`G-WQDDD9FCFY`** into `Google Analytics Property ID` and clicked **Update settings**.
- **Reload Verification:** Reloaded `https://gumroad.com/settings/third_party_analytics` and confirmed **`G-WQDDD9FCFY`** persisted.
- **Unchanged Fields Confirmed:** `Facebook Pixel` (empty), `TikTok Pixel` (empty), `Send 'Purchase' events for free ($0) sales` (checked), `Domain verification` (OFF), `Snippets` (none).
- **Screenshot:** `reports/final-commercial-release-screenshots/gumroad_ga4_third_party_analytics_saved.png`

---

## 3. GA4 Web Stream & Cross-Domain Measurement Status — **BLOCKED (OWNER BROWSER ACTION REQUIRED)**
- Opened `https://analytics.google.com/analytics/web/` in a top-level tab and confirmed signed-in access to Property **GetApexLocal** (`p563870384`, Web Stream **GetApexLocal** `16323207084`, Measurement ID **`G-WQDDD9FCFY`**; live home telemetry showed `2` active users in the last 30 minutes and `72` active users / `534` events over 7 days).
- **Exact Blocker:** `analytics.google.com` rendered `InteractiveNodes: 0` and wedged the AUIT webview after 60s before **Admin → Data Streams → Configure tag settings → Configure your domains** could be saved (and prior inspection confirmed the embedded `tagmanager.google.com` settings iframe redirects to `https://accounts.google.com`, a protected authentication origin blocked for agents). Zero authentication bypass was attempted.
- **Live `_gl=` Linker Verification (Clean Isolated Chromium):** Navigated from `https://getapexlocal.com/` and clicked the Complete Bundle link → landed cleanly on `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` with zero redirect loops, HTTP 200, and `$179` product intact. The `_gl=` parameter was **not present** (`has_gl_param: false`), confirming cross-domain conditions are not yet configured in Google Tag settings.
- **Exact Optional Owner Action (2 minutes in a normal desktop browser):** Open GA4 Admin → Data Streams → **GetApexLocal** (`16323207084`) → **Configure tag settings** → **Configure your domains** → add exact domain conditions for `getapexlocal.com`, `apexlocallabs.gumroad.com`, and `gumroad.com` (preserving any existing legitimate rules) and save.

---

## 4. Dual-Context Live GA4 Event Diagnostics on Gumroad (Authenticated + Clean Isolated Chromium)

Network requests to `googletagmanager.com` and `google-analytics.com/g/collect` were inspected live in **both** (a) the authenticated Gumroad browser session and (b) a brand-new, clean, unauthenticated headless Chromium context with zero extensions or prior cookies:

| Test Surface | `gtag/js?id=G-WQDDD9FCFY` | `g/collect` Events Observed (`tid=G-WQDDD9FCFY`) | `view_item` | `add_to_cart` | Notes |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **Bundle Public Page** (`apexlocallabs.gumroad.com/l/apex-pro-bundle`) | **HTTP 200** | `en=page_view` (HTTP 204; `tfd=1914ms` clean / `8374ms` auth) | **NOT EMITTED** | N/A | `G-6LJN6D94N6` (Gumroad's own property) also fired ONLY `page_view` |
| **CutFlow Public Page** (`apexlocallabs.gumroad.com/l/cutflow-pro`) | **HTTP 200** | `en=page_view` (HTTP 204; `tfd=6483ms` clean / `12705ms` auth) | **NOT EMITTED** | N/A | `G-6LJN6D94N6` also fired ONLY `page_view` |
| **Add-to-Cart Click** (`"I want this!"` → `gumroad.com/checkout?_gl=...`) | **HTTP 200** | `en=page_view` (HTTP 204; `tfd=7290ms` clean / `8385ms` auth) | N/A | **NOT EMITTED** | `G-6LJN6D94N6` also fired ONLY `page_view`; cart item removed immediately & verified empty |

### Root-Cause Diagnosis for Missing `view_item` and `add_to_cart`
1. **Not a configuration error:** `G-WQDDD9FCFY` is saved and persisted in `https://gumroad.com/settings/third_party_analytics` (re-verified read-only Nov 27, 2026 15:47 CST; no duplicate tags or custom snippets).
2. **Not an ad-block, CSP, consent, or JS error:** `googletagmanager.com/gtag/js?id=G-WQDDD9FCFY` loads directly on-page (`HTTP 200`) and `google-analytics.com/g/collect` completes (`HTTP 204`) with `gcd=13l3l3l3l1l1` (consent granted) in both browser contexts.
3. **Platform behavior (Gumroad client-side GA4 integration):** Despite Gumroad's help article (`article/174-third-party-analytics`) mentioning ecommerce events, Gumroad's live storefront and checkout currently dispatch **only `page_view`** hits to `G-WQDDD9FCFY` (and likewise only `page_view` to Gumroad's own `G-6LJN6D94N6`) during product views and add-to-cart transitions. Gumroad does NOT emit `view_item`, `add_to_cart`, or `begin_checkout` via the built-in GA4 property ID integration.
4. **No duplicate tag injected:** Per safety instructions, no competing second Google tag or synthetic custom events were added.

---

## 5. Purchase-Event Validation Limitation (`NOT TESTED`)
- **No live or test purchase was submitted, no payment details were entered, and no refund was issued.**
- A live `purchase` event with sale value and currency can only be validated upon an actual completed sale (or future owner-authorized test transaction).
- Summary Status:
  - Website GA4 (`G-WQDDD9FCFY` + outbound intent events): **VERIFIED**
  - Gumroad Third-Party Analytics ID (`G-WQDDD9FCFY` saved & active `page_view` firing): **VERIFIED**
  - Gumroad `view_item` & `add_to_cart` events: **DIAGNOSED — NOT EMITTED BY GUMROAD PLATFORM**
  - Gumroad `purchase` event: **NOT TESTED (requires real sale)**
  - GA4 Cross-Domain (`Configure your domains` + `_gl=` from `getapexlocal.com`): **BLOCKED (requires 2-minute owner edit in desktop browser)**
