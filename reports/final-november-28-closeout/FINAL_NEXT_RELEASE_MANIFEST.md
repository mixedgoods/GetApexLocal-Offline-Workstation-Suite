# Final Next Release Manifest — GetApexLocal.com

- **Generated At:** `2026-11-28T12:41:47.797991-06:00`
- **Release Readiness:** **`READY FOR OWNER DEPLOYMENT APPROVAL`**
- **Deployment Restriction:** **NO PRODUCTION DEPLOYMENT PERFORMED. Publishing to Cloudflare Pages and pushing to GitHub both require explicit owner authorization.**

## Current Active Production Reference
- **Deployment ID:** `192e31c4-24ab-4562-bb73-ab56b877bcb1`
- **Pages URL:** `https://192e31c4.getapexlocal.pages.dev`
- **Production Domain:** `https://getapexlocal.com`
- **Verified Source Commit:** `4db67271d2ca98a40499bb809361500fe83a766a`
- **Preserved Rollback ID:** `5285d90b-f778-4710-b3b7-2859d04adba7`

## Release Candidate (`docs/` Delta Since Live `4db67271`)
- **Branch:** `overhaul/2026-11-27-complete-repair`
- **Publishing Directory:** `docs/`
- **Files Changed in `docs/`:** `0` new, `3` modified, `0` deleted

| File | Bytes | SHA-256 | Summary |
|---|---:|---|---|
| `docs/site-config.js` | `17,013` | `745708ecdc10f8d4ffbbf247869027b97eecc16953edbd6ee3a27cafd65c2a94` | Complete 7-product Gumroad ID mappings for GA4 ecommerce |
| `docs/compare/index.html` | `103,026` | `b8a5ea7005b3af50b31f89233ada131bf67714b12eeece048b704d649bd08586` | Skip-link + `#main-content` landmark |
| `docs/assets/media/Apex_Local_Labs_Affiliate_Media_Kit.zip` | `19,610,284` | `c15a6d09399c63a4fda89310e438f224312fcab026c7eb8c95a2ffa2641d2e2d` | Rebuilt Gumroad-only ZIP (`39/39` entries, `0` Whop refs; purge Cloudflare immutable cache on deploy) |

## Verification Summary
- Analytics Regression: **PASS (`17/17`)** | Finance Regression: **PASS (`16/16`)** | JS Syntax: **PASS (`8/8`)**
- Sitemap Live: **PASS (`92/92` HTTP 200)** | JSON-LD: **PASS (`83/83` valid)** | Gumroad Public Catalog: **PASS (`7/7` HTTP 200)**
- Local Assets & Links: **PASS (`0` missing)** | Secret Scan: **PASS (`0` hits)** | Live Browser QA (Desktop & Mobile): **PASS (`0` console errors, `0` broken assets, `0px` overflow)**

## Separate Owner Decisions (Not Bundled in This Candidate)
- **60 Comparison Pages (`300` Legacy Whop CTAs + `64` Missing Skip Links):** Fully audited in `COMPARE_CTA_MIGRATION_AUDIT.md`; awaiting owner approval.
- **HSTS Header (`max-age=31536000`):** Isolated and tested (`15/15 PASS`) in `review/cutflow-hsts` worktree; awaiting owner merge/deploy approval.

## External Account Blockers (Independent of This Static Release)
- GA4 Admin cross-domain rule save (`G-WQDDD9FCFY` / `16323207084`) & `_gl` verification.
- Google Search Console (`sc-domain:getapexlocal.com`) indexing verification.
- First legitimate Gumroad sale (`PENDING LEGITIMATE SALE`).
