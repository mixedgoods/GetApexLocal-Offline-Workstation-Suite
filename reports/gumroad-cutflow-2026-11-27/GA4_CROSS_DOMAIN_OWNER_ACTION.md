# GA4 Cross-Domain Configuration â€” Owner Manual Action Handoff

**Property:** `GetApexLocal` (Account `a165308318` / Property `p563870384`)
**Web Data Stream:** `GetApexLocal` (Stream ID `16323207084`)
**Measurement ID:** `G-WQDDD9FCFY`
**Current Status:** **BLOCKED** (awaiting owner save in normal signed-in desktop browser; re-verified `2026-11-28 11:15 CST`)
**Estimated Owner Effort:** ~2 minutes

---

## Why Owner Action Is Required

Inside the isolated Antigravity browser webview, clicking **Configure tag settings** on Stream `16323207084` loads an embedded iframe (`https://tagmanager.google.com/lite/?app=GAFE&...`) that redirects to `https://accounts.google.com` and returns a Google `HTTP 401` (`malformed request`) authentication boundary error (evidence retained at `reports/gumroad-cutflow-2026-11-27/10-ga4-cross-domain-iframe-blocked.png`). No approved desktop Chrome automation channel is attached to this environment, and credentials/cookies are never extracted or bypassed.

Because GA4 cross-domain rules have not yet been saved in GA4 Admin, outbound clicks from `getapexlocal.com/cutflow-pro` to `apexlocallabs.gumroad.com/l/cutflow-pro` (Hop 1) do **not** yet append `_gl=`.

---

## Exact Configuration Steps (Normal Desktop Chrome)

1. Open `https://analytics.google.com/analytics/web/` in your normal signed-in desktop browser (using the Google account with **Editor** or **Administrator** access to property `GetApexLocal`).
2. Click **Admin** (gear icon, bottom-left).
3. Under **Data collection and modification**, click **Data streams**.
4. Select the Web stream **GetApexLocal** (`https://getapexlocal.com`, Stream ID `16323207084`, Measurement ID `G-WQDDD9FCFY`).
5. Under **Google tag**, click **Configure tag settings**.
6. Under **Settings**, click **Configure your domains**.
7. Click **Add condition** (preserving any existing valid rules) and add **Match type: Contains** for each of these **exact three customer-facing hostnames** (hostnames only â€” no `https://` and no URL paths):
   - `getapexlocal.com`
   - `apexlocallabs.gumroad.com`
   - `gumroad.com`
8. **Do NOT add:** `gumroad-analytics.com` (this is Gumroad's internal hidden custom-snippet iframe, not a customer-facing domain).
9. Click **Save** (top-right).

---

## Persistence Verification (30 Seconds)

1. Navigate away from **Configure your domains** (for example, click **Back** to **Data streams** or reload the browser tab).
2. Re-open **GetApexLocal (`16323207084`) â†’ Configure tag settings â†’ Configure your domains**.
3. Confirm all three hostnames (`getapexlocal.com`, `apexlocallabs.gumroad.com`, `gumroad.com`) remain listed and saved.

---

## Two-Minute Live `_gl` Linker Verification Procedure

Allow ~1â€“2 minutes after saving for Google's tag configuration to propagate, then test in a normal browser window (no ad blockers):

1. **Hop 1 (`getapexlocal.com/cutflow-pro` â†’ `apexlocallabs.gumroad.com/l/cutflow-pro`):**
   - Open `https://getapexlocal.com/cutflow-pro` (or the deployed overhaul preview).
   - Click the primary **Buy CutFlow Pro â€” $49 Once â†’** button.
   - Verify the destination URL in the address bar now contains `?_gl=...` (including `_ga` and `_ga_WQDDD9FCFY` tokens).
   - Confirm no redirect strips `_gl=` before `apexlocallabs.gumroad.com/l/cutflow-pro` finishes loading.
2. **Hop 2 (`apexlocallabs.gumroad.com/l/cutflow-pro` â†’ `gumroad.com/checkout`):**
   - Click **"I want this!"** on the CutFlow Pro Gumroad page.
   - Verify `https://gumroad.com/checkout?product=txxkel&quantity=1&_gl=...` loads with `_gl=` intact and fires `page_view` to `G-WQDDD9FCFY`.
   - **Do NOT submit payment.** Immediately click **Remove** to empty the cart and confirm the cart is empty.
3. **Session Continuity Check:**
   - Open **GA4 â†’ Reports â†’ Realtime** and confirm the active session across `getapexlocal.com`, `apexlocallabs.gumroad.com`, and `gumroad.com` is attributed without splitting into a new referral session from `getapexlocal.com`.
4. **Update Status:**
   - Once saved and verified, update `GA4 cross-domain rules`, `_gl Hop 1`, `_gl Hop 2`, and `Session continuity` in `reports/gumroad-cutflow-2026-11-27/EXECUTION_REPORT.md`.


---

## November 28, 2026 Status Re-Verification (`11:44–12:00 CST`)

- **Status:** Remains **BLOCKED** pending owner save in normal desktop Chrome (`getapexlocal.com`, `apexlocallabs.gumroad.com`, `gumroad.com`; exclude `gumroad-analytics.com`).
- **Live Site Verification:** Production deployment `192e31c4-24ab-4562-bb73-ab56b877bcb1` (`4db67271`) and `/site-config.js` (`SHA-256: 15453E2566D21FBDB2EF51615E248AB23F731358ABF1A393BBEFB93144C9886E`) confirmed live; GA4 webview timed out (`OP_TIMEOUT` on `Loading...`), confirming normal desktop Chrome remains the required path to save and verify `_gl=` persistence.
- **Live Hop 2 `_gl` Technical Confirmation (`12:05 CST`):** Clicking `"I want this!"` on `https://apexlocallabs.gumroad.com/l/cutflow-pro` navigated to `https://gumroad.com/checkout?product=txxkel&quantity=1&_gl=1*...*_ga*...*_ga_6LJN6D94N6*...` — confirming Gumroad's own container (`G-6LJN6D94N6`) appends `_gl` on Hop 2, while `_ga_WQDDD9FCFY*` is absent because `GetApexLocal` (`16323207084`) domain rules are not yet saved in GA4 Admin. No authenticated desktop Chrome control channel is attached; status remains **BLOCKED**.
