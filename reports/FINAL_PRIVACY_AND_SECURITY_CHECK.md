# Final Privacy, Security & Performance Architecture Check

**Audit Date:** November 27, 2026  
**Scope:** Static site architecture (`docs/`), Cloudflare Pages Worker (`docs/_worker.js`), headers (`docs/_headers`), service worker (`docs/sw.js`), client-side scripts (`docs/site-config.js`, `docs/assets/js/*`), contact form (`docs/contact.html`), and desktop app networking boundaries.  
*Note: This is an engineering and configuration audit—not a formal third-party penetration test or security certification.*

---

## 1. HTTP Security & Caching Headers (`docs/_worker.js` & `docs/_headers`)

- **Global Security Headers Applied on Every Response:**
  - `X-Content-Type-Options: nosniff`
  - `Referrer-Policy: strict-origin-when-cross-origin`
  - `Permissions-Policy: camera=(), microphone=(), geolocation=()`
  - `X-Frame-Options: SAMEORIGIN` (relaxed intentionally to `ALLOWALL` + `Content-Security-Policy: frame-ancestors *` ONLY on `/embed/*` calculator widgets)
- **Caching Strategy:**
  - `/assets/media/*`: `public, max-age=31536000, immutable`
  - `/assets/js/*` & `/assets/unified.css`: `public, max-age=3600` (Worker) / `86400` (`_headers`)
  - `/site-config.js`: `public, max-age=300` (enables rapid pricing/config propagation without stale browser lock-in)
  - `/sw.js`: `Content-Type: application/javascript; charset=utf-8` + `Service-Worker-Allowed: /`

---

## 2. Service Worker & Static Performance Audit (`docs/sw.js`)

- **Cache Policy (`getapexlocal-v2`):** Precaches core shell assets (`/`, `/free`, `/site-config.js`, `/embed/pallet-calc.html`, `/embed/clip-calc.html`, `/assets/js/flex-calculator.js`, `/favicon.svg`, `/manifest.json`), purges obsolete caches on `activate`, caches only `GET` same-origin `basic` `200` responses, and falls back to `/free` for offline HTML requests.
- **No Bloated Dependencies or Unnecessary Scripts:**
  - Core pages load only `/assets/unified.css` + deferred `/site-config.js` (plus `/assets/js/marketplace-fees.js` & `/assets/js/pallet-ui.js` only on calculator pages).
  - Product media uses `.webp` screenshots (`loading="lazy" decoding="async"` below the fold; `fetchpriority="high"` on hero visual) and `preload="metadata"` on `.mp4` demos so demo videos do not block initial page paint.

---

## 3. Privacy-First Data Handling & External Network Boundaries

- **External Domains Referenced by Website:**
  - `https://www.googletagmanager.com/gtag/js?id=G-WQDDD9FCFY` (single-loaded GA4 with `anonymize_ip: true`; zero AdSense/Meta/TikTok ad trackers on GetApexLocal.com).
  - Outbound links to `https://apexlocallabs.gumroad.com/l/*` and `https://apexlocallabs.gumroad.com/affiliates` (loaded only when user clicks).
  - Outbound documentation links to `https://help.whatnot.com/...` on calculator pages.
- **Zero User File or Calculator Data Uploads:**
  - All free browser calculators (Pallet Max-Bid, Whatnot/eBay Fee Calculator, Phone/Email Formatter, Video Silence Estimator) execute 100% client-side in JavaScript and transmit zero user inputs to any server.
- **Contact Form Privacy (`docs/contact.html`):**
  - Validated client-side in JavaScript and opens the user's own `mailto:support@getapexlocal.com` mail client. No form contents, email addresses, or Gumroad order IDs are stored on a web server or logged to GA4 (only `support_channel` and `support_topic` are sent on submit).
- **Desktop Application Networking Boundaries (Accurately Disclosed Across Site & Gumroad Copy):**
  - **100% Offline:** CutFlow Pro, DataScrubber Pro (zero network calls during file processing).
  - **Offline Core + Strictly Optional User-Triggered Network Feature:** ClipBounty Studio (optional URL downloader / BYO OpenAI or Groq API key sending only a short 5-word hook text prompt—never video/audio), PalletProfit Pro (optional public Google Sheets/Drive CSV URL fetch), ShowBuilder Pro (optional 2-second OpenFoodFacts public UPC lookup).
  - **Local PC App Requiring Internet:** AgencyPixel Hunter Pro (direct HTTP/HTTPS GET requests from the user's PC to target websites in their CSV; local lists and enriched CSV exports stay on disk and are never uploaded to Apex Local Labs servers).

---

## 4. Download Security Posture

- All 6 Windows `.exe` installers have independently verified SHA-256 checksums published on `/support` and `/` alongside exact PowerShell `Get-FileHash` commands.
- Documentation explicitly instructs users **not** to run any installer if the SHA-256 hash mismatches and **never** to disable Windows Defender or SmartScreen.
- **Recommended Post-Release Improvement (Non-Blocking):** Obtain an EV / Trusted Signing certificate for future desktop builds to remove Windows SmartScreen "Unknown Publisher" warnings.
