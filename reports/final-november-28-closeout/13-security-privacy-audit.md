# 13 — Security & Privacy Audit

- **Audited At:** `2026-11-28T12:37:03.581456-06:00`

## Live Security Headers (`https://getapexlocal.com/`)
- `X-Frame-Options`: `SAMEORIGIN`
- `X-Content-Type-Options`: `nosniff`
- `Referrer-Policy`: `strict-origin-when-cross-origin`
- `Permissions-Policy`: `camera=(), microphone=(), geolocation=()`
- `Content-Security-Policy`: `None` (scoped `frame-ancestors *` applied on `/embed/*`)
- `Strict-Transport-Security`: **`None` (ABSENT LIVE)**

## HSTS Assessment (NOT Deployed)
- **Recommended Safe Value:** `Strict-Transport-Security: max-age=31536000`
- **Include Subdomains / Preload:** `False` / `False`
- **Rationale:** Apex (getapexlocal.com) and www (www.getapexlocal.com) both have valid TLS 1.3 certificates. Omitting includeSubDomains and preload avoids accidental lockout of any future or delegated subdomains while enforcing HTTPS on the apex domain. Isolated candidate already tested in review/cutflow-hsts worktree; NOT deployed or merged.

## Sensitive Exposure Probes (Live)
| Probe Path | HTTP Status | Cache-Control |
|---|---:|---|
| `/.git/HEAD` | `404` | `no-store` |
| `/.env` | `404` | `no-store` |
| `/_headers` | `404` | `no-store` |
| `/_redirects` | `404` | `no-store` |
| `/_worker.js` | `404` | `no-store` |
| `/backup.zip` | `404` | `no-store` |
| `/wp-admin` | `404` | `no-store` |
| `/nonexistent-closeout-probe-404` | `404` | `no-store` |

## Public Source & Dependency Scan
- **Secret Pattern Hits (`docs/`):** `0`
- **Source Maps (`.map`):** `0`
- **`.env` Files in `docs/`:** `0`
- **Mixed Content (`http://` assets/scripts):** `0`
- **External Script Origins in HTML:** `{"cdn.tailwindcss.com": 65}` (Tailwind CDN on comparison pages; `site-config.js` dynamically loads `googletagmanager.com/gtag/js`)
- **Dependencies:** Static site in docs/ has zero runtime npm dependencies; no root package.json or node_modules.
