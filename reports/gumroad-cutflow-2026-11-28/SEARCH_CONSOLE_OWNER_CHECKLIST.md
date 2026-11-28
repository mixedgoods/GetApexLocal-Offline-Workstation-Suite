# Google Search Console — Owner Manual Verification Checklist

**Target Property:** `sc-domain:getapexlocal.com`  
**Status:** **BLOCKED** (isolated webview redirected to `KBLimit` property; no authenticated desktop Chrome channel attached)  
**Important Guardrail:** Verify the property selector explicitly reads **`sc-domain:getapexlocal.com`** (or `https://getapexlocal.com/`). Do **not** record or mix data from the `KBLimit` property.

---

## Owner Verification Steps (Normal Desktop Chrome)

1. Open [Google Search Console](https://search.google.com/search-console) in your normal signed-in desktop browser.
2. Select property **`sc-domain:getapexlocal.com`** from the top-left property switcher.
3. **Sitemaps (`Indexing -> Sitemaps`):**
   - Confirm `https://getapexlocal.com/sitemap.xml` is listed with status **Success** (do not submit duplicate sitemaps or remove existing sitemaps).
   - Verify submitted URL count matches the live sitemap (`92` URLs; `0` broken targets verified live).
4. **Indexing Coverage (`Indexing -> Pages`):**
   - Record **Indexed** vs. **Not indexed** page counts.
   - Classify intentional exclusions separately (e.g., `/404`, legacy 301 redirects such as `/pseo/*` -> `/compare/*`, `/free-tools` -> `/free`, `www.` -> apex).
   - Confirm canonical selection aligns with extensionless `https://getapexlocal.com/...` URLs.
5. **URL Inspection (Spot-Check Key Commercial Routes):**
   - Inspect `https://getapexlocal.com/`
   - Inspect `https://getapexlocal.com/cutflow-pro`
   - Inspect `https://getapexlocal.com/clipbounty-studio`, `/palletprofit-pro`, `/showbuilder-pro`, `/datascrubber-pro`, `/agencypixel-hunter`, and `/partners`.
   - Do **not** click "Request Indexing" unless you intentionally choose to trigger recrawling.
6. **Crawl & Page Experience:**
   - Check **Settings -> Crawl stats** for any 5xx/404 spikes.
   - Review **Experience -> Core Web Vitals** (desktop & mobile) and **HTTPS** reports once sufficient field data accumulates.
7. **Evidence:**
   - Capture sanitized screenshots (no email/account PII) and update `Search Console` in `reports/gumroad-cutflow-2026-11-27/EXECUTION_REPORT.md` from `BLOCKED` to `PASS`.
