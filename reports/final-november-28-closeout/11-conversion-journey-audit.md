# 11 — Conversion, Navigation & Customer Experience Audit

- **Audited At:** `2026-11-28T12:41:47.797991-06:00`
- **Viewports Tested Live:** `1440x900` (desktop) and `390x844` (mobile)
- **Overall Status:** **PARTIAL (core commercial funnel PASS; comparison-page legacy Whop CTAs and GA4 cross-domain _gl pending owner actions)**

| ID | Journey | Status | Evidence |
|---|---|---|---|
| `A` | Homepage -> CutFlow Pro | **PASS** | HTTP 200, 0 console errors, 7/7 homepage images + 1/1 CutFlow Pro image visible. |
| `B` | Homepage -> PalletProfit Pro | **PASS** | HTTP 200, 0 console errors, 1/1 image visible. |
| `C` | Homepage -> Bundle (#toolkit) | **PASS** | Bundle CTA present in nav/page ($179) mapped cleanly to nvaeer / apex-pro-bundle. |
| `D` | Product Page -> Gumroad (CutFlow Pro) | **PASS (with GA4 _gl gap)** | Primary CTA opens https://apexlocallabs.gumroad.com/l/cutflow-pro ($49) cleanly; no purchase submitted. _gl absent until owner saves GA4 cross-domain rules. |
| `E` | Product Page -> Catalog & Footer Nav | **PASS** | 0 broken internal links across all 97 HTML files. |
| `F` | Mobile Navigation (390x844) | **PASS** | Menu button toggles aria-expanded false->true->false and reveals/hides all 7 nav links on / and /cutflow-pro with 0px horizontal overflow. |
| `G` | Partner Page & Affiliate Media Kit | **PASS (local ZIP awaits deploy)** | https://getapexlocal.com/partners HTTP 200, 0 console errors; links to Gumroad affiliates and downloadable ZIP (live still serves old ZIP until next authorized deploy). |
| `H` | Comparison Index & Comparison Page | **PARTIAL** | /compare/ and /compare/cutflow-pro-vs-descript load HTTP 200 with 0 console errors, but 60 programmatic comparison pages still route product CTAs to legacy https://apex-local-labs.whop.site pending owner migration approval. |
