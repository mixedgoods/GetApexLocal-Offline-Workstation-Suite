# Final Owner Action Checklist — Apex Local Labs (November 28, 2026)

This is the single centralized master index of genuinely outstanding owner-only actions. Completed repository, testing, and read-only verification tasks are excluded so you do not redo finished work.

---

## 1. GA4 Cross-Domain Configuration (Save Domain Rules)
- **System / Property:** Google Analytics 4 — Property `GetApexLocal` (`p563870384`), Web Stream `16323207084`, Measurement ID `G-WQDDD9FCFY`
- **Already Complete:** Single `gtag.js` loader, 6-product + bundle ecommerce payload logic (`17/17` tests PASS), consent/opt-out protections, and detailed step-by-step handoff (`reports/gumroad-cutflow-2026-11-27/GA4_CROSS_DOMAIN_OWNER_ACTION.md`).
- **What Remains:** Save the 3 customer-facing cross-domain hostnames in GA4 Admin (`Configure tag settings -> Configure your domains`).
- **Exact Owner Action:** In normal signed-in desktop Chrome, add **Match type: Contains** for `getapexlocal.com`, `apexlocallabs.gumroad.com`, and `gumroad.com` (do **NOT** add `gumroad-analytics.com`), then click **Save** and reload to verify persistence.
- **Risk If Done Incorrectly:** Adding `gumroad-analytics.com` or mistyping hostnames can break linker decoration or cause self-referral session splits across checkout.
- **Deployment Timing:** Can be completed independently before or after production deployment (recommended now; ~2 minutes).

## 2. GA4 Cross-Domain Functional `_gl` Verification
- **System / Page:** `https://getapexlocal.com/cutflow-pro` -> `https://apexlocallabs.gumroad.com/l/cutflow-pro` -> `https://gumroad.com/checkout?product=txxkel&quantity=1`
- **Already Complete:** Hop 2 live observation confirmed Gumroad's own container appends `_gl`, while `_ga_WQDDD9FCFY*` is absent pending Action #1.
- **What Remains:** After Action #1 propagates (~1–2 minutes), click the CutFlow Pro CTA in normal desktop Chrome and confirm `?_gl=` (including `_ga_WQDDD9FCFY`) is appended on Hop 1 and preserved on Hop 2, then remove the item from cart without purchasing.
- **Risk If Done Incorrectly:** Submitting a test payment would pollute Gumroad sales/GA4 revenue — do **not** submit payment.
- **Deployment Timing:** After Action #1; can occur before or after production deployment.

## 3. Google Search Console Verification (`sc-domain:getapexlocal.com`)
- **System / Property:** Google Search Console — **`sc-domain:getapexlocal.com`** ONLY (never use `KBLimit` property data)
- **Already Complete:** Technical SEO verified (`92/92` live sitemap URLs HTTP `200`, `83/83` valid JSON-LD, valid `robots.txt`); owner checklist at `reports/gumroad-cutflow-2026-11-28/SEARCH_CONSOLE_OWNER_CHECKLIST.md`.
- **What Remains:** Sign in via normal desktop Chrome, select `sc-domain:getapexlocal.com`, confirm `https://getapexlocal.com/sitemap.xml` shows Success (`92` URLs), record Indexed vs. Not Indexed counts, and spot-check key commercial URLs.
- **Risk If Done Incorrectly:** Recording data from the wrong property (`KBLimit`) would corrupt indexing records; avoid unnecessary duplicate sitemap submissions.
- **Deployment Timing:** Can wait until after deployment or be done anytime.

## 4. Production Deployment Approval (Current Release Candidate)
- **System / Project:** Cloudflare Pages project `getapexlocal` (Account `9840f253689c06964ded96c068445e05`, publishing `docs/`)
- **Already Complete:** All local tests pass (`17/17` analytics, `16/16` finance, `8/8` JS syntax, `0` broken local assets, `39/39` valid Affiliate ZIP). Full manifest at `reports/final-november-28-closeout/FINAL_NEXT_RELEASE_MANIFEST.md` and checklist at `PRODUCTION_RELEASE_VERIFICATION_CHECKLIST.md`.
- **What Remains:** Explicit owner approval to publish the 3 post-deployment `docs/` updates (`docs/site-config.js` with all 7 Gumroad IDs, `docs/compare/index.html` skip-link, and rebuilt `docs/assets/media/Apex_Local_Labs_Affiliate_Media_Kit.zip`), followed by purging Cloudflare cache for `/assets/media/Apex_Local_Labs_Affiliate_Media_Kit.zip`.
- **Risk If Done Incorrectly:** Failing to purge the `immutable` cache for the ZIP URL will cause returning visitors/edge POPs to continue receiving the old pre-cleanup ZIP.
- **Deployment Timing:** Required to publish the ready candidate; current live `192e31c4` remains stable until approved.

## 5. GitHub Backup Push Authorization
- **System / Repository:** Git remote `origin` (`https://github.com/mixedgoods/GetApexLocal-Offline-Workstation-Suite.git`), branch `overhaul/2026-11-27-complete-repair`
- **Already Complete:** Branch audited (`0` behind / ahead of `origin/main`), `0` suspicious filenames, `0` secret hits, largest file ~19.6 MB (under GitHub limits). Push is technically ready and was **not** executed.
- **Exact Owner Action:** Authorize or run `git push -u origin overhaul/2026-11-27-complete-repair` (and decide later when/how to merge into `main`).
- **Risk If Done Incorrectly:** Force-pushing or merging directly to `main` without review could overwrite remote history; standard feature-branch push (`-u origin overhaul/2026-11-27-complete-repair`) is non-destructive.
- **Deployment Timing:** Recommended before or alongside deployment for off-machine backup.

## 6. Comparison Page Legacy Whop CTA Migration (60 Pages / 300 Links)
- **System / Files:** 60 programmatic comparison pages under `docs/compare/*.html` (complete inventory in `COMPARE_CTA_MIGRATION_AUDIT.md`)
- **Already Complete:** All `65` files in `docs/compare/` inventoried and classified: `300` legacy `https://apex-local-labs.whop.site` links across `60` pages are `100%` unambiguous `OWN_PRODUCT_CTA` mappings to the 6 verified Gumroad products; `225` competitor external links are cleanly separated and must remain untouched.
- **Exact Owner Action:** Approve migrating those `300` own-product Whop CTAs to their mapped Gumroad URLs (and simultaneously adding `<a class="skip-link" href="#main-content">` to the 64 individual comparison pages so accessibility and checkout tracking are fixed in one clean pass).
- **Risk If Done Incorrectly:** Leaving Whop links live routes comparison-page buyers to the legacy Whop storefront and bypasses Gumroad checkout and `site-config.js` `begin_checkout` tracking.
- **Deployment Timing:** Can wait until a dedicated follow-up release after the current 3-file release candidate, or be approved first.

## 7. HSTS Header Rollout (`Strict-Transport-Security`)
- **System / Edge Config:** `docs/_headers` and `docs/_worker.js` (isolated candidate already built and tested `15/15 PASS` in worktree `C:\Users\Shawn\.gemini\antigravity\scratch\getapexlocal-overhaul-review-hsts` on branch `review/cutflow-hsts`)
- **Already Complete:** Verified `getapexlocal.com` and `www.getapexlocal.com` both serve valid TLS 1.3 certs; safe header value `Strict-Transport-Security: max-age=31536000` (without `includeSubDomains` or `preload`) tested in isolated worktree.
- **Exact Owner Action:** Review `review/cutflow-hsts` and decide whether to merge and deploy HSTS in the next authorized release.
- **Risk If Done Incorrectly:** Adding `includeSubDomains` or `preload` prematurely could lock out future non-HTTPS subdomains; the prepared candidate intentionally omits both.
- **Deployment Timing:** Can wait until after the current release or be merged prior to deployment.

## 8. Gumroad Support Escalation (Unsent Draft)
- **System / File:** `reports/gumroad-cutflow-2026-11-27/GUMROAD_ANALYTICS_SUPPORT_DRAFT.md` (currently **UNSENT**)
- **Already Complete:** Sanitized draft with live reproduction evidence confirming Gumroad native GA4 emits `page_view` only (`0` `view_item`, `0` `add_to_cart`) for `G-WQDDD9FCFY`.
- **Exact Owner Action:** Review the draft (optionally updating the Nov 27 baseline figures to the Nov 28 snapshot noted at the bottom) and decide whether to submit it to Gumroad Support.
- **Risk If Done Incorrectly:** Do not add custom GA4 snippets to Gumroad to work around this, as that risks duplicating `page_view` or `purchase` events.
- **Deployment Timing:** Can wait until after deployment.

## 9. First Legitimate Sale Purchase-Event Verification
- **System / Checklist:** Gumroad Sales + GA4 `G-WQDDD9FCFY` (`reports/gumroad-cutflow-2026-11-27/FIRST_SALE_MONITORING_CHECKLIST.md`)
- **Already Complete:** Native Gumroad GA4 purchase instrumentation verified configured (`0` custom snippets, `0` duplicate loaders); monitoring record kept truthfully blank (`0` sales, `$0.00` revenue).
- **Exact Owner Action:** After the first genuine customer order occurs, complete the 12-step verification record in `FIRST_SALE_MONITORING_CHECKLIST.md` and save a redacted screenshot.
- **Risk If Done Incorrectly:** Never run self-purchases or synthetic `purchase` events.
- **Deployment Timing:** Post-launch ongoing monitoring.

## 10. Optional Editorial Review: CutFlow Pro Installer vs. ZIP Size Copy
- **System / Pages:** `docs/cutflow-pro.html` (`1.17 MB` installer `CutFlow-Pro-Setup-1.0.0-x64.exe`) vs. Gumroad public listing (`4.3 MB` ZIP archive)
- **Already Complete:** Both numbers verified accurate (the `1.17 MB` EXE is inside the `4.3 MB` Gumroad ZIP).
- **Exact Owner Action:** Optionally clarify on `docs/cutflow-pro.html` that the download is a `4.3 MB` ZIP containing the `1.17 MB` Windows installer so buyers see exact parity with Gumroad.
- **Deployment Timing:** Optional post-deployment polish.
