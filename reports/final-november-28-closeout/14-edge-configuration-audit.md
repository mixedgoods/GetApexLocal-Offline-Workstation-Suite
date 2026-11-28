# 14 — HSTS, Cloudflare & Edge Configuration Review

- **Audited At:** `2026-11-28T12:37:03.581456-06:00`
- **Publishing Directory:** `docs/`
- **Config Files Verified:** `docs/_headers` (`1347` B), `docs/_redirects` (`1064` B), `docs/_worker.js` (`5459` B)

## Live Redirect Verification
| Check | URL | HTTP | Location |
|---|---|---:|---|
| `www_to_apex` | `https://www.getapexlocal.com/` | `301` | `https://getapexlocal.com/` |
| `www_path_to_apex` | `https://www.getapexlocal.com/cutflow-pro?ref=test` | `301` | `https://getapexlocal.com/cutflow-pro?ref=test` |
| `http_to_https` | `http://getapexlocal.com/` | `301` | `https://getapexlocal.com/` |
| `free_tools_301` | `https://getapexlocal.com/free-tools` | `301` | `https://getapexlocal.com/free` |
| `pseo_301` | `https://getapexlocal.com/pseo/cutflow-pro-vs-descript` | `301` | `https://getapexlocal.com/compare/cutflow-pro-vs-descript` |
| `vanity_cutflow_302` | `https://getapexlocal.com/cutflow` | `302` | `https://apexlocallabs.gumroad.com/l/cutflow-pro` |
| `vanity_bundle_302` | `https://getapexlocal.com/bundle` | `302` | `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` |

## Caching Policy Note
- `/assets/media/*` uses `public, max-age=31536000, immutable`. Note: when updating `Apex_Local_Labs_Affiliate_Media_Kit.zip` in a future authorized deploy, Cloudflare's cache for that URL should be purged (or the filename versioned) because of `immutable`.
- HTML routes serve `public, max-age=0, must-revalidate`.
- No Cloudflare configuration or deployment changes were performed.
