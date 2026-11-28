# 15 — Performance & Browser Quality Audit

- **Audited At:** `2026-11-28T12:41:47.797991-06:00`
- **Overall Status:** **PARTIAL (Live desktop & mobile browser QA PASS across all tested routes with 0 console errors, 0 broken assets, 0 horizontal overflow; Lighthouse CLI lab metrics NOT TESTED because CLI is not installed)**
- **Lighthouse CLI:** **NOT INSTALLED** (`NOT TESTED` — zero fabricated LCP/CLS/INP or Lighthouse scores).

## Live Browser QA Results (Desktop `1440x900` & Mobile `390x844`)
| Route | Viewport | HTTP | Console Errors | Broken Assets | Images | Notes |
|---|---|---:|---:|---:|---|---|
| `https://getapexlocal.com/` | `1440x900` | `200` | `0` | `0` | 7/7 visible | Skip-link Tab focus PASS |
| `https://getapexlocal.com/cutflow-pro` | `1440x900` | `200` | `0` | `0` | 1/1 visible | OK |
| `https://getapexlocal.com/palletprofit-pro` | `1440x900` | `200` | `0` | `0` | 1/1 visible | OK |
| `https://getapexlocal.com/partners` | `1440x900` | `200` | `0` | `0` | 0 img tags | OK |
| `https://getapexlocal.com/compare/` | `1440x900` | `200` | `0` | `0` | 1/1 visible | OK |
| `https://getapexlocal.com/compare/cutflow-pro-vs-descript` | `1440x900` | `200` | `0` | `0` | 0 img tags | OK |
| `https://getapexlocal.com/` | `390x844` | `200` | `0` | `0` | 7/7 visible | 0px overflow, Mobile menu toggle PASS |
| `https://getapexlocal.com/cutflow-pro` | `390x844` | `200` | `0` | `0` | 1/1 visible | 0px overflow, Mobile menu toggle PASS |

## Verified Key Asset Sizes & Cache Headers
- `/assets/unified.css`: `19,194` bytes (`public, max-age=14400`)
- `/site-config.js`: `16,880` bytes live (`17,013` bytes local candidate) (`public, max-age=14400`)
- `/assets/media/cutflow-ui.webp`: `77,612` bytes (`public, max-age=31536000, immutable`)
- `/assets/media/cutflow-ui-demo.mp4`: `200,599` bytes (`public, max-age=31536000, immutable`)
