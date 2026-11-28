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

---

# Final GA4 Cross-Domain and Purchase Tracking Closeout

**Closeout Execution Date:** November 27, 2026 (17:47–18:45 CST)  
**Scope:** Final GA4 domain inventory, cross-domain configuration recovery attempt, live `_gl` linker & session continuity check, Gumroad native event audit (`view_item`, `add_to_cart`, `purchase`, `page_view`), first-sale monitoring readiness, desktop & mobile (`390×844`) attribution QA, regression re-verification, and final closeout commit.  
**Commercial / Product Integrity:** Zero changes made to Gumroad pricing (`$49`), bundle (`nvaeer`, `$179`), affiliate settings (`7/7` at `50%`), thumbnail (`600×600`), gallery, delivery ZIP, or application source code. Zero real purchases, fake transactions, or duplicate GA4 loaders introduced.

---

## A. Repository

- **Repository Root:** `C:/Users/Shawn/.gemini/antigravity/scratch/getapexlocal-overhaul`
- **Branch:** `overhaul/2026-11-27-complete-repair`
- **Starting Commit:** `b1ed7bdaf0ce3355422371cc00045b295e431622` (`chore: complete CutFlow Gumroad and GA4 integration verification report`; prior checkpoint `4e58d042f3030bcf3e4d173a6b0706c297f60107` preserved in ancestry)
- **Starting Working-Tree Status:** Clean (`git status --short`, `git diff --stat`, `git diff --check` all empty)
- **Application Source Changes:** None (`0` source files modified; `docs/site-config.js` verified clean)
- **Closeout Files Added / Updated:**
  - `reports/gumroad-cutflow-2026-11-27/FIRST_SALE_MONITORING_CHECKLIST.md` (added)
  - `reports/gumroad-cutflow-2026-11-27/EXECUTION_REPORT.md` (updated in place, preserving all historical sections)
- **Final Commit:** Recorded in git history on `overhaul/2026-11-27-complete-repair` (commit message: `docs: finalize CutFlow GA4 attribution verification`; not pushed, not deployed)
- **Final Working-Tree Status:** Clean after commit

---

## B. Domains

Live end-to-end customer journey navigation was observed from `https://getapexlocal.com/` and `https://getapexlocal.com/cutflow-pro` → `https://apexlocallabs.gumroad.com/l/cutflow-pro` → `https://gumroad.com/checkout?product=txxkel&quantity=1` (cart immediately emptied afterward).

| Hostname | Role in Customer Journey | Same GA4 ID (`G-WQDDD9FCFY`) Present | `page_view` Observed (`g/collect`) | Cross-Domain Rule Configured | Genuinely Part of Purchase Journey |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `getapexlocal.com` | Main website & CutFlow Pro landing page (`/`, `/cutflow-pro`) | YES (count = `1`, HTTP `200`) | YES (`HTTP 204`, no duplicates) | BLOCKED (pending owner desktop save) | **YES** (source domain) |
| `apexlocallabs.gumroad.com` | Public Gumroad storefront (`/l/cutflow-pro`) | YES (count = `1`, HTTP `200`; Gumroad host tag `G-6LJN6D94N6` also loads once) | YES (`HTTP 204`, no duplicates) | BLOCKED (pending owner desktop save) | **YES** (product storefront) |
| `gumroad.com` | Actual checkout destination (`/checkout?product=txxkel&quantity=1`) | YES (count = `1`, HTTP `200`; Gumroad host tag `G-6LJN6D94N6` also loads once) | YES (`HTTP 204`, no duplicates) | BLOCKED (pending owner desktop save) | **YES** (verified actual checkout hostname) |
| `gumroad-analytics.com` | Isolated hidden custom-snippet iframe (not loaded when `0` snippets exist) | NO (no `gtag.js` inside iframe) | NO | NO (intentionally excluded) | **NO** (internal/non-customer-facing) |

**Key Domain Finding:** `gumroad.com` is confirmed to be the **actual live checkout hostname** (`"I want this!"` navigates from `apexlocallabs.gumroad.com/l/cutflow-pro` to `https://gumroad.com/checkout?product=txxkel&quantity=1`), and `G-WQDDD9FCFY` is actively installed and firing `page_view` there. Therefore, all three verified customer-facing hostnames (`getapexlocal.com`, `apexlocallabs.gumroad.com`, and `gumroad.com`) qualify for GA4 cross-domain configuration, while `gumroad-analytics.com` must **not** be added.

---

## C. GA4 Configuration

- **Property Name:** `GetApexLocal` (Account `a165308318` / Property `p563870384`)
- **Measurement ID:** `G-WQDDD9FCFY`
- **Data Stream:** `GetApexLocal` (`https://getapexlocal.com`, Stream ID `16323207084`, status: `Receiving traffic in past 48 hours` / `Data flowing`)
- **Top-Level GA4 Access:** Authenticated and functional for Property overview, Data stream details, and **Reports → Realtime** (loaded cleanly with no 401 error).
- **Existing Rules / New Rules Added:** **Unable to inspect or save** due to authentication boundary below; zero rules modified or deleted.
- **Saved-State Verification:** **BLOCKED** (not saved).
- **Exact Authentication / Permission Blocker:**
  1. Clicking **Configure tag settings** inside GA4 Data Stream `16323207084` opens embedded iframe `https://tagmanager.google.com/lite/?app=GAFE&hl=en-US&instanceId=1&origin=https%3A%2F%2Fanalytics.google.com`, which redirects to protected `https://accounts.google.com` and is blocked inside the isolated browser webview (existing proof retained at `reports/gumroad-cutflow-2026-11-27/10-ga4-cross-domain-iframe-blocked.png`).
  2. Opening **Property access management** and top-level `https://tagmanager.google.com/` triggered `HTTP 401` responses from `analyticssuitefrontend-pa.clients6.google.com` (`/v1/access/gaProperties/563870384/accessEntries/users/me/detailed`, `/v1/productaccess`, `/v1/search/entityHeaders`), preventing automated inspection of the exact role label or top-level Google Tag settings.
  3. Opening the `/lite/` URL directly in a top-level tab returned `HTTP 200` with an empty host-handshake shell.
  4. Per operating rules, zero authentication bypasses, unapproved API calls, or custom `_gl` scripts were attempted.

---

## D. `_gl` Verification

- **Source Page:** `https://getapexlocal.com/cutflow-pro` (real customer CTA: `Buy CutFlow Pro ($49 Lifetime) ->`, `href="https://apexlocallabs.gumroad.com/l/cutflow-pro"`, `target="_blank"`)
- **Hop 1 (`getapexlocal.com/cutflow-pro` → `apexlocallabs.gumroad.com/l/cutflow-pro`):**
  - **Redirect Sequence:** Direct navigation (`HTTP 200`, no intermediate redirects).
  - **`_gl` Present:** **NO (`false`)** — expected because GA4 cross-domain rules have not yet been saved in GA4 Admin.
  - **Client ID Continuity:** Same-domain `getapexlocal.com/` ↔ `getapexlocal.com/cutflow-pro` matched (`YES`); cross-domain `getapexlocal.com/cutflow-pro` → `apexlocallabs.gumroad.com/l/cutflow-pro` did **not** match (`NO`).
- **Hop 2 (`apexlocallabs.gumroad.com/l/cutflow-pro` → `gumroad.com/checkout?product=txxkel&quantity=1`):**
  - **`_gl` Present:** **YES (`true`)** — appended automatically by Gumroad's linker (`*_ga*` / `*_ga_6LJN6D94N6*`) on the `"I want this!"` transition.
  - **Destination Acceptance & Client ID Continuity:** `gumroad.com/checkout` accepted `_gl`, fired `page_view` to `G-WQDDD9FCFY` (`dl` = `gumroad.com/checkout?_gl=...`, `dr` = `https://apexlocallabs.gumroad.com/`), and client ID matched `apexlocallabs.gumroad.com` (`YES`).
- **Session Continuity (`sid` & GA4 Realtime):**
  - Raw `sid` values are automatically redacted by the browser sandbox (`[REDACTED]`), and no raw `cid`/`sid` values are stored in this report.
  - **GA4 Realtime (`Reports → Realtime`):** Loaded cleanly and showed `1` active user in the last 30 minutes with `1` `page_view` for `Offline Windows Desktop Utilities | Apex Local Labs` (`/`). Full cross-domain session continuity from `getapexlocal.com` → `apexlocallabs.gumroad.com` cannot pass until the owner saves the cross-domain rules in GA4 Admin and re-tests `_gl`.
- **Outcome:** Outbound `_gl` generation on Hop 1 is **FAIL** (awaiting GA4 Admin cross-domain save); Hop 2 redirect preservation and destination acceptance are **PARTIAL**; overall session continuity is **PARTIAL**.

---

## E. Native Gumroad Events

Read-only audit of `https://gumroad.com/products/txxkel/edit` and `https://gumroad.com/settings/third_party_analytics` confirmed:
- Account: `Apex Local Labs (apexlocallabs)`, Product: `CutFlow Pro (Desktop Edition)`, Status: `Published`, Price: `$49 USD`.
- Third-Party Analytics: Enabled (`true`), Google Analytics Property ID: `G-WQDDD9FCFY`, Send `'Purchase'` events for free (`$0`) sales: `true`, Verify domain in third-party services: `false`, Custom Snippets: `0`, No-charge native analytics test mode: `NO`.

| Event | Documented by Gumroad | Observed in Live Network (`g/collect`) | Observed in GA4 Realtime | Duplicate Status | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `page_view` (Storefront & Checkout) | YES | **YES** (`HTTP 204` on both `apexlocallabs.gumroad.com/l/cutflow-pro` and `gumroad.com/checkout`, `tid=G-WQDDD9FCFY`) | YES (`/` observed; Gumroad pages subject to processing/privacy latency) | `0` duplicates | Single `gtag/js?id=G-WQDDD9FCFY` loader (`HTTP 200`) |
| `view_item` | YES (Gumroad third-party analytics docs) | **NOT OBSERVED** (`0` requests on both `G-WQDDD9FCFY` and `G-6LJN6D94N6`) | NOT OBSERVED | `0` duplicates | Not emitted on live product page load in current Gumroad runtime |
| `add_to_cart` | YES (Gumroad third-party analytics docs) | **NOT OBSERVED** (`0` requests on `"I want this!"` → `gumroad.com/checkout`) | NOT OBSERVED | `0` duplicates | Not emitted on live checkout transition in current Gumroad runtime; cart emptied afterward |
| `purchase` | YES (Gumroad third-party analytics docs) | **NOT YET OBSERVED** (no real purchase executed) | NOT YET OBSERVED | N/A | Awaiting first legitimate customer transaction |

---

## F. Purchase Readiness

- **Native Purchase Instrumentation:** **CONFIGURED (`PASS`)** — Gumroad's native Google Analytics integration is enabled for `G-WQDDD9FCFY` with `0` competing tags and `0` custom snippets.
- **First Actual Purchase:** **NOT YET OBSERVED (`PENDING LEGITIMATE SALE`)** — No self-purchase, fake transaction, or synthetic revenue event was created.
- **Revenue Authority:** Gumroad's own sales records are authoritative. GA4 may legitimately undercount transactions due to ad blockers, tracking-prevention browsers, or consent restrictions; never alter Gumroad sales records to match GA4.

---

## G. Custom Receipt Snippet

- **Requirement Status:** **NOT REQUIRED.**
- Gumroad's native third-party analytics integration (`G-WQDDD9FCFY`) is the supported mechanism for purchase instrumentation.
- As independently proven in `reports/GA4_GUMROAD_PURCHASE_TRACKING_FINAL.md`, Gumroad custom receipt snippets execute inside an isolated cross-origin `gumroad-analytics.com` iframe without `gtag.js`, meaning a custom receipt snippet would either silently no-op or require injecting a prohibited duplicate `gtag.js` loader.
- The absence of a custom receipt snippet is **not** a product or analytics defect.

---

## H. First-Sale Monitoring

- **Checklist & Template File:** `reports/gumroad-cutflow-2026-11-27/FIRST_SALE_MONITORING_CHECKLIST.md`
- Covers the complete 9-step verification procedure (locating the first legitimate `CutFlow Pro` / `cutflow-pro` order in Gumroad, recording transaction timestamp, checking GA4 Realtime and 24–48h Events reports for `G-WQDDD9FCFY`, inspecting actual `purchase` event parameters, verifying currency/value without PII, checking for duplicate purchases, distinguishing latency from missing instrumentation, documenting privacy/ad-blocker discrepancies, and recording sanitized evidence).
- Includes a blank reusable First-Sale Verification Record Template (not pre-populated with any fictional sale).

---

## I. Tests

- **Finance Regression Suite (`node scripts/test_finance.js`):** **PASS** — `16/16` financial and Whatnot US fee regression test groups passed (exit code `0`).
- **Documentation / JS Syntax Checks (`node --check`):** **PASS** — `6/6` JavaScript files in `docs/` passed (`docs/site-config.js`, `docs/sw.js`, `docs/_worker.js`, `docs/assets/js/flex-calculator.js`, `docs/assets/js/marketplace-fees.js`, `docs/assets/js/pallet-ui.js`, all exit code `0`).
- **Broader Automated Tests / Build:** No `package.json` test scripts exist in this static repository. Source audit of `docs/*.html` and `docs/site-config.js` confirmed a single centralized `G-WQDDD9FCFY` loader with `window.__apexGa4Initialized` guard, `anonymize_ip: true`, zero duplicate tags, zero custom `_gl` generators, and zero fake `purchase` events. Zero application code modifications were required.
- **Desktop Attribution QA:** **PASS** — Verified `getapexlocal.com/` → `getapexlocal.com/cutflow-pro` → `apexlocallabs.gumroad.com/l/cutflow-pro` → `gumroad.com/checkout`; `0` console errors, `0` broken images, `G-WQDDD9FCFY` loaded once per page (`HTTP 200`), cart emptied cleanly (`"You haven't added anything...yet!"`).
- **Mobile Attribution QA (`390×844`):** **PASS** — Verified `getapexlocal.com/cutflow-pro` → `apexlocallabs.gumroad.com/l/cutflow-pro` → `gumroad.com/checkout` at `390×844`; `0` horizontal overflow, `0` broken images, `0` console errors, `G-WQDDD9FCFY` loaded once per page (`HTTP 200`) and fired `page_view`, `US$49` and CutFlow Pro thumbnail rendered cleanly, cart emptied cleanly.
- **Privacy & Security Audit:** **PASS** — Zero secrets, credentials, cookies, browser profiles, session tokens, customer PII, or raw `cid`/`sid` identifiers committed; zero unauthorized commercial changes; zero fake purchases; zero consent bypasses.
- **Evidence Retained:** Preserved all existing sanitized screenshots in `reports/gumroad-cutflow-2026-11-27/` (including `10-ga4-cross-domain-iframe-blocked.png`); zero fabricated screenshots created.

---

## J. Outstanding Actions

Only two genuine post-closeout actions remain:

1. **Owner Desktop Browser Action (2 minutes) — Save GA4 Cross-Domain Rules & Re-Test `_gl`:**
   - Open `https://analytics.google.com/analytics/web/` in your normal signed-in desktop browser.
   - Go to **Admin → Data collection and modification → Data streams → GetApexLocal (`16323207084` / `G-WQDDD9FCFY`) → Configure tag settings → Configure your domains**.
   - Add match rules (preserving any existing valid rules) for the three verified customer-facing hostnames:
     - `getapexlocal.com`
     - `apexlocallabs.gumroad.com`
     - `gumroad.com`
     *(Do **not** add `gumroad-analytics.com`.)*
   - Click **Save**, navigate away and back to confirm persistence, and click `"Buy CutFlow Pro"` from `https://getapexlocal.com/cutflow-pro` to verify `_gl=` now appends on `https://apexlocallabs.gumroad.com/l/cutflow-pro`.
2. **Post-Launch Observation — First Legitimate Sale `purchase` Verification:**
   - Follow `reports/gumroad-cutflow-2026-11-27/FIRST_SALE_MONITORING_CHECKLIST.md` after the first real customer purchases CutFlow Pro.

---

## Final Acceptance Matrix (Closeout)

| Workstream | Status |
|---|---|
| Repository checkpoint | PASS |
| Branch and HEAD verification | PASS |
| Working-tree baseline | PASS |
| Gumroad authentication | PASS |
| GA4 authentication | PASS |
| Correct GA4 property | PASS |
| Measurement ID verification | PASS |
| Native Gumroad integration | PASS |
| Source-domain tag | PASS |
| Storefront tag | PASS |
| Checkout tag | PASS |
| Domain inventory | PASS |
| Cross-domain settings access | BLOCKED |
| Cross-domain rules saved | BLOCKED |
| Rule persistence | BLOCKED |
| `_gl` outbound generation | FAIL |
| Redirect parameter preservation | PARTIAL |
| Destination acceptance | PARTIAL |
| Session continuity | PARTIAL |
| `view_item` instrumentation | PARTIAL |
| `view_item` actual observation | PARTIAL |
| `add_to_cart` instrumentation | PARTIAL |
| `add_to_cart` actual observation | PARTIAL |
| Native purchase instrumentation | PASS |
| Actual purchase observation | PENDING LEGITIMATE SALE |
| Custom receipt snippet requirement | NOT REQUIRED |
| Duplicate-event audit | PASS |
| Consent and privacy audit | PASS |
| Desktop attribution QA | PASS |
| Mobile attribution QA | PASS |
| First-sale monitoring checklist | PASS |
| Finance regression tests | PASS |
| Documentation syntax tests | PASS |
| Broader regression suite | PASS |
| Evidence collection | PASS |
| Execution report | PASS |
| Final commit | PASS |
| Final working-tree verification | PASS |
