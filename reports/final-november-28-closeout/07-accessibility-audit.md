# 07 — Site-Wide Accessibility Audit

- **Audited At:** `2026-11-28T12:37:03.581456-06:00`
- **Method:** Full static DOM/HTML + CSS audit across all 97 published HTML pages (plus live browser keyboard/focus verification on representative routes). Not a formal WCAG 2.1 AA certification.
- **Total HTML Files Audited:** `97` (96 site pages + 1 Google Search Console verification file)
- **CSS Checks (`docs/assets/unified.css`):** `.skip-link`: **True** | `:focus-visible`: **True** | `prefers-reduced-motion`: **True**

## Key Results
- **Missing Image `alt` Attributes:** `0` across all 97 files
- **Unlabeled `<button>` Elements:** `0` across all 97 files
- **Viewport Zoom Restrictions:** `0` across all 97 files
- **Duplicate IDs:** `0` across all 97 files
- **Pages With Verified Skip Link (`#main-content`):** `21` (includes Homepage, all 6 product pages, Partners, Compare hub `/compare/`, Free/Free-tools, About, Contact, Support, Updates, Privacy, Terms, 404, eBay/Whatnot calc)
- **Pages Missing Skip Link (`75` real pages + `1` Google verification token):**
  - `64` individual programmatic `docs/compare/*.html` pages (recommended to fix together with the approved comparison-page CTA migration)
  - `5` standalone guide/utility pages (`b-stock-manifest-guide.html`, `clean-large-csv-guide.html`, `compare-silence-removers.html`, `free-phone-email-formatter.html`, `free-video-silence-estimator.html`)
  - `4` `docs/tools/*/index.html` calculator pages (also contain `5` inputs each lacking explicit `<label for>`/`aria-label`)
  - `2` embeddable widgets (`docs/embed/clip-calc.html`, `docs/embed/pallet-calc.html`; `clip-calc.html` also lacks `<main>`)
- **Heading Level Skips (`4` pages):** `docs/index.html`, `docs/free.html`, `docs/free-tools.html`, `docs/404.html` (1 minor skip each)

> **Scope Note:** Automated DOM scanning and representative live keyboard checks do not constitute a formal WCAG 2.1 AA certification. Full per-page results are stored in `07-accessibility-audit.json`.
