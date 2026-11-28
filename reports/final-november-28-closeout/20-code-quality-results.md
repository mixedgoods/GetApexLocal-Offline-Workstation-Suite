# 20 — Full Code Quality & Build Verification Results

- **Executed At:** `2026-11-28T12:40:01.859428-06:00`
- **Overall Status:** **PASS**
- **Build Model:** Static publishing directory `docs/` (no bundler/npm build step required; verified `docs/` asset and route integrity directly).

| Check | Command | Result | Detail |
|---|---|---|---|
| Analytics Regression Suite | `node scripts/test_analytics.js` | **PASS** | 17/17 passed (exit 0) |
| Finance & Whatnot Fee Regression Suite | `node scripts/test_finance.js` | **PASS** | 16/16 test groups passed (exit 0) |
| JavaScript Syntax Validation | `node --check (8 JS files)` | **PASS** | 8/8 files syntax OK (exit 0) |
| Git Whitespace & Conflict Check | `git diff --check` | **PASS** | 0 errors (exit 0) |
| Sitemap XML Validation | `xml.etree.ElementTree.parse(docs/sitemap.xml)` | **PASS** | 92/92 unique URLs valid XML |
| JSON-LD Validation | `json.loads across 97 HTML files` | **PASS** | 83/83 valid JSON-LD blocks |
| Affiliate Media Kit ZIP Integrity | `zipfile.ZipFile.testzip()` | **PASS** | None (39/39 unique entries valid) |
