# GETAPEXLOCAL.COM — PRICING, MONETIZATION & CHECKOUT PARITY RECOMMENDATION

**Prepared:** November 27, 2026  
**Single Source of Truth Configs:** `docs/site-config.js` & `scripts/site_data.py` (synchronized via `python scripts/sync_pricing.py`)

---

## 1. Verified Live Gumroad Checkout Mapping (Current Production State)

Every Gumroad checkout URL was verified live on November 27, 2026 (`HTTP 200 OK` and `product:price:amount` metadata):

| Product | Verified Live Gumroad Price | Gumroad Checkout URL | Site-Wide Parity Status |
| :--- | :---: | :--- | :---: |
| **CutFlow Pro (v1.0)** | `$49.00` | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | 100% Match |
| **ClipBounty Studio (v1.0)** | `$49.00` | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | 100% Match |
| **PalletProfit Pro (v1.1.1)** | `$39.00` | `https://apexlocallabs.gumroad.com/l/palletprofit-pro` | 100% Match |
| **ShowBuilder Pro (v1.0)** | `$49.00` | `https://apexlocallabs.gumroad.com/l/showbuilder-pro` | 100% Match |
| **DataScrubber Pro (v1.0)** | `$39.00` | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | 100% Match |
| **AgencyPixel Hunter Pro (v2.4.0)** | `$59.00` | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | 100% Match |
| **Individual Sum (All 6)** | **`$284.00`** | — | 100% Match |
| **Complete 6-Product Toolkit** | **`$179.00`** *(Save `$105` / 37%)* | `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` | 100% Match |

> **Critical Safeguard Enforced:** Prior to this overhaul, stale `$149` references appeared on `about.html`, `free.html`, and `free-tools.html` while live Gumroad charged `$179.00` — a `$30` checkout shock that damages buyer trust. Because Gumroad's backend product price can only be changed inside the owner's Gumroad dashboard, the website is currently synchronized 100% to **`$179`** across Homepage, all 6 product pages, nav, footer, comparisons, FAQ, JSON-LD schema, and Gumroad checkout.

---

## 2. Recommended Pricing Experiment: Complete 6-Product Toolkit at `$149` Lifetime

### Business Rationale
- **Current `$179` Toolkit:** Saves `$105` (37% off `$284`), requiring a buyer to want ~3.6 individual tools before the bundle feels like an obvious upgrade. Because the six utilities span **three distinct buyer personas** (Video Creation, Reselling, Data/Agency), most visitors initially need only 1 or 2 tools (`$88–$98`).
- **Recommended `$149` Toolkit Experiment:** Saves **`$135` (47.5% off `$284`)**.
  - For a Video Creator eyeing CutFlow Pro (`$49`) + ClipBounty Studio (`$49`) = `$98`, upgrading to all 6 tools for just `$51` more (`$149`) is dramatically easier to justify than paying `$81` more (`$179`).
  - For a Data/Agency buyer eyeing AgencyPixel Hunter (`$59`) + DataScrubber Pro (`$39`) = `$98`, the same `$51` incremental jump unlocks 4 additional lifetime tools.
  - Break-even conversion lift needed to beat `$179` revenue: only **+20.1% higher bundle conversion rate** (easily achievable when crossing the psychologically meaningful sub-`$150` threshold).
  - Affiliate economics remain attractive: 50% gross commission on `$149` = **`$74.50`/sale** (still far above single-tool `$19.50–$29.50` payouts).

### Exact 3-Step Execution Checklist (Zero-Risk Flip)
1. In Gumroad Dashboard, update `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` price from `$179` to **`$149`**.
2. Update `BUNDLE_PRICE = 149` in `scripts/site_data.py` and `products.bundle.price: 149` / `savings: 135` in `docs/site-config.js`.
3. Run `python scripts/sync_pricing.py` and `python scripts/run_full_qa.py`, then deploy `docs/`. Every page, table, FAQ, and JSON-LD offer updates atomically in ~2 seconds.

---

## 3. Evaluation of Secondary Offer: 3-Product Bundle at `$99`

### Analysis
- **Option A — Audience-Specific 2-Tool Packs vs. 3-Product Pick/Pack at `$99`:**
  - Notice each of the three natural audiences owns **2** tools totaling `$88` (Reselling: `$39+$49`) or `$98` (Video: `$49+$49`; Data/Agency: `$39+$59`).
  - A **3-product `$99` bundle** (e.g., *Creator + Data 3-Pack* or *Reseller + Data 3-Pack* worth `$127–$157` individually, saving `$28–$58`) works best ONLY as a **secondary mid-tier anchor** *if* the Complete 6-Product Toolkit stays at **`$179`**.
  - **Cannibalization Warning if Complete Toolkit drops to `$149`:** Placing a 3-tool bundle at `$99` right next to a 6-tool bundle at `$149` creates a clean good/better/best ladder (`$39–$59` single → `$99` 3-tool → `$149` all-6), where `$149` becomes a compelling decoy upgrade (`+$50` doubles your tools from 3 to 6!). However, Gumroad does not support native "pick any 3" dynamic bundles cleanly without separate product listings or coupon logic.
- **Recommendation:**
  1. **Phase 1 (Immediate):** Keep checkout simple with **Individual Tools (`$39–$59`) + Complete 6-Tool Toolkit** (test `$149` vs `$179` first via Gumroad + GA4 `bundle_button_click` vs actual Gumroad completed sales for 30 days).
  2. **Phase 2 (Optional Secondary Test):** If single-tool buyers rarely upgrade to the 6-pack, launch ONE concrete persona-aligned 3-pack on Gumroad at `$99` — e.g., **Reseller & Ops 3-Pack** (PalletProfit Pro `$39` + ShowBuilder Pro `$49` + DataScrubber Pro `$39` = `$127` → `$99`, saving `$28`) — rather than a confusing "choose any 3" manual fulfillment flow.
  3. **Upgrade Credit Retention Loop (Already Implemented):** Existing single-tool buyers are explicitly invited on `/support` and Homepage FAQ to email `support@getapexlocal.com` with their Gumroad receipt for a personal Gumroad discount code crediting their prior purchase toward the Complete Toolkit.
