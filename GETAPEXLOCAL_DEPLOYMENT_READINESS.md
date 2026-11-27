# GETAPEXLOCAL.COM — DEPLOYMENT READINESS, PREVIEW & ROLLBACK REPORT

**Prepared:** November 27, 2026  
**Overall Readiness Verdict:** **READY FOR PRODUCTION PROMOTION** *(Live preview verified 26/26; full automated QA passed 100%; production left untouched pending owner review)*

---

## 1. Authoritative Paths, Git State & Safeguards

| Asset | Exact Location / Identifier | Protection Status |
| :--- | :--- | :--- |
| **Live Production Deployment (Current)** | Cloudflare Pages `getapexlocal` — Deployment ID **`5285d90b-f778-4710-b3b7-2859d04adba7`** (`https://5285d90b.getapexlocal.pages.dev`) | **Untouched** — active rollback reference |
| **Live Preview Deployment (Overhaul)** | Cloudflare Pages branch `overhaul-preview` — Deployment ID **`5e23803d`** (`https://5e23803d.getapexlocal.pages.dev` / `https://overhaul-preview.getapexlocal.pages.dev`) | **Live & Verified (26/26 edge checks passed)** |
| **Original Authoritative Git Repo** | `C:\Users\Shawn\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite` (`main` @ `5030518` + dirty working tree) | **100% Untouched** |
| **Original Intended Production Backup** | `C:\Users\Shawn\Desktop\websitesales\apex_local_website_backup` | **100% Untouched** |
| **Immutable Pre-Overhaul Snapshot** | `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-backup-20261127-prod-5285d90b` | **Created & Preserved** |
| **Isolated Overhaul Git Repo & Branch** | `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-overhaul` on branch **`overhaul/2026-11-27-complete-repair`** (baseline commit `269bd5b`, overhaul commit `d29b9fc` + final reports commit) | **Clean Working Tree, Ready to Promote** |
| **Deployable Directory** | `C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-overhaul\docs` | **Independently Validated (96 HTML files, 161 total deployable assets)** |

---

## 2. Production Promotion Command (When Ready to Go Live)

After reviewing the live preview at **`https://overhaul-preview.getapexlocal.pages.dev`**, promote the verified `docs/` directory directly to Cloudflare Pages production (`main`):

```powershell
Set-Location "C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-overhaul"
npx.cmd --yes wrangler pages deploy docs --project-name=getapexlocal --branch=main
```

### Post-Promotion Verification Checklist
1. Verify `https://getapexlocal.com/` returns `200 OK` and displays the rebuilt hero & unified calculator.
2. Verify `https://www.getapexlocal.com/cutflow-pro?check=1` returns `301` → `https://getapexlocal.com/cutflow-pro?check=1`.
3. Verify `https://getapexlocal.com/pseo/agencypixel-vs-builtwith.html` returns `301` → `https://getapexlocal.com/compare/agencypixel-vs-builtwith`.
4. Resubmit `https://getapexlocal.com/sitemap.xml` in Google Search Console (and optionally run `indexnow_ping.py` for Bing/IndexNow).

---

## 3. Instant Rollback Procedure (Zero-Downtime)

If any unexpected issue arises after promoting to production, roll back immediately via either method:

1. **Cloudflare Dashboard 1-Click Rollback (Fastest — ~5 seconds):**
   - Open `https://dash.cloudflare.com/9840f253689c06964ded96c068445e05/pages/view/getapexlocal/5285d90b-f778-4710-b3b7-2859d04adba7`
   - Click **Manage deployment → Rollback to this deployment**.
2. **CLI Redeploy from Immutable Local Snapshot:**
   ```powershell
   Set-Location "C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-backup-20261127-prod-5285d90b"
   npx.cmd --yes wrangler pages deploy docs --project-name=getapexlocal --branch=main
   ```

---

## 4. Remaining Owner-Controlled Items & Optional Follow-Ups

The following items require owner account access outside the website codebase and are clearly documented rather than hidden:

1. **`$149` Complete Toolkit Pricing Experiment (Requires Gumroad Dashboard Access):**
   - Live Gumroad (`https://apexlocallabs.gumroad.com/l/apex-pro-bundle`) is currently priced at **`$179.00`**. To preserve strict price-to-checkout parity, the rebuilt site displays **`$179`** (saving `$105`).
   - Whenever you want to run the `$149` experiment: update the Gumroad listing to `$149`, change `BUNDLE_PRICE = 149` in `scripts/site_data.py` & `docs/site-config.js`, run `python scripts/sync_pricing.py`, re-run `python scripts/run_full_qa.py`, and deploy.
2. **Gumroad Server-Side Purchase Conversion Tracking:**
   - The website accurately tracks outbound `purchase_button_click` and `bundle_button_click` events in GA4 (`G-WQDDD9FCFY`) without mislabeling clicks as completed sales. To track actual `purchase` completions in GA4, paste `G-WQDDD9FCFY` into **Gumroad Settings → Third-party analytics → Google Analytics**.
3. **GitHub Remote Sync (`mixedgoods/GetApexLocal-Offline-Workstation-Suite`):**
   - Local `main` in the original repo was 48 commits ahead of `origin/main` (`fd6c76a`) with uncommitted changes. We intentionally did **not** force-push or overwrite `origin/main` or the original repo's working tree. Once you review the preview, you can push `overhaul/2026-11-27-complete-repair` to GitHub as a pull request or merge into `main`.
4. **Windows EV Code-Signing Certificate (Future Enhancement):**
   - Current Windows installers are unsigned independent builds, which we disclose transparently alongside verified SHA-256 checksums. Acquiring a code-signing certificate (e.g., Azure Trusted Signing or EV certificate) in the future will eliminate Windows SmartScreen "Unknown Publisher" notices cleanly.
5. **Desktop App README / Internal Link Hygiene (Future Release):**
   - Inspection of the desktop Python sources (`CutFlow_Pro.pyw`, `ClipBounty_Studio.py`, `PalletProfitPro.pyw`, `ShowBuilder_Pro.py`, `DataScrubberPro.pyw`, `AgencyPixel_Hunter_Pro.py`) showed older in-app ribbon links still pointing to `whop.com/apexlocallabs/`. Updating those in-app links to `getapexlocal.com/support` and `apexlocallabs.gumroad.com` in the next desktop binary builds will keep post-purchase retention aligned with Gumroad.
