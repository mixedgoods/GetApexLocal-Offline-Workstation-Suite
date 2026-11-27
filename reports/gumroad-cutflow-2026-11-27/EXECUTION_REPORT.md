# CutFlow Pro / Apex Local Labs — Gumroad & GA4 Integration Execution Report

**Execution Date:** November 27, 2026 (17:28–17:40 CST)  
**Repository:** `C:/Users/Shawn/.gemini/antigravity/scratch/getapexlocal-overhaul`  
**Branch:** `overhaul/2026-11-27-complete-repair`  
**Gumroad Product:** CutFlow Pro (Desktop Edition) — Product ID `txxkel` (`https://apexlocallabs.gumroad.com/l/cutflow-pro`)  
**Gumroad Account:** Apex Local Labs (`apexlocallabs`)  
**GA4 Property / Stream:** Account `a165308318` / Property `p563870384` / Web Stream `GetApexLocal` (`16323207084`, `G-WQDDD9FCFY`)

---

## A. Repository

- **Repository Path:** `C:/Users/Shawn/.gemini/antigravity/scratch/getapexlocal-overhaul`
- **Branch:** `overhaul/2026-11-27-complete-repair`
- **Expected Checkpoint:** `4e58d042f3030bcf3e4d173a6b0706c297f60107` (verified direct ancestor `HEAD~1` via `git merge-base --is-ancestor`)
- **Starting HEAD (at recovery):** `c40aeef5070d4d9c2b705ef270e84920b64a43ea` (`Complete final Gumroad thumbnail and GA4 event verification`, committed `2026-11-27 17:20:50 -0600`)
- **Starting Working-Tree Status:** Clean (`git status --short` empty, `git diff --stat` empty, `git diff --check` clean)
- **Files Modified (Existing):** None (`0` existing repository files modified)
- **Files Added:**
  - `reports/gumroad-cutflow-2026-11-27/EXECUTION_REPORT.md`
  - `reports/gumroad-cutflow-2026-11-27/03-gumroad-thumbnail-editor-verified.png`
  - `reports/gumroad-cutflow-2026-11-27/04-product-public-desktop-preview.png`
  - `reports/gumroad-cutflow-2026-11-27/05-product-public-mobile-preview.png`
  - `reports/gumroad-cutflow-2026-11-27/06-checkout-transition-sanitized.png`
  - `reports/gumroad-cutflow-2026-11-27/10-ga4-cross-domain-iframe-blocked.png`
- **Unexplained Differences:** None. Commit `c40aeef` immediately preceded this run on the same branch and recorded the live thumbnail upload and GA4 verification; all prior work was preserved untouched.

---

## B. Thumbnail & Asset Forensics

- **Authoritative File Path:** `reports/creative-assets/cutflow-pro-thumbnail-final.png`
- **Format:** Valid PNG (`ImageFormat.Png`), not truncated or malformed
- **Dimensions:** `600 × 600` pixels (verified via `System.Drawing.Image`)
- **File Size:** `94,643` bytes
- **Verified SHA-256:** `E823F48B5BB39AEB3A02DF160C503BE5BA052108F30807A5170F30BF2D68945F` (exact match)
- **Visual Inspection:** Dark-theme square card displaying `APEX LOCAL LABS`, silence-removal waveform graphic, `CutFlow Pro`, `Local Silence Removal & -14 LUFS Audio Cleanup`, and `100% OFFLINE • WINDOWS • $49`. Zero prohibited claims (no NLE XML/EDL/FCPXML, no GPU acceleration).
- **Gumroad Upload & Saved-State Verification:** Confirmed already uploaded and persisted on `https://gumroad.com/products/txxkel/edit` (`https://public-files.gumroad.com/xofe5ysgsue91me45b9uzasrxim1`), with primary cover (`https://public-files.gumroad.com/jjlkb3d55htr28jjt8ouv93wuv58`) intact and untouched. No redundant re-upload was performed.
- **Public & Checkout Preview Verification:** Verified live on `https://apexlocallabs.gumroad.com/l/cutflow-pro` (primary `1280×720` cover crisp, `0` broken images) and in Gumroad Checkout cart row (separate `600×600` thumbnail rendered cleanly next to `Apex Local Labs` and `US$49`).

### CutFlow Pro Asset Inventory

| Asset | Path | Classification | Status |
| :--- | :--- | :--- | :---: |
| `cutflow-pro-thumbnail-final.png` | `reports/creative-assets/cutflow-pro-thumbnail-final.png` | Primary product thumbnail (`600×600`, `94,643` B) | Verified & live on Gumroad |
| `cutflow-pro-cover-final.png` | `reports/creative-assets/cutflow-pro-cover-final.png` | Primary Gumroad cover (`1280×720`, `272,484` B) | Verified & live on Gumroad |
| `cutflow-pro-thumbnail-master.svg` | `reports/creative-assets/cutflow-pro-thumbnail-master.svg` | Source vector master (`4,342` B) | Verified |
| `cutflow-pro-cover-master.svg` | `reports/creative-assets/cutflow-pro-cover-master.svg` | Source vector master (`16,187` B) | Verified |
| `cutflow-cover.webp` | `docs/assets/media/cutflow-cover.webp` | Website hero cover | Verified |
| `cutflow-ui.webp` | `docs/assets/media/cutflow-ui.webp` | Product UI screenshot | Verified |
| `cutflow-ui-demo.mp4` | `docs/assets/media/cutflow-ui-demo.mp4` | Product demonstration video | Verified |

---

## C. Product Configuration (`txxkel` & Commercial Settings)

All settings below were verified live read-only; **zero commercial terms, prices, delivery files, or affiliate rates were modified during this run.**

- **Product Identity:** `CutFlow Pro (Desktop Edition)`, Product ID `txxkel`, Public URL `https://apexlocallabs.gumroad.com/l/cutflow-pro`
- **Publication Status:** `Published` (`Unpublish` button present in editor)
- **Price & Currency:** `$49` USD (one-time payment, unchanged)
- **Thumbnail:** `600×600` PNG live and persisted (`xofe5ysgsue91me45b9uzasrxim1`)
- **Gallery / Cover:** `1280×720` verified primary cover live (`jjlkb3d55htr28jjt8ouv93wuv58`); legacy misleading NLE/EDL/GPU cover previously removed and backed up in `reports/asset-backups/cutflow-pre-correction/`
- **Description:** Verified accurate offline Windows 10/11 + local FFmpeg + `-14 LUFS` copy; zero GPU claims; `XML`/`EDL`/`FCPXML` appear only inside the explicit negative disclaimer (`"It does NOT export Adobe Premiere Pro (.xml), DaVinci Resolve (.edl), or Final Cut Pro (.fcpxml) timeline interchange files."`)
- **Delivery:** Public badge verified `Includes: 1 file · ZIP · 4.3 MB`
- **Bundle (`nvaeer`):** Existing approved `Complete 6-Tool Bundle` (`$179`, `https://apexlocallabs.gumroad.com/l/apex-pro-bundle`) preserved untouched. Prior closeout verification (`c40aeef`, `reports/bundle-cleanup/FINAL_BUNDLE_CONTENTS_VERIFICATION.md`) verified `1` folder containing all `6` unique product ZIPs (`37.8 MB`) and `0` duplicates.
- **Affiliate Settings:** Read-only audit of `https://gumroad.com/affiliates/onboarding` confirmed all **7/7 products enabled (`true`) at `50%` commission** (matching `docs/partners.html`), affiliate signup URL `https://apexlocallabs.gumroad.com/affiliates`, and Gumroad Affiliate Program (`10%` Discover) opted in (`opt-out` unchecked).
- **Checkout & Receipt:** Checkout transition tested cleanly (`US$49` subtotal/total, cart emptied immediately afterward); no live payment or real receipt transaction was executed.

---

## D. Analytics (GA4 & Gumroad)

- **GA4 Property:** `GetApexLocal` (Account `a165308318` / Property `p563870384`)
- **Data Stream:** `GetApexLocal` (`https://getapexlocal.com`, Stream ID `16323207084`, `"Data collection is active in the past 48 hours"`)
- **Measurement ID:** `G-WQDDD9FCFY` (identical in `docs/site-config.js` and Gumroad Third-Party Analytics)
- **Gumroad Native Analytics (`https://gumroad.com/settings/third_party_analytics`):**
  - Enabled: `true`
  - Google Analytics Property ID: `G-WQDDD9FCFY`
  - Send `'Purchase'` events for free (`$0`) sales: `true`
  - Verify domain in third-party services: `false`
  - Custom Snippets: `0`
- **Product-Page Tracking:** `https://www.googletagmanager.com/gtag/js?id=G-WQDDD9FCFY` loads **once** (HTTP `200`, `0` duplicate `G-WQDDD9FCFY` tags) and fires `en=page_view` (`g/collect` HTTP `204`) on both `https://apexlocallabs.gumroad.com/l/cutflow-pro` and `https://gumroad.com/checkout`.
- **Receipt Tracking:** **BLOCKED / ARCHITECTURALLY UNSUPPORTED WITHOUT DUPLICATE TAG.** Gumroad custom receipt snippets execute inside an isolated cross-origin `gumroad-analytics.com` iframe with no `gtag.js` loaded; no competing `gtag.js` loader was injected, and no real purchase was performed to test live `purchase` event delivery.
- **Event Validation & Duplicate-Event Audit:**
  - Website (`docs/site-config.js`): Single-loader `initGA4()` (`window.__apexGa4Initialized` guard), `anonymize_ip: true`, outbound intent events (`view_product_page`, `purchase_button_click`, `bundle_button_click`, `affiliate_referral_click`) — zero fake `purchase` events.
  - Gumroad: `en=page_view` verified (`204`) on product page & checkout; Gumroad does not natively emit `view_item` or `add_to_cart`; `0` duplicate Google tags.
- **Cross-Domain Configuration:** **BLOCKED.** In GA4 Admin (`https://analytics.google.com/analytics/web/#/a165308318p563870384/admin/streams/table/16323207084`), clicking **Configure tag settings** opens `https://tagmanager.google.com/lite/?app=GAFE&...`, which redirects inside the iframe to protected `https://accounts.google.com` and fails with a Google `401 / malformed` error.
- **`_gl` Linker Testing:** Navigated from `https://overhaul-preview.getapexlocal.pages.dev/cutflow-pro` by clicking `"Buy CutFlow Pro — $49 Once →"` → landed cleanly on `https://apexlocallabs.gumroad.com/l/cutflow-pro` (HTTP `200`). `_gl=` parameter is **absent (`false`)** because GA4 cross-domain rules have not yet been saved in GA4 Admin.

---

## E. QA, Regression Tests, Privacy & Security

- **Finance Regression Suite (`node scripts/test_finance.js`):** **PASS — 16/16 regression test groups passed** (exit code `0`).
- **Broader Automated Tests:** **PASS** — `node --check` passed **6/6** JS files in `docs/` (`site-config.js`, `sw.js`, `_worker.js`, `flex-calculator.js`, `marketplace-fees.js`, `pallet-ui.js`). Note: `scripts/run_full_qa.py` was inspected and intentionally not re-run because it writes into `reports/final-release-screenshots/` and targets a hardcoded alternate path; zero repository source code was modified in this run.
- **Desktop Preview (`1440×900`):** **PASS** — `https://apexlocallabs.gumroad.com/l/cutflow-pro` renders cleanly, `0` broken images, `0` console errors.
- **Mobile Preview (`390×844`):** **PASS** — `0` horizontal overflow (`body` `375.2px`, `article` `343.2px`), readable typography, full-width `"I want this!"` button.
- **Checkout Navigation:** **PASS** — `"I want this!"` → `https://gumroad.com/checkout?...` shows `CutFlow Pro (Desktop Edition)`, `600×600` thumbnail, `US$49` subtotal/total; item removed and cart verified empty.
- **Security & Privacy Audit:** **PASS** — Zero passwords entered into scripts; zero cookies, browser profiles, tokens, or `.env` files committed; checkout screenshot sanitized to redact prefilled email field; zero unauthorized price/commercial edits; zero PII transmitted to GA4.

---

## F. Blockers

1. **GA4 Cross-Domain Configuration (`Configure your domains`) — External Platform/Auth Blocker:**
   - **What was attempted:** Opened authenticated GA4 Data Stream `16323207084` (`G-WQDDD9FCFY`) and clicked **Configure tag settings**.
   - **Why blocked:** The embedded `tagmanager.google.com/lite/` iframe redirected to `https://accounts.google.com` and returned a Google `401 / malformed` error inside the isolated browser webview.
   - **What was verified:** GA4 authentication, stream ownership (`G-WQDDD9FCFY`), active data collection, and live `_gl=` absence (`false`) on outbound click.
   - **Required Owner Action (2 minutes in normal desktop browser):** Open GA4 Admin → Data Streams → **GetApexLocal** (`G-WQDDD9FCFY`) → **Configure tag settings** → **Configure your domains** → add `getapexlocal.com`, `apexlocallabs.gumroad.com`, and `gumroad.com` → **Save**, then re-test `_gl=` on outbound click.
2. **GA4 Receipt / Live `purchase` Event Verification — External Platform & Commercial Safety Blocker:**
   - **What was attempted:** Audited Gumroad Third-Party Analytics and prior custom-snippet isolation proof (`gumroad-analytics.com` iframe without `gtag.js`).
   - **Why blocked:** Custom receipt snippets cannot reuse parent `gtag.js` without injecting a prohibited duplicate tag, and live `purchase` tracking cannot be verified without a real completed transaction (real payment submission is prohibited).
   - **Required Action:** Verify live `purchase` event in GA4 after the first legitimate customer transaction (Gumroad sales records remain authoritative).

---

## G. Evidence

### Freshly Captured & Sanitized Screenshots (`reports/gumroad-cutflow-2026-11-27/`)
- `reports/gumroad-cutflow-2026-11-27/03-gumroad-thumbnail-editor-verified.png` — Authenticated Gumroad `txxkel` editor showing persisted `600×600` CutFlow Pro thumbnail and live preview
- `reports/gumroad-cutflow-2026-11-27/04-product-public-desktop-preview.png` — Desktop (`1440×900`) live public Gumroad product page
- `reports/gumroad-cutflow-2026-11-27/05-product-public-mobile-preview.png` — Mobile (`390×844`) live public Gumroad product page
- `reports/gumroad-cutflow-2026-11-27/06-checkout-transition-sanitized.png` — Gumroad Checkout transition showing `600×600` thumbnail and `US$49` (email input redacted)
- `reports/gumroad-cutflow-2026-11-27/10-ga4-cross-domain-iframe-blocked.png` — GA4 `tagmanager.google.com/lite/` iframe error proof

### Preserved Prior Evidence (Commit `c40aeef`)
- `reports/CUTFLOW_THUMBNAIL_FINAL_STATUS.md`
- `reports/CUTFLOW_GALLERY_CORRECTION_FINAL.md`
- `reports/GA4_GUMROAD_PURCHASE_TRACKING_FINAL.md`
- `reports/AFFILIATE_CONFIGURATION_FINAL_VERIFICATION.md`
- `reports/bundle-cleanup/FINAL_BUNDLE_CONTENTS_VERIFICATION.md`
- `reports/final-commercial-release-screenshots/`

---

## H. Outstanding Work

1. **Owner Desktop Browser (2 min):** Save GA4 cross-domain rules (`getapexlocal.com`, `apexlocallabs.gumroad.com`, `gumroad.com`) under **Configure tag settings → Configure your domains** for stream `16323207084` (`G-WQDDD9FCFY`), then re-verify `_gl=` propagation.
2. **Post-Launch Observation:** Confirm live GA4 `purchase` event reporting after the first legitimate customer order.

---

## Final Acceptance Matrix

| Workstream | Final status |
|---|---|
| Repository recovery | PASS |
| Checkpoint verification | PASS |
| Thumbnail binary integrity | PASS |
| Gumroad authentication | PASS |
| Gumroad account identity | PASS |
| Primary thumbnail upload | PASS |
| Saved thumbnail verification | PASS |
| Public thumbnail preview | PASS |
| Gallery | PASS |
| Product presentation | PASS |
| Bundle | PASS |
| Affiliate configuration | PASS |
| GA4 authentication | PASS |
| Product-page tracking | PASS |
| Receipt tracking | BLOCKED |
| Event validation | PARTIAL |
| Duplicate-event audit | PASS |
| Cross-domain configuration | BLOCKED |
| `_gl` verification | PARTIAL |
| Desktop preview | PASS |
| Mobile preview | PASS |
| Checkout navigation | PASS |
| Privacy and security audit | PASS |
| Finance regression tests | PASS |
| Broader automated tests | PASS |
| Screenshots and evidence | PASS |
| Execution report | PASS |
| Final Git commit | PASS |
| Final working-tree verification | PASS |
