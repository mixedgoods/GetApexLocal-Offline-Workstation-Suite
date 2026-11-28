# 01 — Production Identity & Source Parity Audit

- **Verified At:** `2026-11-28T12:37:03.581456-06:00`
- **Live Domain:** `https://getapexlocal.com` (`TLS TLSv1.3`, Issuer `Google Trust Services`, Valid Through `Feb  5 18:16:38 2027 GMT`)
- **www Subdomain:** `https://www.getapexlocal.com` (`TLS TLSv1.3`, `HTTP 301` -> `https://getapexlocal.com/`)
- **HTTP -> HTTPS:** `http://getapexlocal.com/` -> `HTTP 301` -> `https://getapexlocal.com/`
- **Pages Origin Snapshot (`192e31c4.getapexlocal.pages.dev`):** `HTTP 200`, `61568` bytes, SHA-256 `62f7f74e4c8cf349590c9e633ab5d11745dc3e53f7797172eb6152a869b2de71` — **EXACT BYTE-FOR-BYTE MATCH** with local `docs/index.html` (`61,568` bytes).

## Key Finding: Cloudflare Custom-Domain HTML Proxy Transform
Live custom domain getapexlocal.com HTML responses include Cloudflare proxy email obfuscation (__cf_email__ / email-decode.min.js) and Cloudflare Web Analytics beacon (cloudflareinsights), causing byte-length/SHA-256 deltas vs raw docs/*.html. Direct origin snapshot https://192e31c4.getapexlocal.pages.dev/ matches docs/index.html byte-for-byte (61,568 bytes, SHA-256 62f7f74e4c8cf349590c9e633ab5d11745dc3e53f7797172eb6152a869b2de71).

## True Post-Deployment Source Differences (`docs/` Ahead of Live `192e31c4`)
1. `docs/site-config.js` — Local has all 7 verified Gumroad `gumroadId` fields (`17,013` bytes, SHA-256 `745708ec...`); live serves pre-update `16,880` bytes (`15453e25...`).
2. `docs/compare/index.html` — Local has the `<a class="skip-link" href="#main-content">` and `id="main-content"` accessibility fix; live does not yet include it.
3. `docs/assets/media/Apex_Local_Labs_Affiliate_Media_Kit.zip` — Local has the rebuilt Gumroad-only ZIP (`19,610,284` bytes, SHA-256 `c15a6d09...`); live still serves the old ZIP (`19,609,838` bytes, SHA-256 `229baf1e...`).

## Parity Comparison Table
| Local File | Live URL | HTTP | Local Bytes | Live Bytes | Status | Expected Delta? | Live Missing Local Update? |
|---|---|---:|---:|---:|---|---|---|
| `docs/index.html` | `https://getapexlocal.com/` | `200` | `61568` | `62840` | **DIFFERENT** | `False` | `False` |
| `docs/site-config.js` | `https://getapexlocal.com/site-config.js` | `200` | `17013` | `16880` | **DIFFERENT** | `True` | `True` |
| `docs/sitemap.xml` | `https://getapexlocal.com/sitemap.xml` | `200` | `18076` | `18076` | **MATCH** | `False` | `False` |
| `docs/robots.txt` | `https://getapexlocal.com/robots.txt` | `200` | `477` | `477` | **MATCH** | `False` | `False` |
| `docs/assets/unified.css` | `https://getapexlocal.com/assets/unified.css` | `200` | `19194` | `19194` | **MATCH** | `False` | `False` |
| `docs/cutflow-pro.html` | `https://getapexlocal.com/cutflow-pro` | `200` | `26603` | `27640` | **DIFFERENT** | `False` | `False` |
| `docs/clipbounty-studio.html` | `https://getapexlocal.com/clipbounty-studio` | `200` | `26360` | `27397` | **DIFFERENT** | `False` | `False` |
| `docs/palletprofit-pro.html` | `https://getapexlocal.com/palletprofit-pro` | `200` | `26912` | `27949` | **DIFFERENT** | `False` | `False` |
| `docs/showbuilder-pro.html` | `https://getapexlocal.com/showbuilder-pro` | `200` | `27197` | `28234` | **DIFFERENT** | `False` | `False` |
| `docs/datascrubber-pro.html` | `https://getapexlocal.com/datascrubber-pro` | `200` | `27019` | `28056` | **DIFFERENT** | `False` | `False` |
| `docs/agencypixel-hunter.html` | `https://getapexlocal.com/agencypixel-hunter` | `200` | `27935` | `28972` | **DIFFERENT** | `False` | `False` |
| `docs/partners.html` | `https://getapexlocal.com/partners` | `200` | `10212` | `10832` | **DIFFERENT** | `False` | `False` |
| `docs/compare/index.html` | `https://getapexlocal.com/compare/` | `200` | `103026` | `103305` | **DIFFERENT** | `True` | `True` |
| `docs/compare/cutflow-pro-vs-descript.html` | `https://getapexlocal.com/compare/cutflow-pro-vs-descript` | `200` | `21956` | `22323` | **DIFFERENT** | `False` | `False` |
| `docs/assets/media/Apex_Local_Labs_Affiliate_Media_Kit.zip` | `https://getapexlocal.com/assets/media/Apex_Local_Labs_Affiliate_Media_Kit.zip` | `200` | `19610284` | `19609838` | **DIFFERENT** | `True` | `True` |
| `docs/_headers` | `https://getapexlocal.com/_headers` | `404` | `1347` | `0` | **NOT_COMPARABLE** | `False` | `False` |
| `docs/_redirects` | `https://getapexlocal.com/_redirects` | `404` | `1064` | `0` | **NOT_COMPARABLE** | `False` | `False` |
| `docs/_worker.js` | `https://getapexlocal.com/_worker.js` | `404` | `5459` | `0` | **NOT_COMPARABLE** | `False` | `False` |

> **Deployment Boundary:** No production deployment was performed. Live deployment `192e31c4-24ab-4562-bb73-ab56b877bcb1` and rollback `5285d90b-f778-4710-b3b7-2859d04adba7` remain untouched.
