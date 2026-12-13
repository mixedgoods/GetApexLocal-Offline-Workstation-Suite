# -*- coding: utf-8 -*-
"""Builds free tools, calculator pages, retention/support/updates pages, and legal/partner pages."""
from pathlib import Path
from html import escape
import sys
sys.path.insert(0, str(Path(__file__).parent))
from site_data import (
    SITE_URL, BRAND_NAME, DOMAIN_NAME, SUPPORT_EMAIL, BUNDLE_PRICE,
    INDIVIDUAL_TOTAL, BUNDLE_SAVINGS, BUNDLE_URL, AFFILIATE_URL,
    REFUND_POLICY_TITLE, REFUND_POLICY_SUMMARY, LICENSE_SUMMARY_SHORT,
    CHROME_EXTENSION, PRODUCTS, PRODUCTS_BY_ID, LAST_UPDATED,
    render_head, render_header, render_footer, render_chrome_extension_card
)

DOCS = Path(__file__).resolve().parent.parent / "docs"
CALC_HEAD = """<script defer src="/assets/js/marketplace-fees.js"></script>
  <script defer src="/assets/js/pallet-ui.js"></script>"""

WHATNOT_TIER_TABLE_HTML = """<div class="u-table-wrap">
  <table class="u-table" aria-label="Whatnot US 4-Week Rolling Sales Volume Commission Tiers">
    <thead>
      <tr>
        <th>4-Week Sales Volume Tier (US)</th>
        <th class="num">Sports</th>
        <th class="num">TCG</th>
        <th class="num">Fashion</th>
        <th class="num">Other Collectibles</th>
        <th class="num">Coins</th>
        <th class="num">Other</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><strong>Standard</strong> ($0 – $14,999)</td><td class="num">8.00%</td><td class="num">8.00%</td><td class="num">8.00%</td><td class="num">8.00%</td><td class="num">4.00%</td><td class="num">8.00%</td></tr>
      <tr><td><strong>Tier 1</strong> ($15,000 – $34,999)</td><td class="num">7.75%</td><td class="num">7.75%</td><td class="num">7.00%</td><td class="num">7.25%</td><td class="num">3.90%</td><td class="num">7.00%</td></tr>
      <tr><td><strong>Tier 2</strong> ($35,000 – $49,999)</td><td class="num">7.50%</td><td class="num">7.50%</td><td class="num">6.50%</td><td class="num">6.50%</td><td class="num">3.80%</td><td class="num">6.50%</td></tr>
      <tr><td><strong>Tier 3</strong> ($50,000 – $99,999)</td><td class="num">7.25%</td><td class="num">7.25%</td><td class="num">5.50%</td><td class="num">6.00%</td><td class="num">3.70%</td><td class="num">5.50%</td></tr>
      <tr><td><strong>Tier 4</strong> ($100,000 – $249,999)</td><td class="num">7.00%</td><td class="num">7.00%</td><td class="num">5.00%</td><td class="num">5.00%</td><td class="num">3.60%</td><td class="num">4.00%</td></tr>
      <tr><td><strong>Tier 5</strong> ($250,000 – $499,999)</td><td class="num">6.75%</td><td class="num">6.75%</td><td class="num">4.50%</td><td class="num">5.00%</td><td class="num">3.55%</td><td class="num">4.00%</td></tr>
      <tr><td><strong>Tier 6</strong> ($500,000+)</td><td class="num">6.50%</td><td class="num">6.50%</td><td class="num">4.50%</td><td class="num">5.00%</td><td class="num">3.50%</td><td class="num">4.00%</td></tr>
    </tbody>
  </table>
</div>
<p class="muted" style="font-size:0.84rem;">
  <strong>Official Whatnot US Fee Rules (Rate Card Updated Nov 25, 2026; Verified Nov 27, 2026):</strong> Commission applies only to the item's final sale price (excluding buyer-paid shipping and tax). Payment processing is charged separately at <strong>2.9% + $0.30 per order</strong> on the <strong>total buyer payment</strong> (item price + buyer shipping + sales tax).<br>
  <strong>Limited-Time High-Value Order Promotion ($1,500 Cap):</strong> Whatnot charges 0% base commission on the portion of a qualifying individual order's sale price above <strong>$1,500 USD</strong> (standard commission still applies to the first $1,500, and payment processing still applies to the full transaction value). Qualifying categories are strictly limited to: <strong>Comics &amp; Anime</strong>, <strong>Toys &amp; Hobbies</strong>, <strong>Coins &amp; Money</strong>, <strong>Trading Card Games</strong>, <strong>Entertainment Cards</strong>, <strong>Bags &amp; Accessories</strong>, <strong>Jewelry &amp; Watches</strong>, and the seven <strong>Sports Singles</strong> subcategories (<em>Football Singles, Basketball Singles, Baseball Singles, Soccer Singles, Hockey Singles, UFC Singles, Wrestling Singles</em>). <strong>Exclusions:</strong> Sports breaks, Surprise Products, and all other non-qualifying categories or show formats are excluded. This is a limited-time promotion subject to change or termination by Whatnot at any time. Official Sources: <a href="https://help.whatnot.com/hc/en-us/articles/4847069165965-Whatnot-seller-fees" target="_blank" rel="noopener">Whatnot Seller Fees</a> &nbsp;|&nbsp; <a href="https://help.whatnot.com/hc/en-us/articles/27912945518733-Reduced-Commission-on-High-Value-Orders" target="_blank" rel="noopener">Reduced Commission on High-Value Orders</a>.
</p>"""


def build_free_tools_hub():
    jsonld = [
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": BRAND_NAME, "item": f"{SITE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": "Free Browser Tools", "item": f"{SITE_URL}/free"}
            ]
        },
        {
            "@type": "CollectionPage",
            "name": "Free Browser Calculators & Utilities — GetApexLocal",
            "url": f"{SITE_URL}/free",
            "description": "Free client-side browser calculators for liquidation pallet max-bid modeling, Whatnot US tiered seller fees, eBay fees, video silence estimation, and CSV text cleaning."
        }
    ]

    html = render_head(
        title=f"Free Browser Calculators & Reseller Utilities | {BRAND_NAME}",
        description="Free client-side calculators for liquidation pallet max-bid & ROI, Whatnot US tiered seller fees, eBay vs. Whatnot comparisons, silence time estimation, and instant CSV/phone cleaning.",
        canonical_path="/free",
        extra_head=CALC_HEAD,
        jsonld_graph=jsonld
    ) + render_header("free") + f"""
<main id="main-content">
  <section class="u-section" style="padding-top:42px;padding-bottom:32px;">
    <div class="u-container">
      <nav class="u-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <span aria-current="page">Free Tools</span></nav>
      <span class="u-eyebrow">100% Client-Side Browser Tools • Zero Signup Required</span>
      <h1>Free Browser Calculators &amp; Reseller Utilities</h1>
      <p class="lead" style="max-width:760px;">Every calculator below runs locally inside your browser—nothing you type is uploaded to our servers. All pallet and Whatnot calculators share one unified, verified US financial engine.</p>
      <div class="u-btn-row" style="margin-top:16px;">
        <a class="u-btn u-btn-primary u-btn-sm" href="#pallet-tool">Pallet Max-Bid Calculator</a>
        <a class="u-btn u-btn-secondary u-btn-sm" data-extension="pallet-max-bid" href="{CHROME_EXTENSION['cws_url']}" target="_blank" rel="noopener">Chrome Extension (Free) &rarr;</a>
        <a class="u-btn u-btn-secondary u-btn-sm" href="#whatnot-tool">Whatnot US Tiered Fee Calculator</a>
        <a class="u-btn u-btn-secondary u-btn-sm" href="#csv-tool">Quick CSV &amp; Email Cleaner</a>
        <a class="u-btn u-btn-ghost u-btn-sm" href="/free-video-silence-estimator">Video Silence Estimator</a>
      </div>
    </div>
  </section>

  <!-- TOOL 1: PALLET MAX-BID CALCULATOR -->
  <section id="pallet-tool" class="u-section u-section-alt" style="scroll-margin-top:76px;">
    <div class="u-container">
      <div id="free-pallet-calc"></div>
      <p class="muted" style="margin-top:14px;font-size:0.88rem;">
        Want to clean and value a full 1,000+ row B-Stock or Amazon return manifest CSV offline on Windows? See <a href="/palletprofit-pro">PalletProfit Pro ($39 one-time)</a>.
      </p>
      <div style="margin-top:20px;">
        {render_chrome_extension_card("free")}
      </div>
    </div>
  </section>

  <!-- TOOL 2: WHATNOT US TIERED FEE CALCULATOR -->
  <section id="whatnot-tool" class="u-section" style="scroll-margin-top:76px;">
    <div class="u-container">
      <div id="free-whatnot-calc"></div>
      <div style="margin-top:24px;">
        <h3>Official Whatnot US 4-Week Commission Tiers Reference</h3>
        {WHATNOT_TIER_TABLE_HTML}
      </div>
      <p class="muted" style="margin-top:14px;font-size:0.88rem;">
        Prepping 50–500 items for a live Whatnot stream? See <a href="/showbuilder-pro">ShowBuilder Pro ($49 one-time)</a> for USB barcode-to-CSV show prep.
      </p>
    </div>
  </section>

  <!-- TOOL 3: BROWSER CSV / EMAIL DEDUPER -->
  <section id="csv-tool" class="u-section u-section-alt" style="scroll-margin-top:76px;">
    <div class="u-container">
      <div class="u-calc-shell">
        <span class="u-eyebrow" style="margin-bottom:8px;">Client-Side Preview • Up to 1,000 Rows in Browser</span>
        <h3>Quick Browser Lead List Deduplicator &amp; Syntax Checker</h3>
        <p class="muted" style="font-size:0.9rem;">Paste raw emails or CSV lines below to deduplicate case-insensitively, strip whitespace, and flag malformed syntax directly in your browser. For 50,000+ row files with name/company/phone normalization, see <a href="/datascrubber-pro">DataScrubber Pro ($39)</a>.</p>
        <div class="u-grid-2" style="margin-top:16px;">
          <div class="u-field">
            <label for="rawCsvInput">Raw Emails or Lines (One per line)</label>
            <textarea id="rawCsvInput" rows="7" placeholder="Paste email list here...">JOHN@ACME.COM
john@acme.com
  sarah@growth.io  
not-an-email@@bad
ops@example.org
ops@example.org</textarea>
          </div>
          <div class="u-field">
            <label for="cleanCsvOutput">Cleaned Unique Output</label>
            <textarea id="cleanCsvOutput" rows="7" readonly></textarea>
          </div>
        </div>
        <div class="u-btn-row" style="margin-top:14px;">
          <button type="button" class="u-btn u-btn-primary u-btn-sm" onclick="runQuickScrub()">Clean &amp; Deduplicate</button>
          <button type="button" class="u-btn u-btn-secondary u-btn-sm" onclick="copyCleanOutput()">Copy Clean Output</button>
          <span id="scrubStats" class="muted" style="font-size:0.88rem;"></span>
        </div>
      </div>
    </div>
  </section>

  <!-- DIRECTORY OF ALL STANDALONE FREE TOOLS & GUIDES -->
  <section class="u-section">
    <div class="u-container">
      <div class="u-section-head">
        <h2>All Standalone Calculators &amp; Workflow Guides</h2>
      </div>
      <div class="u-grid-3">
        <div class="u-card">
          <h3><a href="/tools/pallet-bid-calculator/" style="color:#fff;">Pallet Max-Bid Calculator</a></h3>
          <p style="font-size:0.9rem;">Dedicated full-page liquidation pallet bid modeler with buyer's premium, damage, and unsold inventory breakdown.</p>
          <a href="/tools/pallet-bid-calculator/" style="font-weight:700;margin-top:auto;">Open Calculator &rarr;</a>
        </div>
        <div class="u-card">
          <h3><a href="/ebay-whatnot-fee-calculator" style="color:#fff;">Whatnot vs. eBay Fee Calculator</a></h3>
          <p style="font-size:0.9rem;">Compare Whatnot US rolling 4-week volume tiers and separate payment processing against eBay, Poshmark, and Mercari.</p>
          <a href="/ebay-whatnot-fee-calculator" style="font-weight:700;margin-top:auto;">Open Calculator &rarr;</a>
        </div>
        <div class="u-card">
          <h3><a href="/free-video-silence-estimator" style="color:#fff;">Video Silence Time Estimator</a></h3>
          <p style="font-size:0.9rem;">Estimate dead-air editing time saved per month and generate clean local FFmpeg silence-removal commands.</p>
          <a href="/free-video-silence-estimator" style="font-weight:700;margin-top:auto;">Open Estimator &rarr;</a>
        </div>
        <div class="u-card">
          <h3><a href="/free-phone-email-formatter" style="color:#fff;">Phone &amp; Email Formatter</a></h3>
          <p style="font-size:0.9rem;">Normalize messy US phone numbers and lowercase/trim email lists right in your browser.</p>
          <a href="/free-phone-email-formatter" style="font-weight:700;margin-top:auto;">Open Formatter &rarr;</a>
        </div>
        <div class="u-card">
          <h3><a href="/b-stock-manifest-guide" style="color:#fff;">B-Stock Manifest Cleaning Guide</a></h3>
          <p style="font-size:0.9rem;">Step-by-step guide to auditing liquidation manifests, factoring freight, and avoiding inflated MSRP traps.</p>
          <a href="/b-stock-manifest-guide" style="font-weight:700;margin-top:auto;">Read Guide &rarr;</a>
        </div>
        <div class="u-card">
          <h3><a href="/clean-large-csv-guide" style="color:#fff;">Large CSV Cleaning Guide</a></h3>
          <p style="font-size:0.9rem;">How to clean, deduplicate, and pre-validate 50,000+ row CSVs locally without freezing Excel.</p>
          <a href="/clean-large-csv-guide" style="font-weight:700;margin-top:auto;">Read Guide &rarr;</a>
        </div>
      </div>
    </div>
  </section>
</main>
<script>
function runQuickScrub() {{
  var raw = (document.getElementById('rawCsvInput').value || '').split(/\\r?\\n/);
  var seen = Object.create(null);
  var clean = [];
  var dupes = 0, invalid = 0;
  var emailRe = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;
  for (var i = 0; i < raw.length; i++) {{
    var line = raw[i].trim().toLowerCase();
    if (!line) continue;
    if (!emailRe.test(line)) {{ invalid++; continue; }}
    if (seen[line]) {{ dupes++; continue; }}
    seen[line] = true;
    clean.push(line);
  }}
  document.getElementById('cleanCsvOutput').value = clean.join('\\n');
  document.getElementById('scrubStats').textContent =
    clean.length + ' clean unique • ' + dupes + ' duplicates removed • ' + invalid + ' invalid syntax skipped';
  if (window.ApexAnalytics) window.ApexAnalytics.trackToolUse('browser_csv_scrubber');
}}
function copyCleanOutput() {{
  var out = document.getElementById('cleanCsvOutput');
  if (out && out.value && navigator.clipboard) {{
    navigator.clipboard.writeText(out.value);
    document.getElementById('scrubStats').textContent += ' (Copied!)';
  }}
}}
document.addEventListener('DOMContentLoaded', function() {{
  if (window.ApexCalcUI) {{
    window.ApexCalcUI.mountPalletCalculator('free-pallet-calc', {{
      prefix: 'free_',
      title: 'Liquidation Pallet Max-Bid & ROI Calculator',
      msrp: 5000, recovery: 35, damage: 10, unsold: 5,
      marketplace: 'ebay', orders: 35, freight: 220, buyersPremium: 10, bid: 400, targetRoi: 100
    }});
    window.ApexCalcUI.mountWhatnotFeeCalculator('free-whatnot-calc', {{
      prefix: 'free_wn_',
      title: 'Whatnot US Tiered Seller Fee & Marketplace Comparison Calculator',
      itemPrice: 50, quantity: 20, buyerShip: 4.95, tax: 7.5, sellerShip: 0.50, cogs: 18
    }});
  }}
  runQuickScrub();
}});
</script>
""" + render_footer()

    (DOCS / "free.html").write_text(html, encoding="utf-8")
    (DOCS / "free-tools.html").write_text(html, encoding="utf-8")
    print("Built docs/free.html & synced docs/free-tools.html")


def build_dedicated_calculators():
    # 1. ebay-whatnot-fee-calculator.html
    jsonld_wn = [
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": BRAND_NAME, "item": f"{SITE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": "Free Tools", "item": f"{SITE_URL}/free"},
                {"@type": "ListItem", "position": 3, "name": "Whatnot & eBay Fee Calculator", "item": f"{SITE_URL}/ebay-whatnot-fee-calculator"}
            ]
        },
        {
            "@type": "WebApplication",
            "name": "Whatnot US Tiered Seller Fee & eBay Comparison Calculator",
            "url": f"{SITE_URL}/ebay-whatnot-fee-calculator",
            "applicationCategory": "FinanceApplication",
            "operatingSystem": "Any (Web Browser)",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}
        }
    ]
    wn_page = render_head(
        title=f"Whatnot US Tiered Seller Fee & eBay Comparison Calculator (2026) | {BRAND_NAME}",
        description="Calculate exact Whatnot US category commissions (8% standard, 4% Coins, rolling 4-week volume tiers), separate 2.9% + $0.30 payment processing, and compare side-by-side against eBay, Poshmark, and Mercari.",
        canonical_path="/ebay-whatnot-fee-calculator",
        extra_head=CALC_HEAD,
        jsonld_graph=jsonld_wn
    ) + render_header("free") + f"""
<main id="main-content">
  <section class="u-section" style="padding-top:36px;">
    <div class="u-container">
      <nav class="u-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <a href="/free">Free Tools</a> <span>/</span> <span aria-current="page">Whatnot &amp; eBay Fee Calculator</span></nav>
      <h1>Whatnot US Tiered Seller Fee &amp; Marketplace Comparison Calculator</h1>
      <p class="lead">Model Whatnot's rolling 4-week US commission tiers, Coins &amp; Money 4% rates, exact eligibility rules for the limited-time $1,500 high-value order promotion (excluding Sports breaks and Surprise Products), and separate 2.9% + $0.30 payment processing on total buyer payment.</p>
      <div id="main-whatnot-calc" style="margin-top:24px;"></div>
      <div style="margin-top:36px;">
        <h2>Official Whatnot US Commission Rate Table (Rolling 4-Week Volume)</h2>
        {WHATNOT_TIER_TABLE_HTML}
      </div>
      <div class="u-grid-2" style="margin-top:32px;">
        <div class="u-card">
          <h3>Need to Model a Full Pallet Auction Bid?</h3>
          <p>Factor in MSRP recovery, damage/unsold loss, buyer's premium, and inbound LTL freight using our unified <a href="/tools/pallet-bid-calculator/">Pallet Max-Bid Calculator</a> or clean raw CSV manifests locally with <a href="/palletprofit-pro">PalletProfit Pro ($39)</a>.</p>
        </div>
        <div class="u-card">
          <h3>Preparing a Live Whatnot Show CSV?</h3>
          <p>Scan physical pallet barcodes and export clean Whatnot Seller Hub or eBay bulk upload CSVs on Windows with <a href="/showbuilder-pro">ShowBuilder Pro ($49 one-time)</a>.</p>
        </div>
      </div>
    </div>
  </section>
</main>
<script>
document.addEventListener('DOMContentLoaded', function() {{
  if (window.ApexCalcUI) {{
    window.ApexCalcUI.mountWhatnotFeeCalculator('main-whatnot-calc', {{
      prefix: 'ew_',
      title: 'Whatnot US Seller Fee & Multi-Marketplace Profit Calculator'
    }});
  }}
}});
</script>
""" + render_footer()
    (DOCS / "ebay-whatnot-fee-calculator.html").write_text(wn_page, encoding="utf-8")

    # 2. tools/whatnot-fee-calculator/index.html (canonical self-referencing /tools/whatnot-fee-calculator/)
    t_wn = render_head(
        title=f"Free Whatnot US Fee Calculator (2026 Rolling 4-Week Tiers) | {BRAND_NAME}",
        description="Free Whatnot US seller fee calculator with rolling 4-week volume tiers, Coins 4% rate, exact limited-time $1,500 high-value order eligibility rules, and 2.9% + $0.30 payment processing on total buyer payment.",
        canonical_path="/tools/whatnot-fee-calculator/",
        extra_head=CALC_HEAD
    ) + render_header("free") + f"""
<main id="main-content">
  <section class="u-section" style="padding-top:36px;">
    <div class="u-container">
      <nav class="u-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <a href="/free">Free Tools</a> <span>/</span> <span aria-current="page">Whatnot Fee Calculator</span></nav>
      <h1>Whatnot US Seller Fee &amp; Net Payout Calculator</h1>
      <p class="lead">Updated for Whatnot's US rolling 4-week commission tiers and separate 2.9% + $0.30 payment processing on item price, buyer-paid shipping, and sales tax.</p>
      <div id="tool-whatnot-calc" style="margin-top:24px;"></div>
      <div style="margin-top:32px;">
        <h2>US Commission Tier Schedule</h2>
        {WHATNOT_TIER_TABLE_HTML}
      </div>
    </div>
  </section>
</main>
<script>
document.addEventListener('DOMContentLoaded', function() {{
  if (window.ApexCalcUI) {{
    window.ApexCalcUI.mountWhatnotFeeCalculator('tool-whatnot-calc', {{ prefix: 'twn_' }});
  }}
}});
</script>
""" + render_footer()
    (DOCS / "tools" / "whatnot-fee-calculator" / "index.html").write_text(t_wn, encoding="utf-8")

    # 3. tools/pallet-bid-calculator/index.html
    t_pal = render_head(
        title=f"Liquidation Pallet Max-Bid & Freight ROI Calculator (2026) | {BRAND_NAME}",
        description="Calculate your estimated maximum safe auction bid on B-Stock, BULQ, and Amazon return pallets. Models MSRP recovery, damage/unsold loss, Whatnot/eBay fees, freight, buyer's premium, and target ROI—online or via our free offline Chrome extension.",
        canonical_path="/tools/pallet-bid-calculator/",
        extra_head=CALC_HEAD
    ) + render_header("free") + f"""
<main id="main-content">
  <section class="u-section" style="padding-top:36px;">
    <div class="u-container">
      <nav class="u-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <a href="/free">Free Tools</a> <span>/</span> <span aria-current="page">Pallet Max-Bid Calculator</span></nav>
      <h1>Liquidation Pallet Max-Bid &amp; Freight ROI Calculator</h1>
      <p class="lead">Calculate an estimated maximum purchase bid based on your resale recovery, damage/unsold allowances, US marketplace fees, buyer's premium, inbound freight, and target ROI.</p>
      <div class="u-btn-row" style="margin-top:14px;">
        <a class="u-btn u-btn-primary u-btn-sm" data-extension="pallet-max-bid" href="{CHROME_EXTENSION['cws_url']}" target="_blank" rel="noopener">Add Free Chrome Extension &rarr;</a>
        <a class="u-btn u-btn-secondary u-btn-sm" href="/palletprofit-pro">Need Full CSV Scrubbing? PalletProfit Pro ($39)</a>
      </div>
      <div id="tool-pallet-calc" style="margin-top:24px;"></div>
      <div style="margin-top:28px;">
        {render_chrome_extension_card("calculator")}
      </div>
      <div class="u-card" style="margin-top:28px;">
        <h2>How the Maximum Bid Formula Works</h2>
        <p>Many rough reseller calculators overestimate safe bids by ignoring freight or buyer's premium in total invested capital. Our unified model avoids double counting and enforces:</p>
        <pre>Net Proceeds = Realized Gross Revenue − Marketplace Commission − Payment Processing − Seller Shipping
Total Invested Capital = Purchase Bid + Buyer's Premium + Freight + Other Acquisition Costs
Profit = Net Proceeds − Total Invested Capital
ROI = Profit / Total Invested Capital
Maximum Bid (for Target ROI r) = (Net Proceeds / (1 + r) − Other Acquisition Costs) / (1 + Buyer's Premium %)</pre>
        <p style="margin-bottom:0;">Need to scrub and audit full CSV manifests offline before bidding? See <a href="/palletprofit-pro">PalletProfit Pro ($39 one-time)</a>.</p>
      </div>
    </div>
  </section>
</main>
<script>
document.addEventListener('DOMContentLoaded', function() {{
  if (window.ApexCalcUI) {{
    window.ApexCalcUI.mountPalletCalculator('tool-pallet-calc', {{
      prefix: 'tpal_',
      msrp: 5000, recovery: 35, damage: 10, unsold: 5,
      marketplace: 'ebay', orders: 35, freight: 220, buyersPremium: 10, bid: 400, targetRoi: 100
    }});
  }}
}});
</script>
""" + render_footer()
    (DOCS / "tools" / "pallet-bid-calculator" / "index.html").write_text(t_pal, encoding="utf-8")

    # 4. embed/pallet-calc.html (embeddable widget using exact same ApexFinance engine!)
    emb_pal = render_head(
        title=f"Embeddable Pallet Max-Bid & ROI Calculator | {BRAND_NAME}",
        description="Embeddable liquidation pallet max-bid and ROI calculator powered by GetApexLocal unified US fee engine.",
        canonical_path="/embed/pallet-calc",
        extra_head=CALC_HEAD
    ) + """
<body style="padding:14px;">
<main id="main-content" class="u-container" style="padding:0;">
  <h1 style="font-size:1.3rem;margin-bottom:12px;">Pallet Max-Bid &amp; ROI Calculator</h1>
  <div id="embed-pallet-calc"></div>
  <p class="muted" style="font-size:0.78rem;margin-top:10px;text-align:center;">
    Powered by <a href="https://getapexlocal.com/tools/pallet-bid-calculator/" target="_blank" rel="noopener">GetApexLocal.com</a> — Free US Reseller Financial Model
  </p>
</main>
<script>
document.addEventListener('DOMContentLoaded', function() {
  if (window.ApexCalcUI) {
    window.ApexCalcUI.mountPalletCalculator('embed-pallet-calc', {
      prefix: 'emb_',
      compact: true,
      title: 'Quick Pallet Max-Bid Calculator',
      msrp: 5000, recovery: 35, damage: 10, unsold: 5,
      marketplace: 'ebay', orders: 35, freight: 220, buyersPremium: 10, bid: 400, targetRoi: 100
    });
  }
});
</script>
</body>
</html>"""
    (DOCS / "embed" / "pallet-calc.html").write_text(emb_pal, encoding="utf-8")
    print("Built dedicated calculator pages (ebay-whatnot-fee-calculator, tools/pallet-bid-calculator, tools/whatnot-fee-calculator, embed/pallet-calc)")


def build_retention_and_core_pages():
    # 1. /support (Post-purchase onboarding, installation, SHA-256 verification, troubleshooting, bundle upgrade, feedback)
    per_product_install_meta = {
        "cutflow": {
            "deps": "Local FFmpeg/FFprobe on Windows PATH (not bundled in the 1.17 MB installer; install free via winget install Gyan.FFmpeg; pure-Python .wav fallback included).",
            "out_dir": "Saved alongside your source file with _CUTFLOW appended.",
            "limitation": "Outputs rendered .mp4 / audio files—does NOT export Premiere Pro (.xml) or DaVinci Resolve (.fcpxml/.edl) timelines."
        },
        "clipbounty": {
            "deps": "Local FFmpeg/FFprobe on Windows PATH (not bundled in the 3.06 MB installer; install free via winget install Gyan.FFmpeg). Optional BYO OpenAI/Groq API key not required for core rendering.",
            "out_dir": "Auto-numbered 1080x1920 .mp4 clips saved to your chosen local Windows export folder.",
            "limitation": "Local FFmpeg CPU (libx264) split-screen renderer; does not include cloud social auto-posting or proprietary cloud AI virality scoring."
        },
        "palletprofit": {
            "deps": "No external dependencies required for local CSV manifests. Optional internet needed only if pasting a public Google Sheets/Drive CSV URL.",
            "out_dir": "Scrubbed CSVs saved to PalletProfit_Exports (*_SCRUBBED_*.csv).",
            "limitation": "Reads .csv files (save .xlsx manifests as CSV UTF-8 first); does not fetch live eBay Terapeak or Keepa API comps."
        },
        "showbuilder": {
            "deps": "No special drivers required—works with any standard USB/Bluetooth HID barcode scanner or keyboard/CSV import.",
            "out_dir": "Formatted Whatnot Seller Hub and eBay bulk-upload .csv files saved to your chosen folder.",
            "limitation": "Exports bulk-upload CSVs (does not auto-publish via private API); barcode lookup checks your active show list and built-in local UPC/ASIN catalog (unrecognized codes are stored inline in your local Windows profile rather than querying an external cloud database)."
        },
        "datascrubber": {
            "deps": "Zero external dependencies; runs 100% offline locally on Windows 10/11 (64-bit).",
            "out_dir": "Non-overwriting *_CLEAN_<timestamp>.csv and *_REJECTED_<timestamp>.csv saved to DataScrubber_Exports (or your chosen folder).",
            "limitation": "Performs offline deduplication, syntax/typo repair, and normalization—does NOT perform live SMTP mailbox pinging."
        },
        "agencypixel": {
            "deps": "Active internet connection required so the local Windows app can send direct HTTP/HTTPS GET requests to target domains in your CSV/TXT list.",
            "out_dir": "Enriched .csv audit report saved locally on your Windows PC.",
            "limitation": "Not offline software; requires internet to fetch target URLs. Detects client-side HTML/script signatures (cannot read server-side-only CAPI tags)."
        }
    }

    walkthrough_cards = "".join(
        f"""<div class="u-card">
  <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:8px;flex-wrap:wrap;">
    <h3 style="margin:0;">{escape(p['name'])} ({escape(p['version'])})</h3>
    <span class="{p['network_class']}">{escape(p['network_badge'])}</span>
  </div>
  <p style="font-size:0.86rem;color:var(--text-muted);margin-bottom:8px;">
    <strong>Installer:</strong> <code>{escape(p['installer_file'])}</code> ({escape(p['installer_size'])}) • <strong>OS:</strong> 64-bit Windows 10/11
  </p>
  <p style="font-size:0.85rem;margin-bottom:8px;"><strong>Dependencies:</strong> {escape(per_product_install_meta[p['id']]['deps'])}</p>
  <p style="font-size:0.85rem;margin-bottom:10px;"><strong>Output Directory:</strong> {escape(per_product_install_meta[p['id']]['out_dir'])}</p>
  <ol style="padding-left:18px;margin:0 0 10px;font-size:0.89rem;color:var(--text-secondary);">
    {"".join(f"<li style='margin-bottom:5px;'>{escape(step)}</li>" for step in p["how_it_works"])}
  </ol>
  <p style="font-size:0.83rem;color:var(--text-muted);margin-bottom:8px;"><strong>Known Limitation:</strong> {escape(per_product_install_meta[p['id']]['limitation'])}</p>
  <p style="font-size:0.8rem;color:var(--text-muted);margin-bottom:6px;"><strong>Verify Command:</strong> <code>Get-FileHash -Path ".\\{escape(p['installer_file'])}" -Algorithm SHA256</code></p>
  <p style="font-size:0.79rem;color:var(--text-muted);margin:0;"><strong>Official SHA-256 (Verified {LAST_UPDATED}):</strong><br><code style="word-break:break-all;">{p['installer_sha256']}</code></p>
</div>""" for p in PRODUCTS
    )

    support_html = render_head(
        title=f"Support, Installation & First-Use Onboarding Guide | {BRAND_NAME}",
        description="Post-purchase onboarding, Windows 10/11 installation steps, PowerShell SHA-256 checksum verification, troubleshooting, update access, and bundle upgrade credit for GetApexLocal utilities.",
        canonical_path="/support"
    ) + render_header("support") + f"""
<main id="main-content">
  <section class="u-section" style="padding-top:42px;padding-bottom:32px;">
    <div class="u-container">
      <nav class="u-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <span aria-current="page">Support &amp; Documentation</span></nav>
      <span class="u-eyebrow">Customer Onboarding &amp; Documentation</span>
      <h1>Support, Installation &amp; First-Use Guide</h1>
      <p class="lead" style="max-width:760px;">Everything you need after purchasing an GetApexLocal 64-bit Windows 10/11 utility—from verifying your installer's SHA-256 hash and running your first job to accessing updates or upgrading to the Complete 6-Product Toolkit.</p>
    </div>
  </section>

  <!-- POST-PURCHASE ONBOARDING & SHA-256 VERIFICATION -->
  <section class="u-section u-section-alt">
    <div class="u-container">
      <h2>1. Windows 10 &amp; 11 Installation and SHA-256 Checksum Verification</h2>
      <div class="u-grid-2" style="margin-top:18px;align-items:start;">
        <div class="u-card">
          <h3>Step-by-Step Verification &amp; Install Workflow</h3>
          <ol style="padding-left:20px;margin:0;font-size:0.92rem;color:var(--text-secondary);">
            <li style="margin-bottom:8px;"><strong>Download from Gumroad:</strong> Download the appropriate package from your Gumroad receipt email or Gumroad Library. Keep your receipt email for updates, support, and bundle upgrade credits.</li>
            <li style="margin-bottom:8px;"><strong>Extract ZIP First:</strong> If the installer is packaged inside a <code>.zip</code> archive, right-click the ZIP and choose <em>Extract All</em> to a normal local folder (e.g., <code>C:\\ApexLocal\\</code>). Do not run installers directly from inside a zipped archive.</li>
            <li style="margin-bottom:8px;"><strong>Open PowerShell in the Extracted Folder:</strong> Hold <strong>Shift + Right-Click</strong> inside the extracted folder and select <em>Open PowerShell window here</em> (or <em>Open in Terminal</em> on Windows 11).</li>
            <li style="margin-bottom:8px;"><strong>Run the SHA-256 Hash Command:</strong> Run either the single-installer command or the bulk verification command shown on the right.</li>
            <li style="margin-bottom:8px;"><strong>Compare the Entire Hash:</strong> Compare all 64 characters of the SHA-256 output against the official hash published for that exact installer filename below (hex letter casing does not matter).</li>
            <li><strong>Do Not Run on Mismatch:</strong> Do <strong>not</strong> execute an installer if the calculated SHA-256 hash does not match the official value on this page. Re-download from Gumroad or email <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>.</li>
          </ol>
        </div>
        <div class="u-card">
          <h3>Windows PowerShell SHA-256 Commands</h3>
          <p style="font-size:0.9rem;margin-bottom:8px;"><strong>Verify a single installer (example using CutFlow Pro):</strong></p>
          <pre class="u-pre-wrap" style="margin-bottom:14px;">Get-FileHash -Path ".\\CutFlow-Pro-Setup-1.0.0-x64.exe" -Algorithm SHA256</pre>
          <p style="font-size:0.9rem;margin-bottom:8px;"><strong>Verify all downloaded <code>.exe</code> installers in the current folder at once:</strong></p>
          <pre class="u-pre-wrap" style="margin-bottom:14px;">Get-FileHash -Path ".\\*.exe" -Algorithm SHA256 | Format-Table Path, Hash -AutoSize</pre>
          <p class="muted" style="font-size:0.84rem;margin:0;">All six published SHA-256 checksums below were independently calculated directly from the released Windows x64 installer binaries on {LAST_UPDATED}. Supported OS: 64-bit Windows 10 or Windows 11.</p>
        </div>
      </div>
      <div class="u-card" style="margin-top:20px;border-color:rgba(56,189,248,0.35);">
        <h3>Honest Windows SmartScreen &amp; Publisher Signing Notice</h3>
        <p style="font-size:0.92rem;margin:0;">GetApexLocal is an independent studio whose Windows installers are not yet signed with an Extended Validation (EV) code-signing certificate. Because of this, Windows Defender SmartScreen may display an "Unknown Publisher" notice on first launch. We <strong>never</strong> instruct customers to disable Windows Defender, SmartScreen, or antivirus software—instead, verify the full SHA-256 hash against the official checksums below or upload the installer to VirusTotal for independent inspection before proceeding.</p>
      </div>
    </div>
  </section>

  <!-- FIRST-USE WALKTHROUGHS FOR ALL 6 TOOLS -->
  <section id="walkthroughs" class="u-section">
    <div class="u-container">
      <h2>2. First-Use Walkthroughs, Dependencies &amp; Verified Checksums (All 6 Utilities)</h2>
      <div class="u-grid-2" style="margin-top:18px;">
        {walkthrough_cards}
      </div>
    </div>
  </section>

  <!-- TROUBLESHOOTING & UPDATES -->
  <section id="troubleshooting" class="u-section u-section-alt">
    <div class="u-container">
      <h2>3. Common Troubleshooting, License Scope &amp; Updates</h2>
      <div class="u-grid-2" style="margin-top:18px;">
        <div class="u-card">
          <h3>Troubleshooting Checklist</h3>
          <ul class="u-list u-list-warn" style="margin-bottom:0;">
            <li><strong>App won't start from inside ZIP:</strong> Right-click the ZIP file &rarr; <em>Extract All</em> to a normal local folder (such as <code>C:\\ApexLocal\\</code>) first.</li>
            <li><strong>CutFlow / ClipBounty FFmpeg error:</strong> Install local FFmpeg on your Windows PATH via <code>winget install Gyan.FFmpeg</code>, restart the application, and confirm your output folder is writable.</li>
            <li><strong>Excel .xlsx manifest won't open in PalletProfit / DataScrubber:</strong> Open the file in Excel or Google Sheets and choose <em>Save As &rarr; CSV UTF-8 (.csv)</em> first.</li>
            <li><strong>ShowBuilder barcode scanner not advancing rows:</strong> Confirm your USB/Bluetooth HID scanner is configured to send a trailing <em>Enter / Carriage Return</em> keystroke.</li>
            <li><strong>AgencyPixel Hunter timeouts:</strong> Confirm your Windows PC has an active internet connection and reduce concurrent threads if your local firewall or ISP rate-limits rapid HTTP requests.</li>
            <li><strong>Still stuck?</strong> Email <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a> with your Gumroad receipt, Windows version, and a screenshot of the error.</li>
          </ul>
        </div>
        <div class="u-card">
          <h3>Commercial Multi-PC License, Updates &amp; Bundle Upgrades</h3>
          <ul class="u-list" style="margin-bottom:14px;">
            <li><strong>Multi-PC Commercial License Scope:</strong> {escape(LICENSE_SUMMARY_SHORT)}</li>
            <li><strong>How You Access Updates:</strong> Free minor updates and bug fixes for your purchased major version (e.g., all v1.x or v2.x releases) are uploaded directly to your Gumroad Library and logged publicly on <a href="/updates">/updates</a>.</li>
            <li><strong>Optional Update Emails:</strong> Gumroad sends release update notifications only if you keep product update emails enabled in your Gumroad receipt/library preferences.</li>
            <li><strong>Upgrade to the Complete 6-Tool Toolkit:</strong> Already purchased one or more individual utilities? Email <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a> with your existing Gumroad receipt(s) for an individually calculated upgrade credit toward the Complete 6-Tool Toolkit (${BUNDLE_PRICE}).</li>
          </ul>
          <a class="u-btn u-btn-secondary u-btn-sm" href="/updates">View Public Release Notes &rarr;</a>
        </div>
      </div>
      <div class="u-card" id="extension-support" style="margin-top:24px;border-color:rgba(16,185,129,0.35);scroll-margin-top:88px;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:10px;">
          <h3 style="margin:0;">Free Chrome Extension: {escape(CHROME_EXTENSION['name'])} (v{escape(CHROME_EXTENSION['version'])})</h3>
          <span class="u-badge-offline">Zero Permissions • Runs Offline</span>
        </div>
        <p style="font-size:0.92rem;">Available on the <a data-extension="pallet-max-bid" href="{CHROME_EXTENSION['cws_url']}" target="_blank" rel="noopener">Chrome Web Store</a> ({escape(CHROME_EXTENSION['store_title'])}). Runs the unified GetApexLocal US financial engine directly from your browser toolbar with no account login and no external network requests.</p>
        <ul class="u-list" style="margin-bottom:12px;">
          <li><strong>Local Persistence &amp; Reset:</strong> Calculator assumptions are saved locally in browser storage on your device. Click <strong>Reset</strong> inside the extension header at any time to restore defaults.</li>
          <li><strong>Supported Marketplaces:</strong> eBay US Standard, Whatnot US (6 commission categories across 7 rolling 4-week volume tiers + 2.9% + $0.30 processing), Poshmark US, Mercari US, and Custom rates.</li>
          <li><strong>Web Equivalent:</strong> Prefer using it in a full browser tab on mobile or desktop? Open the <a href="/tools/pallet-bid-calculator/">web Pallet Max-Bid Calculator</a>.</li>
        </ul>
        <p class="muted" style="font-size:0.84rem;margin:0;">Extension questions or bug reports: email <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>.</p>
      </div>
    </div>
  </section>

  <!-- SUPPORT WORKFLOW, REFUNDS & GENUINE FEEDBACK -->
  <section id="feedback" class="u-section">
    <div class="u-container-narrow">
      <div class="u-card">
        <h2>4. Support Workflow, Refunds &amp; Verified Buyer Reviews</h2>
        <p>Support is handled directly by email at <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>. Our <a href="/contact">Contact page</a> provides a client-side validated email composer that opens your local mail client (we do not operate an automated server-side ticketing portal).</p>
        <ul class="u-list">
          <li><strong>Receipt Requirements:</strong> Include your Gumroad receipt number or purchase email, product name/version, and Windows 10/11 error details for technical support, bundle upgrade credits, or refund requests.</li>
          <li><strong>Refund Requests ({REFUND_POLICY_TITLE}):</strong> {escape(REFUND_POLICY_SUMMARY)}</li>
          <li><strong>Verified Gumroad Ratings:</strong> We do not publish fabricated reviews or incentivized ratings. Verified buyers can rate their purchase directly from their Gumroad receipt or library.</li>
        </ul>
        <div class="u-btn-row">
          <a class="u-btn u-btn-primary u-btn-sm" href="/contact">Compose Support Email</a>
          <a class="u-btn u-btn-secondary u-btn-sm" href="/terms">Read Full License &amp; Refund Policy</a>
        </div>
      </div>
    </div>
  </section>
</main>
""" + render_footer()
    (DOCS / "support.html").write_text(support_html, encoding="utf-8")

    # 2. /updates (Public Release Notes & Changelog)
    updates_html = render_head(
        title=f"Release Notes & Software Changelog | {BRAND_NAME}",
        description="Public version history, release notes, and calculator fee schedule updates for all six GetApexLocal Windows desktop utilities and GetApexLocal.com free tools.",
        canonical_path="/updates"
    ) + render_header("updates") + f"""
<main id="main-content">
  <section class="u-section" style="padding-top:42px;">
    <div class="u-container-narrow">
      <nav class="u-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <span aria-current="page">Release Notes</span></nav>
      <span class="u-eyebrow">Public Changelog &amp; Version History</span>
      <h1>Release Notes &amp; Update Log</h1>
      <p class="lead">Every software update is uploaded to your Gumroad download library at no extra cost for your purchased major version. Check here to confirm you are running the latest build.</p>

      <div class="u-card" style="margin-top:24px;border-color:rgba(16,185,129,0.38);">
        <span class="u-badge-offline" style="align-self:flex-start;margin-bottom:10px;">{escape(CHROME_EXTENSION['updated'])} • Chrome Web Store Release</span>
        <h2>{escape(CHROME_EXTENSION['name'])} v{escape(CHROME_EXTENSION['version'])} Live on Chrome Web Store</h2>
        <ul class="u-list" style="margin-bottom:12px;">
          <li>Published the free Manifest V3 Chrome extension (<a data-extension="pallet-max-bid" href="{CHROME_EXTENSION['cws_url']}" target="_blank" rel="noopener">{escape(CHROME_EXTENSION['store_title'])}</a>) using the unified GetApexLocal US financial model.</li>
          <li>Requests zero browser permissions (<code>permissions: []</code>, <code>host_permissions: []</code>), makes zero external network requests, and persists calculator inputs locally on your device with a one-click Reset button.</li>
          <li>Supports eBay US Standard, Whatnot US (all 6 categories &times; 7 rolling 4-week tiers + 2.9% + $0.30 processing), Poshmark US, Mercari US, and Custom fee schedules alongside a full Line-Item Breakdown tab.</li>
        </ul>
        <div class="u-btn-row">
          <a class="u-btn u-btn-primary u-btn-sm" data-extension="pallet-max-bid" href="{CHROME_EXTENSION['cws_url']}" target="_blank" rel="noopener">View on Chrome Web Store &rarr;</a>
          <a class="u-btn u-btn-secondary u-btn-sm" href="/tools/pallet-bid-calculator/">Open Web Calculator</a>
        </div>
      </div>

      <div class="u-card" style="margin-top:20px;">
        <span class="u-badge-offline" style="align-self:flex-start;margin-bottom:10px;">November 27, 2026 • Website &amp; Free Calculators</span>
        <h2>Unified US Financial Engine &amp; Official Whatnot Rolling 4-Week Tiers</h2>
        <ul class="u-list" style="margin-bottom:0;">
          <li>Unified all pallet calculators across Homepage, <code>/free</code>, <code>/tools/pallet-bid-calculator/</code>, and <code>/embed/pallet-calc</code> onto one shared calculation model (<code>marketplace-fees.js</code>).</li>
          <li>Corrected ROI and Maximum Bid formulas to include freight, buyer's premium, damage allowance, and unsold inventory in Total Invested Capital without double counting.</li>
          <li>Replaced flat Whatnot fee estimates with Whatnot's official US rolling 4-week commission tiers (Standard through Tier 6, updated Nov 25, 2026), exact eligibility controls for the limited-time $1,500 high-value order promotion (Comics &amp; Anime, Toys &amp; Hobbies, Coins &amp; Money, Trading Card Games, Entertainment Cards, Bags &amp; Accessories, Jewelry &amp; Watches, and the 7 Sports Singles subcategories—explicitly excluding Sports breaks and Surprise Products), and separate 2.9% + $0.30 payment processing on total buyer payment.</li>
          <li>Published independently verified SHA-256 verification checksums and exact Windows PowerShell verification commands for all six Windows x64 installers in the <a href="/support">Support &amp; Onboarding Hub</a>.</li>
          <li>Standardized refund and multi-PC commercial license terms across the entire site to one consistent 30-day technical compatibility refund policy and clear licensee-owned PC scope.</li>
        </ul>
      </div>

      <div class="u-card" style="margin-top:20px;">
        <span class="u-badge-subtle" style="align-self:flex-start;margin-bottom:10px;">November 2026 • Current Desktop Releases</span>
        <h2>Current Windows x64 Desktop Versions</h2>
        <div class="u-table-wrap">
          <table class="u-table" aria-label="Current desktop software versions">
            <thead><tr><th>Utility</th><th>Current Version</th><th>Installer File</th><th>Key Highlights</th></tr></thead>
            <tbody>
              <tr><td><a href="/cutflow-pro">CutFlow Pro</a></td><td>v1.0</td><td><code>CutFlow-Pro-Setup-1.0.0-x64.exe</code></td><td>Local FFmpeg silence detection (-35 dB default), 0.08s breath padding, -14 LUFS loudness normalization, pure-Python WAV fallback.</td></tr>
              <tr><td><a href="/clipbounty-studio">ClipBounty Studio</a></td><td>v1.0</td><td><code>ClipBounty-Pro-Setup-1.0.0-x64.exe</code></td><td>9:16 split-screen vertical stacking, burned caption styles, FFmpeg local rendering, optional BYO OpenAI/Groq API hooks.</td></tr>
              <tr><td><a href="/palletprofit-pro">PalletProfit Pro</a></td><td>v1.1.1</td><td><code>PalletProfit-Pro-Setup-1.1.1-x64.exe</code></td><td>Auto column detection for B-Stock/Amazon/BULQ CSVs, condition classification, optional public Google Sheets URL fetch, scrubbed CSV export.</td></tr>
              <tr><td><a href="/showbuilder-pro">ShowBuilder Pro</a></td><td>v1.0</td><td><code>ShowBuilder-Pro-Setup-1.0.0-x64.exe</code></td><td>USB/Bluetooth HID barcode scanning, built-in local UPC/ASIN catalog &amp; profile storage, Whatnot Seller Hub &amp; eBay bulk CSV export.</td></tr>
              <tr><td><a href="/datascrubber-pro">DataScrubber Pro</a></td><td>v1.0</td><td><code>DataScrubber-Pro-Setup-1.0.0-x64.exe</code></td><td>100% offline CSV/TSV deduplication, email syntax filter, name/company/phone normalization, split CLEAN + REJECTED audit CSV exports.</td></tr>
              <tr><td><a href="/agencypixel-hunter">AgencyPixel Hunter Pro</a></td><td>v2.4.0</td><td><code>AgencyPixel-Hunter-Pro-Setup-2.4.0.exe</code></td><td>Multi-threaded local Windows HTTP/HTTPS scanner detecting Meta, TikTok, GA4, GTM, Shopify, WordPress, Wix, Squarespace, Webflow, HubSpot + public contacts.</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </section>
</main>
""" + render_footer()
    (DOCS / "updates.html").write_text(updates_html, encoding="utf-8")

    # 3. /about
    about_html = render_head(
        title=f"About {BRAND_NAME} — Independent Windows Software Studio",
        description="Learn about GetApexLocal.com: why we build focused, one-time-priced Windows desktop utilities for video creators, resellers, and data/agency operators.",
        canonical_path="/about"
    ) + render_header("about") + f"""
<main id="main-content">
  <section class="u-section" style="padding-top:42px;">
    <div class="u-container-narrow">
      <nav class="u-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <span aria-current="page">About</span></nav>
      <span class="u-eyebrow">Independent Windows Software Studio</span>
      <h1>About GetApexLocal</h1>
      <p class="lead">GetApexLocal builds focused Windows 10 and Windows 11 desktop utilities sold under straightforward one-time commercial licenses—no mandatory monthly subscriptions or artificial usage credits.</p>
      <div class="u-card" style="margin-top:24px;border-color:rgba(16,185,129,0.38);">
        <span class="u-badge-offline" style="align-self:flex-start;margin-bottom:10px;">{escape(CHROME_EXTENSION['updated'])} • Chrome Web Store Release</span>
        <h2>{escape(CHROME_EXTENSION['name'])} v{escape(CHROME_EXTENSION['version'])} Live on Chrome Web Store</h2>
        <ul class="u-list" style="margin-bottom:12px;">
          <li>Published the free Manifest V3 Chrome extension (<a data-extension="pallet-max-bid" href="{CHROME_EXTENSION['cws_url']}" target="_blank" rel="noopener">{escape(CHROME_EXTENSION['store_title'])}</a>) using the unified GetApexLocal US financial model.</li>
          <li>Requests zero browser permissions (<code>permissions: []</code>, <code>host_permissions: []</code>), makes zero external network requests, and persists calculator inputs locally on your device with a one-click Reset button.</li>
          <li>Supports eBay US Standard, Whatnot US (all 6 categories &times; 7 rolling 4-week tiers + 2.9% + $0.30 processing), Poshmark US, Mercari US, and Custom fee schedules alongside a full Line-Item Breakdown tab.</li>
        </ul>
        <div class="u-btn-row">
          <a class="u-btn u-btn-primary u-btn-sm" data-extension="pallet-max-bid" href="{CHROME_EXTENSION['cws_url']}" target="_blank" rel="noopener">View on Chrome Web Store &rarr;</a>
          <a class="u-btn u-btn-secondary u-btn-sm" href="/tools/pallet-bid-calculator/">Open Web Calculator</a>
        </div>
      </div>

      <div class="u-card" style="margin-top:20px;">
        <h2>Our Engineering Principles</h2>
        <ul class="u-list">
          <li><strong>Solve one workflow cleanly:</strong> Each utility targets a repetitive bottleneck—silence removal, 9:16 split-screen rendering, liquidation manifest cleaning, Whatnot/eBay CSV prep, CSV deduplication, or prospect pixel scanning—without bloated enterprise overhead.</li>
          <li><strong>Local control by default:</strong> Five of our six desktop tools run their core processing offline on your Windows machine. Where internet access is required (such as AgencyPixel Hunter scanning target websites), we state that clearly up front.</li>
          <li><strong>Honest capabilities and limits:</strong> Every product page documents exact supported file formats, hardware requirements, and known limitations before you buy.</li>
          <li><strong>Transparent pricing:</strong> Buy a single tool ($39–$59) or save ${BUNDLE_SAVINGS} with the Complete 6-Product Toolkit (${BUNDLE_PRICE} vs. ${INDIVIDUAL_TOTAL} individually).</li>
        </ul>
        <div class="u-btn-row" style="margin-top:18px;">
          <a class="u-btn u-btn-primary u-btn-sm" href="/#products">Explore All 6 Utilities</a>
          <a class="u-btn u-btn-secondary u-btn-sm" href="/support">Support &amp; Documentation</a>
          <a class="u-btn u-btn-ghost u-btn-sm" href="/contact">Contact Us</a>
        </div>
      </div>
    </div>
  </section>
</main>
""" + render_footer()
    (DOCS / "about.html").write_text(about_html, encoding="utf-8")

    # 4. /contact (with working client-side validation & clean mailto fallback)
    contact_html = render_head(
        title=f"Contact Support & Licensing Inquiries | {BRAND_NAME}",
        description="Contact GetApexLocal for Windows software technical support, 30-day technical compatibility refund requests, bundle upgrade credits, or affiliate partner inquiries.",
        canonical_path="/contact"
    ) + render_header("contact") + f"""
<main id="main-content">
  <section class="u-section" style="padding-top:42px;">
    <div class="u-container-narrow">
      <nav class="u-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <span aria-current="page">Contact</span></nav>
      <span class="u-eyebrow">Direct Support</span>
      <h1>Contact GetApexLocal</h1>
      <p class="lead">Need help installing a utility, requesting a bundle upgrade credit, or submitting a 30-day technical compatibility refund request? Reach us directly by email.</p>

      <div class="u-grid-2" style="margin-top:24px;">
        <div class="u-card">
          <h2>Direct Email Support</h2>
          <p><strong>Support Email:</strong> <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a></p>
          <p style="font-size:0.92rem;">For faster troubleshooting, please include:</p>
          <ul class="u-list" style="margin-bottom:14px;">
            <li>Your Gumroad order receipt number or purchase email</li>
            <li>The utility name and version (e.g., CutFlow Pro v1.0)</li>
            <li>Windows version (Windows 10 or 11) and exact error message or screenshot</li>
          </ul>
          <p class="muted" style="font-size:0.86rem;margin:0;">Before emailing, you can also check our <a href="/support">Installation &amp; Troubleshooting Guide</a>.</p>
        </div>
        <div class="u-card">
          <h2>Compose a Support Request</h2>
          <form id="supportForm" novalidate>
            <div class="u-field" style="margin-bottom:12px;">
              <label for="c_topic">Topic</label>
              <select id="c_topic" required>
                <option value="Technical Support / Installation">Technical Support / Installation</option>
                <option value="30-Day Technical Compatibility Refund">30-Day Technical Compatibility Refund</option>
                <option value="Bundle Upgrade Credit">Bundle Upgrade Credit (Individual to All-6 Toolkit)</option>
                <option value="Bug Report / Feature Feedback">Bug Report / Feature Feedback</option>
                <option value="Affiliate / Partner Inquiry">Affiliate / Partner Inquiry</option>
              </select>
            </div>
            <div class="u-field" style="margin-bottom:12px;">
              <label for="c_email">Your Email Address</label>
              <input id="c_email" type="email" required placeholder="you@example.com" autocomplete="email">
            </div>
            <div class="u-field" style="margin-bottom:12px;">
              <label for="c_order">Gumroad Order ID (Optional)</label>
              <input id="c_order" type="text" placeholder="e.g., GR-123456">
            </div>
            <div class="u-field" style="margin-bottom:14px;">
              <label for="c_msg">Message</label>
              <textarea id="c_msg" rows="4" required placeholder="Describe your question, Windows version, or error details..."></textarea>
            </div>
            <div id="c_err" class="u-error-box" role="alert" style="margin-top:0;margin-bottom:12px;"></div>
            <button type="submit" class="u-btn u-btn-primary u-btn-block">Open Pre-Filled Email in Mail Client &rarr;</button>
            <p class="muted" style="font-size:0.8rem;margin:10px 0 0;">This composer validates your message locally in your browser and opens your default mail app addressed to <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a> (if you use webmail, email us directly).</p>
          </form>
        </div>
      </div>
    </div>
  </section>
</main>
<script>
document.getElementById('supportForm').addEventListener('submit', function(e) {{
  e.preventDefault();
  var email = (document.getElementById('c_email').value || '').trim();
  var topic = document.getElementById('c_topic').value;
  var order = (document.getElementById('c_order').value || '').trim();
  var msg = (document.getElementById('c_msg').value || '').trim();
  var err = document.getElementById('c_err');
  var errs = [];
  if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)) errs.push('Please enter a valid email address.');
  if (msg.length < 10) errs.push('Please enter at least 10 characters describing your request.');
  if (errs.length) {{
    err.textContent = errs.join(' ');
    err.classList.add('visible');
    return;
  }}
  err.classList.remove('visible');
  if (window.ApexAnalytics) window.ApexAnalytics.trackSupportRequest('contact_form', topic);
  var body = 'From: ' + email + '\\nOrder ID: ' + (order || 'N/A') + '\\n\\n' + msg;
  window.location.href = 'mailto:{SUPPORT_EMAIL}?subject=' + encodeURIComponent('[GetApexLocal] ' + topic) + '&body=' + encodeURIComponent(body);
}});
</script>
""" + render_footer()
    (DOCS / "contact.html").write_text(contact_html, encoding="utf-8")

    # 5. /terms (Unified 30-Day Technical Compatibility Refund Policy)
    terms_html = render_head(
        title=f"Terms of Service, License & 30-Day Refund Policy | {BRAND_NAME}",
        description="Commercial license terms, Windows 10/11 system requirements, lifetime minor update policy, and unified 30-day technical compatibility refund policy for GetApexLocal.",
        canonical_path="/terms"
    ) + render_header("terms") + f"""
<main id="main-content">
  <section class="u-section" style="padding-top:42px;">
    <div class="u-container-narrow">
      <nav class="u-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <span aria-current="page">Terms &amp; Refund Policy</span></nav>
      <article class="u-card" style="padding:32px;">
        <h1>Terms of Service, Commercial License &amp; Refund Policy</h1>
        <p class="muted" style="font-family:var(--font-mono);font-size:0.84rem;">Last Updated: {LAST_UPDATED} • Publisher: {DOMAIN_NAME}</p>

        <h2>1. Perpetual Multi-PC Commercial Software License</h2>
        <p>Upon completing a one-time purchase of any GetApexLocal Windows desktop utility (CutFlow Pro, ClipBounty Studio, PalletProfit Pro, ShowBuilder Pro, DataScrubber Pro, AgencyPixel Hunter Pro, or the Complete 6-Product Toolkit), you receive a perpetual, non-exclusive, royalty-free, non-transferable commercial license:</p>
        <ul class="u-list">
          <li><strong>Permitted Licensee &amp; Multi-PC Use:</strong> The purchased license covers the individual purchaser or purchasing business ("Licensee") to install and run the software across multiple 64-bit Windows 10 and Windows 11 PCs owned or controlled by that same Licensee for personal or commercial client work.</li>
          <li><strong>Explicit Restrictions (No Third-Party Sharing):</strong> Multi-PC coverage applies strictly to machines owned or controlled by the purchasing individual or business. You may not redistribute, resell, sublicense, publicly mirror, or share installers, downloads, or license access with unrelated individuals, unrelated businesses, or third parties.</li>
        </ul>

        <h2>2. Perpetual Ownership &amp; Update Policy</h2>
        <p>Your one-time purchase never expires and requires no recurring subscription. Ownership includes free minor updates and bug fixes for your purchased major version (for example, all v1.x updates for v1 utilities and all v2.x updates for AgencyPixel Hunter Pro v2), delivered through your Gumroad library and logged at <a href="/updates">/updates</a>.</p>

        <h2>3. {REFUND_POLICY_TITLE}</h2>
        <p>{escape(REFUND_POLICY_SUMMARY)}</p>
        <ul class="u-list">
          <li><strong>Eligibility Window:</strong> 30 calendar days from the original Gumroad purchase date.</li>
          <li><strong>Supported Environment:</strong> 64-bit Windows 10 or Windows 11 meeting the documented RAM, storage, FFmpeg, or internet requirements listed on the product page.</li>
          <li><strong>Covered Scope:</strong> Verified product installation, launch, or documented-feature compatibility defects on a supported Windows 10/11 PC that our support team is unable to resolve after being given an opportunity to troubleshoot.</li>
          <li><strong>How to Request:</strong> Email <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a> within 30 calendar days of purchase with your Gumroad receipt ID and error details/screenshots. When a covered defect cannot be resolved under this policy, we issue a full 100% refund through Gumroad.</li>
        </ul>

        <h2>4. Accurate Networking &amp; Calculator Disclaimers</h2>
        <p>Five utilities execute core workflows locally offline; AgencyPixel Hunter Pro requires an active internet connection to fetch and inspect target websites. All ROI, pallet max-bid, and marketplace fee calculators on GetApexLocal.com provide estimates based on user-entered assumptions and publicly documented US fee schedules—always verify live marketplace rates, freight quotes, and applicable outreach laws (such as CAN-SPAM and GDPR) independently.</p>

        <h2>5. Affiliate Program Terms</h2>
        <p>Authorized affiliates earn 50% commission on referred sales via Gumroad Affiliates subject to honest representation (no self-referrals, no fabricated metrics, and no trademark brand-bidding).</p>
      </article>
    </div>
  </section>
</main>
""" + render_footer()
    (DOCS / "terms.html").write_text(terms_html, encoding="utf-8")

    # 6. /privacy-policy
    privacy_html = render_head(
        title=f"Privacy Policy | {BRAND_NAME}",
        description="Privacy policy for GetApexLocal.com Windows desktop utilities. Local file handling, Gumroad payment processing, and minimal GA4 analytics disclosures.",
        canonical_path="/privacy-policy"
    ) + render_header("privacy") + f"""
<main id="main-content">
  <section class="u-section" style="padding-top:42px;">
    <div class="u-container-narrow">
      <nav class="u-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <span aria-current="page">Privacy Policy</span></nav>
      <article class="u-card" style="padding:32px;">
        <h1>Privacy Policy</h1>
        <p class="muted" style="font-family:var(--font-mono);font-size:0.84rem;">Last Updated: 2026-12-10 • Publisher: {DOMAIN_NAME}</p>
        <h2>1. Desktop Software Data Handling</h2>
        <p>GetApexLocal desktop utilities do not collect telemetry, do not require an account login, and do not upload your videos, liquidation manifests, or lead CSV files to GetApexLocal servers. Specifically:</p>
        <ul class="u-list">
          <li><strong>100% Offline Apps:</strong> CutFlow Pro and DataScrubber Pro perform zero background network calls.</li>
          <li><strong>Offline Core with Optional User-Triggered Lookups:</strong> ClipBounty Studio (optional BYO OpenAI/Groq API key) and PalletProfit Pro (optional public Google Sheets URL fetch) only contact third-party services if you explicitly use those optional features; ShowBuilder Pro uses a built-in local UPC/ASIN catalog and local Windows profile storage rather than querying external cloud barcode databases.</li>
          <li><strong>Direct Local Web Scanner:</strong> AgencyPixel Hunter Pro connects directly from your Windows PC to the public target websites you provide in your CSV/TXT list; your input lists and enriched exports stay solely on your local storage.</li>
        </ul>
        <h2>2. Browser Calculators &amp; Chrome Extension</h2>
        <p>All interactive calculators on GetApexLocal.com execute strictly client-side in your web browser. Numbers or text you enter are never sent to our servers. Our free Chrome Web Store extension (<a data-extension="pallet-max-bid" href="{CHROME_EXTENSION['cws_url']}" target="_blank" rel="noopener">{escape(CHROME_EXTENSION['store_title'])}</a>) requests zero browser permissions, does not collect or transmit user data, and stores calculator inputs locally in browser storage on your device.</p>
        <h2>3. Website Analytics &amp; Checkout</h2>
        <p>GetApexLocal.com uses Google Analytics 4 (with IP anonymization enabled) to measure page views, free-tool engagement, and outbound checkout button clicks. Payments, billing details, VAT/sales tax, and download delivery are processed exclusively by Gumroad under <a href="https://gumroad.com/privacy" target="_blank" rel="noopener">Gumroad's Privacy Policy</a>. We do not collect or store payment card numbers.</p>
        <h2>4. Email Communications &amp; Consent</h2>
        <p>We only reply to support emails you send us. Product release notifications are sent via Gumroad solely in accordance with your Gumroad buyer notification settings. We do not sell email lists or send unsolicited marketing emails.</p>
        <h2>5. Contact</h2>
        <p>Privacy questions or data deletion requests: <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>.</p>
      </article>
    </div>
  </section>
</main>
""" + render_footer()
    (DOCS / "privacy-policy.html").write_text(privacy_html, encoding="utf-8")

    # 7. /partners (Honest 50% Gumroad Affiliate Program — zero exaggerated reply-rate claims)
    partner_rows = "".join(
        f'<tr><td><strong>{escape(p["name"])}</strong></td><td class="num">${p["price"]}</td><td class="num" style="color:var(--emerald-text);font-weight:700;">${p["price"]*0.5:.2f}</td></tr>'
        for p in PRODUCTS
    )
    partners_html = render_head(
        title=f"Affiliate Partner Program (50% Commission via Gumroad) | {BRAND_NAME}",
        description="Earn 50% commission promoting practical one-time-priced Windows utilities from GetApexLocal via Gumroad Affiliates. Transparent payouts and real UI product demos.",
        canonical_path="/partners"
    ) + render_header("partners") + f"""
<main id="main-content">
  <section class="u-section" style="padding-top:42px;">
    <div class="u-container">
      <nav class="u-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <span aria-current="page">Affiliates</span></nav>
      <span class="u-eyebrow">Gumroad Affiliate Program • 50% Revenue Share</span>
      <h1>Partner With GetApexLocal (50% Commission)</h1>
      <p class="lead" style="max-width:740px;">Recommend practical, one-time-priced Windows desktop utilities to video creators, liquidation resellers, and agency operators. Affiliates earn 50% per referred sale tracked and paid directly through Gumroad.</p>
      <div class="u-btn-row" style="margin-top:20px;">
        <a class="u-btn u-btn-primary" data-product="affiliate" href="{AFFILIATE_URL}" target="_blank" rel="noopener">Apply via Gumroad Affiliates &rarr;</a>
        <a class="u-btn u-btn-secondary" href="/#demos">Inspect Real Product Demos &amp; UI &rarr;</a>
      </div>

      <div class="u-grid-2" style="margin-top:36px;align-items:start;">
        <div>
          <h2>Commission Breakdown (50% Per Sale)</h2>
          <div class="u-table-wrap">
            <table class="u-table" aria-label="Affiliate 50 percent commission payout table">
              <thead><tr><th>Product</th><th class="num">Customer Price</th><th class="num">50% Affiliate Share (Gross)</th></tr></thead>
              <tbody>
                {partner_rows}
                <tr style="background:rgba(16,185,129,0.08);">
                  <td><strong>Complete 6-Product Toolkit</strong></td>
                  <td class="num"><strong>${BUNDLE_PRICE}</strong></td>
                  <td class="num" style="color:var(--emerald-text);font-weight:800;"><strong>${BUNDLE_PRICE*0.5:.2f}</strong></td>
                </tr>
              </tbody>
            </table>
          </div>
          <p class="muted" style="font-size:0.84rem;">Note: Gumroad deducts standard payment processing fees according to Gumroad's affiliate payout terms before net disbursement.</p>
        </div>
        <div class="u-card">
          <h2>Partner Guidelines (Honest Promotion)</h2>
          <ul class="u-list">
            <li>Describe each utility accurately using verified capabilities (e.g., note Windows 10/11 64-bit requirement and that AgencyPixel Hunter requires internet to scan websites).</li>
            <li>Do not promise guaranteed income, guaranteed viral reach, or guaranteed outreach reply rates.</li>
            <li>Disclose affiliate links clearly in accordance with FTC guidelines.</li>
            <li>No self-referrals, cookie stuffing, or bidding on GetApexLocal brand keywords.</li>
          </ul>
          <a class="u-btn u-btn-primary u-btn-block" data-product="affiliate" href="{AFFILIATE_URL}" target="_blank" rel="noopener">Join on Gumroad Affiliates &rarr;</a>
        </div>
      </div>
    </div>
  </section>
</main>
""" + render_footer()
    (DOCS / "partners.html").write_text(partners_html, encoding="utf-8")

    # 8. 404.html (noindex, clean navigation recovery)
    notfound_html = render_head(
        title=f"Page Not Found (404) | {BRAND_NAME}",
        description="The page you requested could not be found on GetApexLocal.com. Explore all six Windows utilities, free browser calculators, or support documentation.",
        canonical_path="/404",
        robots="noindex, follow"
    ) + render_header("") + f"""
<main id="main-content">
  <section class="u-section" style="padding-top:64px;text-align:center;">
    <div class="u-container-narrow">
      <span class="u-eyebrow">Error 404</span>
      <h1>Page Not Found</h1>
      <p class="lead">That URL does not exist or may have moved. Use the links below to jump directly to our Windows utilities, free browser calculators, or support hub.</p>
      <div class="u-btn-row" style="justify-content:center;margin-top:24px;">
        <a class="u-btn u-btn-primary" href="/">Go to Homepage</a>
        <a class="u-btn u-btn-secondary" href="/free">Open Free Calculators</a>
        <a class="u-btn u-btn-ghost" href="/support">Support &amp; Docs</a>
      </div>
    </div>
  </section>
</main>
""" + render_footer()
    (DOCS / "404.html").write_text(notfound_html, encoding="utf-8")
    print("Built support.html, updates.html, about.html, contact.html, terms.html, privacy-policy.html, partners.html, 404.html")


if __name__ == "__main__":
    build_free_tools_hub()
    build_dedicated_calculators()
    build_retention_and_core_pages()
