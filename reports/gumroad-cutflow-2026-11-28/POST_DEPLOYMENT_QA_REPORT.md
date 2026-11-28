# Post-Deployment Smoke Test & Production Comparison Report — November 28, 2026

**Deployment Date:** Saturday, November 28, 2026 (16:51:20–16:51:53 UTC / 10:51 CST)
**Cloudflare Project:** `getapexlocal` (Account ID `9840f253689c06964ded96c068445e05`)
**Branch / Environment:** `main` (`Production`)
**Published Directory:** `docs/` (`166` deployable files, `97` HTML files, `52,254,637` bytes)
**Source Commit:** `4db67271d2ca98a40499bb809361500fe83a766a`
**New Production Deployment ID:** `192e31c4-24ab-4562-bb73-ab56b877bcb1`
**Deployment Preview URL:** `https://192e31c4.getapexlocal.pages.dev`
**Live Custom Domain:** `https://getapexlocal.com`
**Previous Production Deployment (Rollback Reference):** `5285d90b-f778-4710-b3b7-2859d04adba7`
**Authorization:** Explicit owner approval obtained before executing `npx.cmd --yes wrangler@4.169.0 pages deploy docs --project-name=getapexlocal --branch=main` (exit code `0`).

---

## 1. 25-Item Immediate Post-Deployment Smoke Test

| # | Verification Item | Result | Evidence |
|---:|---|:---:|---|
| 1 | Homepage returns HTTP 200 | **PASS** | `https://getapexlocal.com/` → HTTP `200` (`62,840` B, `cf-cache-status: DYNAMIC`) |
| 2 | CutFlow Pro page returns HTTP 200 | **PASS** | `https://getapexlocal.com/cutflow-pro` → HTTP `200` (`27,640` B, `cf-cache-status: DYNAMIC`) |
| 3 | Product title correct | **PASS** | H1 `"CutFlow Pro"`, `<title>` `"CutFlow Pro (v1.0) — $49 One-Time Windows License \| Apex Local Labs"` |
| 4 | Price remains `$49` | **PASS** | Primary CTA `"Buy CutFlow Pro — $49 Once →"`, bundle `"Or Get All 6 Tools ($179)"` |
| 5 | Product images load | **PASS** | Homepage `7/7` images loaded, `/cutflow-pro` `1/1` (`cutflow-ui.webp`, `77,612` B, exact SHA-256 match) |
| 6 | No broken local assets | **PASS** | `0` broken images/CSS/JS across desktop & mobile; `unified.css` (`19,194` B) exact SHA-256 match |
| 7 | No horizontal overflow | **PASS** | Desktop `1440×900`: `1424.8px <= 1440px`; Mobile `390×844`: `375.2px <= 390px` |
| 8 | No console errors | **PASS** | `0` console errors on homepage, desktop `/cutflow-pro`, and mobile `/cutflow-pro` |
| 9 | Canonical URL correct | **PASS** | `https://getapexlocal.com/` and `https://getapexlocal.com/cutflow-pro` |
| 10 | Robots directives correct | **PASS** | `index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1` |
| 11 | `/site-config.js` returns HTTP 200 | **PASS** | `https://getapexlocal.com/site-config.js` → HTTP `200` (`16,880` B) |
| 12 | Deployed file contains new implementation | **PASS** | Exact SHA-256 match (`15453E2566D21FBDB2EF51615E248AB23F731358ABF1A393BBEFB93144C9886E`): `buildEcommercePayload`, `view_item`, `begin_checkout`, `txxkel`, `nvaeer` all present |
| 13 | Correct GA4 measurement ID | **PASS** | `G-WQDDD9FCFY` |
| 14 | Single Google tag | **PASS** | `0` inline `gtag.js` tags in HTML; single `googletagmanager.com/gtag/js?id=G-WQDDD9FCFY` loader (HTTP `200`) |
| 15 | `page_view` request observed | **PASS** | `google-analytics.com/g/collect` `en=page_view` returned HTTP `204` |
| 16 | `view_item` request observed | **PASS** | `google-analytics.com/g/collect` ecommerce hit (`cu=USD`, `_s=2`) returned HTTP `204` on `/cutflow-pro` load |
| 17 | `begin_checkout` request observed | **PASS** | `google-analytics.com/g/collect` ecommerce hit (`cu=USD`, `_s=3`) returned HTTP `204` on CTA click |
| 18 | Ecommerce parameters correct where exposed | **PASS** | `cu=USD` observed on live `g/collect`; exact `txxkel` / `CutFlow Pro` / `49` / `USD` / `1` verified deterministically by `scripts/test_analytics.js` (`15/15`) against identical SHA-256 `site-config.js` |
| 19 | Checkout CTA opens correct Gumroad product | **PASS** | `"Buy CutFlow Pro — $49 Once →"` opened `https://apexlocallabs.gumroad.com/l/cutflow-pro` |
| 20 | Gumroad checkout renders correct product and price | **PASS** | `"I want this!"` opened `https://gumroad.com/checkout?product=txxkel&quantity=1&_gl=...` showing `"CutFlow Pro (Desktop Edition)"` at `US$49` |
| 21 | Cart emptied after testing | **PASS** | Clicked `"Remove"`, verified `"You haven't added anything...yet!"` (`0` items) |
| 22 | No purchase submitted | **PASS** | Zero payments or synthetic purchases submitted |
| 23 | Security headers remain present | **PASS** | `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy: camera=(), microphone=(), geolocation=()`, `X-Frame-Options: SAMEORIGIN` |
| 24 | Cache-control behavior verified | **PASS** | HTML `public, max-age=0, must-revalidate`; media `public, max-age=31536000, immutable`; Pages preview `/site-config.js` `public, max-age=300` (custom zone edge Browser Cache TTL `public, max-age=14400`, fresh `16,880`-byte file delivered immediately via `cf-cache-status: EXPIRED`) |
| 25 | Mobile presentation (`390×844`) intact | **PASS** | `0` horizontal overflow, `1/1` image loaded, `0` console errors, `Menu ☰` `aria-expanded` toggles cleanly |

---

## 2. Before-vs-After Production Comparison

| Endpoint / Check | Before Deployment (`5285d90b`) | After Deployment (`192e31c4`) | Status |
|---|---|---|---|
| `https://getapexlocal.com/` | `152,458` B, inline `gtag` (`1`), no `/site-config.js` | `62,840` B, `0` inline `gtag`, loads `/site-config.js`, new overhaul homepage | **EXPECTED IMPROVEMENT** |
| `https://getapexlocal.com/cutflow-pro` | `54,269` B, inline `gtag` (`1`), no `/site-config.js` | `27,640` B, `0` inline `gtag`, loads `/site-config.js`, CutFlow Pro v1.0 `$49` | **EXPECTED IMPROVEMENT** |
| `https://getapexlocal.com/site-config.js` | `23,699` B, old config (no `buildEcommercePayload`, `view_item`, `txxkel`) | `16,880` B, exact SHA-256 match to `docs/site-config.js` (`buildEcommercePayload`, `view_item`, `begin_checkout`, `txxkel`, `nvaeer`) | **EXACT MATCH** |
| `https://getapexlocal.com/robots.txt` | `479` B | `477` B (exact SHA-256 match to `docs/robots.txt`) | **EXACT MATCH** |
| `https://getapexlocal.com/sitemap.xml` | `17,956` B | `18,076` B (exact SHA-256 match to `docs/sitemap.xml`, `92` URLs) | **EXACT MATCH** |
| `301` `/free-tools` → `/free` | Redirect configured | Live `HTTP 301` → `https://getapexlocal.com/free` | **PASS** |
| `301` `/agencypixel-hunter-pro` → `/agencypixel-hunter` | Redirect configured | Live `HTTP 301` → `https://getapexlocal.com/agencypixel-hunter` | **PASS** |
| `302` `/cutflow` → Gumroad | Redirect configured | Live `HTTP 302` → `https://apexlocallabs.gumroad.com/l/cutflow-pro` | **PASS** |
| Security Headers | Present | All 4 headers preserved on every endpoint | **PASS** |

---

## 3. Rollback Readiness & Procedure (Do Not Execute Without Explicit Owner Approval)

- **Rollback Reference Deployment ID:** `5285d90b-f778-4710-b3b7-2859d04adba7` (`Production`, branch `main`, commit `5030518`, `https://5285d90b.getapexlocal.pages.dev`).
- **Wrangler CLI Capability Verified (`wrangler@4.169.0 pages deployment --help`):**
  - `wrangler pages deployment` supports `list`, `create`, `tail`, and `delete` (there is no direct `rollback` subcommand in Wrangler `4.169.0`).
- **Supported Rollback Procedure (Only If Serious Production Regression Occurs and Owner Explicitly Approves):**
  1. Open Cloudflare Dashboard → **Workers & Pages** → **getapexlocal** → **Deployments**.
  2. Locate previous Production deployment `5285d90b-f778-4710-b3b7-2859d04adba7` (`5030518`).
  3. Open the deployment menu (`...`) and select **Rollback to this deployment**.
  4. Verify `https://getapexlocal.com/` and `https://getapexlocal.com/cutflow-pro` return HTTP `200`.
- **Current Rollback Need:** **NONE** — All 25 post-deployment checks passed with zero regressions.

---

## 4. Captured Evidence Files

- Before-deployment snapshots: `reports/gumroad-cutflow-2026-11-28/production-before-deployment/` (`baseline-summary.json`, `homepage.html`, `cutflow-pro.html`, `site-config.js`, `robots.txt`, `sitemap.xml`)
- After-deployment snapshots & screenshots: `reports/gumroad-cutflow-2026-11-28/production-after-deployment/`
  - `after-deployment-summary.json`
  - `homepage.html`, `cutflow-pro.html`, `site-config.js`, `robots.txt`, `sitemap.xml`
  - `01-post-deploy-homepage-desktop.png` (`1440×900`)
  - `02-post-deploy-cutflow-desktop.png` (`1440×900`)
  - `03-post-deploy-cutflow-mobile.png` (`390×844`)
