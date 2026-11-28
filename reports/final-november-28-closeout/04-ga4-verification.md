# 04 — GA4 Implementation & Cross-Domain Verification

- **Measurement ID:** `G-WQDDD9FCFY` | **Property:** `p563870384` | **Stream ID:** `16323207084`
- **Target Cross-Domain Hostnames:** `getapexlocal.com`, `apexlocallabs.gumroad.com`, `gumroad.com` (exclude `gumroad-analytics.com`)
- **Local Code Implementation:** **PASS (single loader, 17/17 analytics regression tests pass, consent & ga-disable respected, zero fake add_to_cart/purchase)**

## Separated Cross-Domain Classification
| Check | Status |
|---|---|
| **A. GA4 Configuration Saved** | BLOCKED (requires owner login in normal desktop Chrome; isolated webview blocked by Google HTTP 401 / OP_TIMEOUT auth boundary) |
| **B. Linker Parameter (`_gl`) Generated** | BLOCKED on Hop 1 (getapexlocal.com -> apexlocallabs.gumroad.com) until A is saved; PARTIAL on Hop 2 (Gumroad's own container G-6LJN6D94N6 appends _gl, while _ga_WQDDD9FCFY is absent until A is saved) |
| **C. Linker Parameter Survives Navigation** | BLOCKED (depends on A and B) |
| **D. Destination Analytics Integration Present** | PASS (Gumroad native GA4 G-WQDDD9FCFY loads once and emits page_view HTTP 204) |
| **E. Session Continuity Verified** | BLOCKED (awaits Hop 1 + Hop 2 verification after owner saves GA4 cross-domain rules) |
| **F. GA4 Reporting UI Confirms Activity** | PARTIAL (historical verified Nov 28 UI totals: 1,490 events / 198 users over 28d; page_view 589, begin_checkout 18, view_item 4 QA, add_to_cart 0, purchase 0, revenue $0; fresh UI re-read blocked by auth boundary) |

> **Collector Boundary:** HTTP 204 from g/collect is reported strictly as collector acceptance, never as GA4 reporting UI confirmation or completed purchase attribution.

## Fresh Live Hop-1 Browser Verification (`2026-11-28T12:41:47.797991-06:00`)
- **Navigation:** `https://getapexlocal.com/cutflow-pro` -> primary Gumroad CTA -> `https://apexlocallabs.gumroad.com/l/cutflow-pro` (`CutFlow Pro (Desktop Edition)`, `$49`)
- **`_gl=` Linker Parameter:** **ABSENT** (exact destination URL had no `?_gl=` query parameter)
- **Session Continuity:** Separate GA4 client IDs were observed across `getapexlocal.com` and `apexlocallabs.gumroad.com` (raw IDs redacted per privacy rules), empirically confirming GA4 Admin cross-domain rules remain unsaved.
