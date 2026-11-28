# 05 — Gumroad Native Analytics & First-Sale Readiness Audit

- **Verified At:** `2026-11-28T12:40:01.859428-06:00`
- **Gumroad Creator Dashboard:** `SIGNED_OUT (read-only public product pages verified 7/7 HTTP 200; no authentication bypass attempted)`
- **Support Draft (`GUMROAD_ANALYTICS_SUPPORT_DRAFT.md`):** **READY FOR OWNER REVIEW — UNSENT (sanitized, zero PII/secrets, zero unsupported claims)**
- **First-Sale Status:** **PENDING LEGITIMATE SALE (0 real sales, $0.00 revenue, 0 fabricated purchases)**

## Event-by-Event Verification Matrix
| Event | Source | Expected | Observed | Status | Evidence |
|---|---|---|---|---|---|
| `page_view` | First-party (getapexlocal.com) & Gumroad native | `True` | `True` | **PASS** | HTTP 204 to g/collect (G-WQDDD9FCFY) on both first-party site and Gumroad product/checkout pages; 0 duplicate loaders. |
| `view_item` | First-party (getapexlocal.com) | `True` | `True` | **PASS** | Verified in local 17/17 analytics regression suite and live deployment 192e31c4. |
| `view_item` | Gumroad native (apexlocallabs.gumroad.com) | `True` | `False` | **BLOCKED (upstream Gumroad runtime gap)** | 0 view_item requests emitted in repeated live tests; documented in unsent GUMROAD_ANALYTICS_SUPPORT_DRAFT.md. |
| `add_to_cart` | Gumroad native | `True` | `False` | **BLOCKED (upstream Gumroad runtime gap)** | 0 add_to_cart requests emitted on 'I want this!' click; never fabricated on first-party site. |
| `begin_checkout` | First-party (getapexlocal.com) | `True` | `True` | **PASS** | Verified on real Gumroad CTA click for all 6 products + bundle in 17/17 regression suite and live 192e31c4. |
| `purchase` | Gumroad native (completed sale) | `True` | `False` | **PENDING LEGITIMATE SALE** | Native instrumentation verified configured (G-WQDDD9FCFY, free-sale toggle enabled, 0 custom snippets); awaiting first real customer order. |
