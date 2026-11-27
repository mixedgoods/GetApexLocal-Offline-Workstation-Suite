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

## 3. GA4 Web Stream & Cross-Domain Measurement Status — **BLOCKED ON GOOGLE AUTH IFRAME**
- Opened `https://analytics.google.com` and confirmed signed-in access to Web Stream **GetApexLocal** (`https://getapexlocal.com`, Stream ID `16323207084`, Measurement ID `G-WQDDD9FCFY`).
- Clicked **Configure tag settings** to open **Configure your domains**.
- **Exact Blocker:** The embedded Google Tag Manager settings iframe (`tagmanager.google.com`) redirected to `https://accounts.google.com`, which is a protected authentication origin blocked for agent actions (`iframe "Google Tag Manager" [frame origin="https://accounts.google.com" blocked]`).
- **Live `_gl=` Linker Verification:** Navigated from `https://getapexlocal.com/` and clicked `"Claim 6-Tool Toolkit ($179) →"` → landed cleanly on `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` with zero redirect loops and correct product display. The `_gl=` parameter was **not present** (`hasGlParam: false`), consistent with cross-domain conditions not yet configured inside Google Tag settings.
- **Exact Optional Owner Action (2 minutes):** Open GA4 Admin → Data Streams → **GetApexLocal** (`16323207084`) → **Configure tag settings** → **Configure your domains** → add conditions matching `getapexlocal.com`, `apexlocallabs.gumroad.com`, and `gumroad.com` (preserving any existing legitimate domains) and save.

---

## 4. Safe Live GA4 Event Testing on Gumroad (No Purchase Submitted)

Network requests to `googletagmanager.com` and `google-analytics.com/g/collect` were inspected live on public Gumroad pages after saving `G-WQDDD9FCFY`:

| Test Surface | `gtag/js?id=G-WQDDD9FCFY` | `g/collect` Events Observed | `view_item` | `add_to_cart` | Notes |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **Bundle Public Page** (`apexlocallabs.gumroad.com/l/apex-pro-bundle`) | **HTTP 200** | `en=page_view` (HTTP 204, `tid=G-WQDDD9FCFY`) | Not observed | N/A | Tag active & firing `page_view`; no ecommerce `view_item` hit emitted |
| **CutFlow Public Page** (`apexlocallabs.gumroad.com/l/cutflow-pro`) | **HTTP 200** | `en=page_view` (HTTP 204, `tid=G-WQDDD9FCFY`) | Not observed | N/A | Tag active & firing `page_view`; no ecommerce `view_item` hit emitted |
| **Purchase-Intent Click** (`"I want this!"` → `gumroad.com/checkout?product=txxkel&quantity=1`) | **HTTP 200** | `en=page_view` (HTTP 204, `tid=G-WQDDD9FCFY`, `dl=https://gumroad.com/checkout...`) | N/A | Not observed | Tag active on checkout URL; no `add_to_cart` hit emitted; cart item removed immediately afterward |

---

## 5. Purchase-Event Validation Limitation (Honest Scope)
- **No live or test purchase was submitted, no payment details were entered, and no refund was issued.**
- A live `purchase` event with sale value and currency can only be validated upon an actual completed sale (or future owner-authorized test transaction).
- The `G-WQDDD9FCFY` Gumroad third-party analytics integration is **configured, persisted, and verified active** across both `apexlocallabs.gumroad.com` product pages and `gumroad.com/checkout`. Gumroad's native sales reporting remains the authoritative source of truth for revenue and unit counts.
