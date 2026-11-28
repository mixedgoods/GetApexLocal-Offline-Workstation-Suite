# Production Release Verification Checklist — GetApexLocal.com

**Publishing Directory:** `docs/`  
**Cloudflare Project:** `getapexlocal` (Account `9840f253689c06964ded96c068445e05`, Production Branch `main`)  
**Current Active Production Deployment (Pre-Deploy):** `192e31c4-24ab-4562-bb73-ab56b877bcb1` (`https://192e31c4.getapexlocal.pages.dev`)  
**Preserved Rollback Deployment:** `5285d90b-f778-4710-b3b7-2859d04adba7`  
**Candidate Branch:** `overhaul/2026-11-27-complete-repair`

> **Authorization Gate:** Do **not** deploy to Cloudflare Pages or push to GitHub until explicit owner authorization is granted.

---

## PRE-DEPLOY VERIFICATION GATE

- [ ] **Correct Branch & Commit:** Verify `git branch --show-current` is `overhaul/2026-11-27-complete-repair` and `HEAD` matches the approved candidate commit in `FINAL_NEXT_RELEASE_MANIFEST.json`.
- [ ] **Clean Staged Diff:** Run `git status --short` and `git diff --check` (0 errors, no unintended or untracked junk files).
- [ ] **No Secrets / PII:** Confirm 0 secret-pattern hits, 0 `.env` files, 0 `.map` files, and 0 credentials/cookies in `docs/`.
- [ ] **Analytics Regression Suite:** Run `node scripts/test_analytics.js` -> Expected `17/17 PASS` (exit `0`).
- [ ] **Finance Regression Suite:** Run `node scripts/test_finance.js` -> Expected `16/16 PASS` (exit `0`).
- [ ] **JavaScript Syntax Validation:** Run `node --check` on all 8 JS files (`docs/**/*.js`, `scripts/test_*.js`) -> Expected `8/8 OK` (exit `0`).
- [ ] **Sitemap & Structured Data:** Confirm `docs/sitemap.xml` is valid XML (`92` unique URLs) and all `83/83` JSON-LD blocks parse cleanly with `0` fabricated ratings.
- [ ] **Asset & Internal Link Integrity:** Confirm `0` missing local assets and `0` case-sensitivity mismatches across all `97` HTML files in `docs/`.
- [ ] **Gumroad Product Mappings (`docs/site-config.js`):** Verify all 7 Gumroad IDs & prices:
  - `bundle` -> `nvaeer` (`$179`, `https://apexlocallabs.gumroad.com/l/apex-pro-bundle`)
  - `cutflow` -> `txxkel` (`$49`, `https://apexlocallabs.gumroad.com/l/cutflow-pro`)
  - `clipbounty` -> `mvotk` (`$49`, `https://apexlocallabs.gumroad.com/l/clipbounty-studio`)
  - `palletprofit` -> `qmmcoba` (`$39`, `https://apexlocallabs.gumroad.com/l/palletprofit-pro`)
  - `showbuilder` -> `qlony` (`$49`, `https://apexlocallabs.gumroad.com/l/showbuilder-pro`)
  - `datascrubber` -> `usbok` (`$39`, `https://apexlocallabs.gumroad.com/l/datascrubber-pro`)
  - `agencypixel` -> `lukbvy` (`$59`, `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro`)
- [ ] **Affiliate Media Kit ZIP:** Confirm `docs/assets/media/Apex_Local_Labs_Affiliate_Media_Kit.zip` is `19,610,284` bytes, SHA-256 `c15a6d09399c63a4fda89310e438f224312fcab026c7eb8c95a2ffa2641d2e2d`, `39/39` unique entries, `0` Whop references, `0` executables.
- [ ] **Comparison Links Classified:** Confirm `COMPARE_CTA_MIGRATION_AUDIT.md` is reviewed and owner has decided whether to deploy the current 3-file release first or include the 60-page Whop -> Gumroad CTA migration.
- [ ] **HSTS Decision:** Confirm whether to include `Strict-Transport-Security: max-age=31536000` (from isolated `review/cutflow-hsts` worktree) in this release or a subsequent release.
- [ ] **Rollback Available:** Confirm rollback deployment `5285d90b-f778-4710-b3b7-2859d04adba7` (and current `192e31c4-24ab-4562-bb73-ab56b877bcb1`) remain intact in Cloudflare Pages.

---

## POST-DEPLOY VERIFICATION GATE

- [ ] **Record New Deployment ID:** Record the new Cloudflare Pages deployment ID and timestamp.
- [ ] **Cache Purge for Immutable Media Asset:** Purge Cloudflare cache for `https://getapexlocal.com/assets/media/Apex_Local_Labs_Affiliate_Media_Kit.zip` (since `/assets/media/*` sets `Cache-Control: public, max-age=31536000, immutable`).
- [ ] **Homepage & TLS:** Confirm `https://getapexlocal.com/` returns `HTTP 200` over `TLS 1.3` with valid certificate.
- [ ] **Canonical Redirects:**
  - `https://www.getapexlocal.com/` -> `HTTP 301` -> `https://getapexlocal.com/`
  - `http://getapexlocal.com/` -> `HTTP 301` -> `https://getapexlocal.com/`
  - `https://getapexlocal.com/free-tools` -> `HTTP 301` -> `https://getapexlocal.com/free`
  - `https://getapexlocal.com/pseo/cutflow-pro-vs-descript` -> `HTTP 301` -> `https://getapexlocal.com/compare/cutflow-pro-vs-descript`
- [ ] **Updated `site-config.js` Live:** Confirm `https://getapexlocal.com/site-config.js` returns `HTTP 200`, `17,013` bytes, SHA-256 `745708ecdc10f8d4ffbbf247869027b97eecc16953edbd6ee3a27cafd65c2a94`.
- [ ] **Updated Affiliate Media Kit ZIP Live:** Confirm `https://getapexlocal.com/assets/media/Apex_Local_Labs_Affiliate_Media_Kit.zip` returns `HTTP 200`, `19,610,284` bytes, SHA-256 `c15a6d09399c63a4fda89310e438f224312fcab026c7eb8c95a2ffa2641d2e2d`.
- [ ] **Updated Comparison Index Live:** Confirm `https://getapexlocal.com/compare/` returns `HTTP 200` and Tab-focuses `<a class="skip-link" href="#main-content">Skip to main content</a>`.
- [ ] **Product & Bundle Pages:** Confirm `HTTP 200` on `/cutflow-pro`, `/clipbounty-studio`, `/palletprofit-pro`, `/showbuilder-pro`, `/datascrubber-pro`, `/agencypixel-hunter`, `/partners`, and `/#toolkit`.
- [ ] **All 7 Gumroad Destinations:** Confirm all 7 Gumroad checkout URLs resolve `HTTP 200` with matching product names and prices (`$39`–`$59`, `$179` bundle).
- [ ] **SEO Files:** Confirm `https://getapexlocal.com/sitemap.xml` (`92/92` URLs `HTTP 200`), `https://getapexlocal.com/robots.txt` (`HTTP 200`), canonicals, and JSON-LD intact.
- [ ] **GA4 First-Party Tracking:** Verify single `gtag/js?id=G-WQDDD9FCFY` loader, `page_view`, `view_item` on product pages, `begin_checkout` on Gumroad CTA click, and consent opt-out (`ga-disable-G-WQDDD9FCFY`). Do **not** emit synthetic `purchase` or `add_to_cart`.
- [ ] **Desktop (`1440x900`) & Mobile (`390x844`) Smoke Check:** Verify `0` console errors, `0` failed asset requests, `0` broken images, `0px` mobile horizontal overflow, and mobile menu open/close.
- [ ] **Security Headers & Sensitive Probes:** Confirm `X-Frame-Options: SAMEORIGIN`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy` (plus `Strict-Transport-Security` if HSTS was included), and `HTTP 404` / `no-store` on `/.git/HEAD`, `/.env`, `/_headers`, `/_redirects`, `/_worker.js`.
- [ ] **Rollback Readiness:** Confirm previous deployment `192e31c4-24ab-4562-bb73-ab56b877bcb1` is immediately selectable for one-click rollback in Cloudflare Pages if any regression appears.
