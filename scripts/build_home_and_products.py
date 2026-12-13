# -*- coding: utf-8 -*-
"""Builds docs/index.html and all 6 product pages from site_data.py."""
from pathlib import Path
from html import escape
import sys
sys.path.insert(0, str(Path(__file__).parent))
from site_data import (
    SITE_URL, BRAND_NAME, SUPPORT_EMAIL, BUNDLE_PRICE, INDIVIDUAL_TOTAL,
    BUNDLE_SAVINGS, BUNDLE_URL, REFUND_POLICY_TITLE, REFUND_POLICY_SUMMARY,
    LICENSE_SUMMARY_SHORT, CHROME_EXTENSION, PRODUCTS, PRODUCTS_BY_ID,
    AUDIENCES, LAST_UPDATED, render_head, render_header, render_footer,
    render_chrome_extension_card
)

DOCS = Path(__file__).resolve().parent.parent / "docs"
PROTECTED_CUSTOM_SLUGS = {"palletprofit-pro", "showbuilder-pro"}

def render_product_card(p):
    feats = "".join(f"<li>{escape(f)}</li>" for f in p["what_it_does"][:4])
    return f"""<article class="u-card">
  <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:12px;flex-wrap:wrap;">
    <span class="u-badge-subtle">{escape(p['workflow_label'])}</span>
    <span class="{p['network_class']}">{escape(p['network_badge'])}</span>
  </div>
  <div class="u-card-media" role="button" tabindex="0"
       aria-label="Inspect full {escape(p['name'])} interface screenshot"
       onclick="openUiLightbox('{p['screenshot']}', '{escape(p['name'])}', '{escape(p['version'])}', '{escape(p['tagline'])}', '{p['gumroad_url']}', 'Buy {escape(p['name'])} (${p['price']})')"
       onkeydown="if(event.key==='Enter'||event.key===' '){{event.preventDefault();this.click();}}">
    <img src="{p['screenshot']}" alt="{escape(p['screenshot_alt'])}" loading="lazy" decoding="async" width="1536" height="960">
    <span class="u-zoom-hint">Inspect UI</span>
  </div>
  <h3><a href="/{p['slug']}" style="color:#fff;">{escape(p['name'])} <span class="muted" style="font-size:0.82rem;font-weight:600;">{escape(p['version'])}</span></a></h3>
  <p style="font-size:0.93rem;">{escape(p['short_desc'])}</p>
  <ul class="u-list">{feats}</ul>
  <p style="margin-bottom:14px;"><a href="/{p['slug']}" style="font-weight:700;font-size:0.9rem;">Read full specs, requirements &amp; limitations &rarr;</a></p>
  <div class="u-card-footer">
    <div>
      <span class="u-price">${p['price']}</span>
      <span class="u-price-note">One-time Windows license</span>
    </div>
    <a class="u-btn u-btn-primary u-btn-sm" data-product="{p['id']}" href="{p['gumroad_url']}" target="_blank" rel="noopener">Buy on Gumroad &rarr;</a>
  </div>
</article>"""

def build_homepage():
    jsonld = [
        {
            "@type": "Organization",
            "@id": f"{SITE_URL}/#organization",
            "name": BRAND_NAME,
            "url": f"{SITE_URL}/",
            "logo": f"{SITE_URL}/favicon.svg",
            "email": SUPPORT_EMAIL
        },
        {
            "@type": "WebSite",
            "@id": f"{SITE_URL}/#website",
            "url": f"{SITE_URL}/",
            "name": f"{BRAND_NAME} — Practical Windows Desktop Software",
            "publisher": {"@id": f"{SITE_URL}/#organization"}
        },
        {
            "@type": "ItemList",
            "name": "GetApexLocal Windows Desktop Software Suite",
            "numberOfItems": 7,
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx + 1,
                    "item": {
                        "@type": "SoftwareApplication",
                        "name": p["name"],
                        "operatingSystem": "Windows 10, Windows 11",
                        "applicationCategory": "BusinessApplication",
                        "url": f"{SITE_URL}/{p['slug']}",
                        "offers": {
                            "@type": "Offer",
                            "price": f"{p['price']}.00",
                            "priceCurrency": "USD",
                            "availability": "https://schema.org/InStock",
                            "url": p["gumroad_url"]
                        }
                    }
                } for idx, p in enumerate(PRODUCTS)
            ] + [{
                "@type": "ListItem",
                "position": 7,
                "item": {
                    "@type": "Product",
                    "name": "Complete 6-Product Windows Toolkit",
                    "url": f"{SITE_URL}/#toolkit",
                    "offers": {
                        "@type": "Offer",
                        "price": f"{BUNDLE_PRICE}.00",
                        "priceCurrency": "USD",
                        "availability": "https://schema.org/InStock",
                        "url": BUNDLE_URL
                    }
                }
            }]
        }
    ]

    audience_sections = []
    for aud in AUDIENCES:
        cards = "\n".join(render_product_card(PRODUCTS_BY_ID[pid]) for pid in aud["products"])
        audience_sections.append(f"""<div id="audience-{aud['id']}" style="margin-bottom:44px;scroll-margin-top:88px;">
  <div style="display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:12px;margin-bottom:18px;border-bottom:1px solid var(--border);padding-bottom:12px;">
    <div>
      <h3 style="font-size:1.45rem;margin-bottom:4px;">{escape(aud['title'])}</h3>
      <p class="muted" style="margin:0;font-size:0.95rem;">{escape(aud['subtitle'])}</p>
    </div>
    <span class="u-badge-subtle">{escape(aud['group_badge'])}</span>
  </div>
  <div class="u-grid-2">
    {cards}
  </div>
</div>""")

    demo_tabs = []
    demo_panels = []
    for i, p in enumerate(PRODUCTS):
        active_cls = "u-btn-accent" if i == 0 else "u-btn-secondary"
        disp = "block" if i == 0 else "none"
        demo_tabs.append(
            f'<button type="button" class="u-btn u-btn-sm {active_cls}" role="tab" '
            f'aria-selected="{"true" if i == 0 else "false"}" data-demo-tab="{p["id"]}" '
            f'onclick="switchDemoTab(\'{p["id"]}\')">{escape(p["name"])}</button>'
        )
        demo_panels.append(f"""<div class="demo-panel-item" id="demo-panel-{p['id']}" style="display:{disp};">
  <div class="u-grid-2" style="align-items:center;">
    <div class="u-video-shell">
      <video controls preload="metadata" playsinline poster="{p['screenshot']}" data-product="{p['id']}">
        <source src="{p['demo_video']}" type="video/mp4">
        Your browser does not support HTML5 video playback.
      </video>
    </div>
    <div>
      <span class="{p['network_class']}" style="margin-bottom:10px;">{escape(p['network_badge'])}</span>
      <h3>{escape(p['name'])} ({escape(p['version'])})</h3>
      <p>{escape(p['tagline'])}</p>
      <p style="font-size:0.92rem;"><strong>Inputs:</strong> {escape(p['inputs'])}</p>
      <p style="font-size:0.92rem;"><strong>Outputs:</strong> {escape(p['outputs'])}</p>
      <div class="u-btn-row" style="margin-top:16px;">
        <a class="u-btn u-btn-primary u-btn-sm" data-product="{p['id']}" href="{p['gumroad_url']}" target="_blank" rel="noopener">Buy {escape(p['name'])} (${p['price']})</a>
        <a class="u-btn u-btn-secondary u-btn-sm" href="/{p['slug']}">Full Specifications &rarr;</a>
      </div>
    </div>
  </div>
</div>""")

    checksum_rows = "".join(
        f'<tr><td><strong>{escape(p["name"])}</strong> ({escape(p["version"])})</td>'
        f'<td>{escape(p["network_badge"])}</td>'
        f'<td><code>{escape(p["installer_file"])}</code> ({escape(p["installer_size"])})</td>'
        f'<td><code style="font-size:0.76rem;word-break:break-all;">{p["installer_sha256"]}</code></td></tr>'
        for p in PRODUCTS
    )

    pricing_rows = "".join(
        f'<tr><td><a href="/{p["slug"]}" style="color:#fff;font-weight:700;">{escape(p["name"])}</a></td>'
        f'<td>{escape(p["workflow_label"])}</td>'
        f'<td>{escape(p["network_badge"])}</td>'
        f'<td class="num">${p["price"]}</td>'
        f'<td class="num">Included</td></tr>'
        for p in PRODUCTS
    )

    extra_head = """<script defer src="/assets/js/marketplace-fees.js"></script>
  <script defer src="/assets/js/pallet-ui.js"></script>"""

    html = render_head(
        title="Practical Windows Desktop Software (One-Time Pricing) | GetApexLocal",
        description="Six practical Windows 10/11 desktop utilities for video creators, resellers, and data/agency teams. One-time commercial licenses ($39-$59) or All-6 Toolkit ($179). No mandatory subscriptions.",
        canonical_path="/",
        extra_head=extra_head,
        jsonld_graph=jsonld
    ) + render_header("products") + f"""
<main id="main-content">
  <!-- HERO -->
  <section class="u-section" style="padding-top:52px;padding-bottom:44px;">
    <div class="u-container">
      <div class="u-grid-2" style="align-items:center;gap:36px;">
        <div>
          <span class="u-eyebrow">Windows 10 &amp; 11 Desktop Utilities • Commercial Licenses</span>
          <h1>Practical Windows software.<br>One-time pricing.<br>No mandatory subscriptions.</h1>
          <p class="lead">
            Six focused desktop utilities built for video creators, liquidation resellers, and data/agency operators. Pay once on Gumroad, run locally on your Windows PC, and keep your files under your own control.
          </p>
          <div class="u-btn-row" style="margin-top:22px;">
            <a class="u-btn u-btn-primary" href="#products">Explore All 6 Products &darr;</a>
            <a class="u-btn u-btn-secondary" href="/free">Try Free Browser Calculators</a>
          </div>
          <p class="muted" style="font-size:0.86rem;margin-top:16px;margin-bottom:0;">
            Individual tools $39–$59 once • Complete 6-Product Toolkit ${BUNDLE_PRICE} (Save ${BUNDLE_SAVINGS}) • {REFUND_POLICY_TITLE}
          </p>
        </div>
        <div>
          <div class="u-card" style="padding:14px;">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;padding:0 4px;">
              <span style="font-weight:700;font-size:0.88rem;color:#fff;">Real Windows Desktop Interface — CutFlow Pro v1.0</span>
              <span class="u-badge-offline">100% Offline</span>
            </div>
            <div class="u-card-media" style="margin-bottom:12px;" role="button" tabindex="0"
                 onclick="openUiLightbox('/assets/media/cutflow-hero-windows-v2.webp', 'CutFlow Pro', 'v1.0', 'Local silence removal and -14 LUFS audio leveling on Windows.', 'https://apexlocallabs.gumroad.com/l/cutflow-pro', 'Buy CutFlow Pro ($49)')"
                 onkeydown="if(event.key==='Enter'||event.key===' '){{event.preventDefault();this.click();}}">
              <img src="/assets/media/cutflow-hero-windows-v2.webp" alt="CutFlow Pro Windows desktop software interface" width="1536" height="960" fetchpriority="high" decoding="async">
              <span class="u-zoom-hint">Click to inspect UI</span>
            </div>
            <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;padding:0 4px;">
              <span class="muted" style="font-size:0.84rem;">Five utilities run core workflows offline; AgencyPixel Hunter requires internet to scan target URLs.</span>
              <a href="#demos" style="font-size:0.86rem;font-weight:700;">Watch all 6 demos &darr;</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- THREE AUDIENCE ENTRY POINTS -->
  <section class="u-section u-section-alt" style="padding:36px 0;" aria-label="Choose your workflow">
    <div class="u-container">
      <div class="u-grid-3">
        <a href="#audience-video" class="u-card" style="text-decoration:none;">
          <span class="u-eyebrow" style="align-self:flex-start;">01 • Video Creation</span>
          <h3>CutFlow Pro &amp; ClipBounty Studio</h3>
          <p style="font-size:0.92rem;margin-bottom:12px;">Automate silence cutting, -14 LUFS loudness leveling, and 9:16 split-screen vertical renders locally via FFmpeg.</p>
          <span style="color:var(--accent);font-weight:700;font-size:0.9rem;margin-top:auto;">Jump to Video Tools ($49 each) &rarr;</span>
        </a>
        <a href="#audience-reselling" class="u-card" style="text-decoration:none;">
          <span class="u-eyebrow" style="align-self:flex-start;">02 • Reselling &amp; Liquidation</span>
          <h3>PalletProfit Pro &amp; ShowBuilder Pro</h3>
          <p style="font-size:0.92rem;margin-bottom:12px;">Scrub liquidation manifest CSVs, calculate safe auction bids, and convert USB barcode scans into Whatnot &amp; eBay CSVs.</p>
          <span style="color:var(--accent);font-weight:700;font-size:0.9rem;margin-top:auto;">Jump to Reseller Tools ($39–$49) &rarr;</span>
        </a>
        <a href="#audience-data-agency" class="u-card" style="text-decoration:none;">
          <span class="u-eyebrow" style="align-self:flex-start;">03 • Data &amp; Agency Work</span>
          <h3>DataScrubber Pro &amp; AgencyPixel Hunter</h3>
          <p style="font-size:0.92rem;margin-bottom:12px;">Deduplicate and normalize 50k+ row CSVs offline, and scan prospect domain lists for ad pixels and CMS stacks.</p>
          <span style="color:var(--accent);font-weight:700;font-size:0.9rem;margin-top:auto;">Jump to Data &amp; Agency Tools ($39–$59) &rarr;</span>
        </a>
      </div>
    </div>
  </section>

  <!-- ALL 6 PRODUCTS GROUPED BY AUDIENCE -->
  <section id="products" class="u-section" style="scroll-margin-top:76px;">
    <div class="u-container">
      <div class="u-section-head">
        <span class="u-eyebrow">Six Focused Windows Utilities</span>
        <h2>Built for one job each. Priced once.</h2>
        <p>Every utility below shows its real Windows interface, exact networking behavior, and direct Gumroad checkout price—no surprise renewal fees or hidden cloud credit tiers.</p>
      </div>
      {"".join(audience_sections)}
    </div>
  </section>

  <!-- REAL PRODUCT DEMONSTRATIONS -->
  <section id="demos" class="u-section u-section-alt" style="scroll-margin-top:76px;">
    <div class="u-container">
      <div class="u-section-head">
        <span class="u-eyebrow">Real Software Captures</span>
        <h2>Watch Short Product Demonstrations</h2>
        <p>Real screen recordings of the actual Windows applications—not fabricated UI mockups. Select any tool below to preview its workflow.</p>
      </div>
      <div class="u-btn-row" role="tablist" aria-label="Product demo switcher" style="margin-bottom:22px;">
        {"".join(demo_tabs)}
      </div>
      <div class="u-card">
        {"".join(demo_panels)}
      </div>
    </div>
  </section>

  <!-- INTERACTIVE PALLET CALCULATOR (UNIFIED ENGINE) -->
  <section id="pallet-calculator" class="u-section" style="scroll-margin-top:76px;">
    <div class="u-container">
      <div class="u-section-head">
        <span class="u-eyebrow">Free Browser Tool Preview</span>
        <h2>Test the Pallet Max-Bid &amp; ROI Calculator</h2>
        <p>Powered by the exact same financial engine used across <a href="/free">/free</a>, <a href="/tools/pallet-bid-calculator/">/tools/pallet-bid-calculator/</a>, and <a href="/ebay-whatnot-fee-calculator">/ebay-whatnot-fee-calculator</a>. Includes Whatnot US 4-week volume tiers and separate payment processing.</p>
      </div>
      <div id="home-pallet-calc"></div>
      <div class="u-btn-row" style="margin-top:18px;">
        <a class="u-btn u-btn-primary u-btn-sm" data-extension="pallet-max-bid" href="{CHROME_EXTENSION['cws_url']}" target="_blank" rel="noopener">Install Free Chrome Extension &rarr;</a>
        <a class="u-btn u-btn-secondary u-btn-sm" href="/free">Open All Free Browser Tools &rarr;</a>
        <a class="u-btn u-btn-ghost u-btn-sm" href="/ebay-whatnot-fee-calculator">Open Whatnot US Tiered Fee Calculator &rarr;</a>
      </div>
      <div style="margin-top:22px;">
        {render_chrome_extension_card("home")}
      </div>
    </div>
  </section>

  <!-- COMPLETE TOOLKIT VS INDIVIDUAL PRICING COMPARISON -->
  <section id="toolkit" class="u-section u-section-alt" style="scroll-margin-top:76px;">
    <div class="u-container">
      <div class="u-section-head">
        <span class="u-eyebrow">Transparent Pricing</span>
        <h2>Buy Individually or Save ${BUNDLE_SAVINGS} with the Complete 6-Product Toolkit</h2>
        <p>Purchase only the single tool you need today ($39–$59), or get all six Windows desktop utilities together for a single ${BUNDLE_PRICE} payment instead of ${INDIVIDUAL_TOTAL} separately.</p>
      </div>
      <div class="u-grid-toolkit" style="align-items:start;">
        <div class="u-table-wrap" style="margin:0;">
          <table class="u-table" aria-label="Individual products vs Complete Toolkit pricing">
            <thead>
              <tr>
                <th>Windows Utility</th>
                <th>Category</th>
                <th>Connectivity</th>
                <th class="num">Individual</th>
                <th class="num">All-6 Toolkit</th>
              </tr>
            </thead>
            <tbody>
              {pricing_rows}
              <tr style="background:rgba(56,189,248,0.08);">
                <td colspan="3"><strong>Total One-Time Cost (Commercial License)</strong></td>
                <td class="num"><strong>${INDIVIDUAL_TOTAL}</strong></td>
                <td class="num" style="color:var(--emerald-text);font-weight:800;"><strong>${BUNDLE_PRICE} (Save ${BUNDLE_SAVINGS})</strong></td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="u-card" style="border-color:rgba(245,158,11,0.5);">
          <span class="u-badge-offline" style="align-self:flex-start;margin-bottom:12px;">Complete 6-Product Suite</span>
          <h3>Complete Windows Toolkit — ${BUNDLE_PRICE} Once</h3>
          <p style="font-size:0.94rem;">All six utilities delivered immediately in your Gumroad library, plus free minor updates for your purchased major version and commercial license coverage across multiple Windows 10/11 PCs owned or controlled by the purchaser or purchasing business.</p>
          <ul class="u-list">
            <li>Save ${BUNDLE_SAVINGS} compared to buying all 6 tools individually (${INDIVIDUAL_TOTAL} total)</li>
            <li>One-time payment via Gumroad — zero recurring monthly fees</li>
            <li>All 6 Windows 10/11 (64-bit) installers with independently verified SHA-256 checksums</li>
            <li>{REFUND_POLICY_TITLE}</li>
            <li>Already bought 1 or more tools? Email <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a> with your Gumroad receipt(s) for an individually calculated bundle upgrade credit</li>
          </ul>
          <div class="u-btn-row" style="margin-top:10px;">
            <a class="u-btn u-btn-primary u-btn-block" data-product="bundle" href="{BUNDLE_URL}" target="_blank" rel="noopener">Get Complete 6-Tool Toolkit (${BUNDLE_PRICE}) &rarr;</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- TRUST, SECURITY & WINDOWS INSTALLER VERIFICATION -->
  <section id="trust" class="u-section">
    <div class="u-container">
      <div class="u-section-head">
        <span class="u-eyebrow">Security, Privacy &amp; Transparency</span>
        <h2>Clear Networking Behavior &amp; Verifiable Windows Installers</h2>
        <p>We publish exact networking disclosures and SHA-256 file hashes for every installer so you can verify file integrity before running anything on your machine.</p>
      </div>
      <div class="u-grid-3" style="margin-bottom:24px;">
        <div class="u-card">
          <h3>Publisher Signing Status</h3>
          <p style="font-size:0.92rem;margin:0;">GetApexLocal is an independent software studio. Current Windows installers are <strong>not</strong> signed with an Extended Validation (EV) code-signing certificate, so Microsoft Defender SmartScreen may display an "Unknown Publisher" notice. We never ask you to disable Windows security protections—instead, verify the SHA-256 hash below or scan the installer with VirusTotal before installing.</p>
        </div>
        <div class="u-card">
          <h3>Honest Privacy &amp; Network Scope</h3>
          <p style="font-size:0.92rem;margin:0;"><strong>CutFlow Pro</strong> and <strong>DataScrubber Pro</strong> run 100% offline. <strong>ClipBounty Studio</strong>, <strong>PalletProfit Pro</strong>, and <strong>ShowBuilder Pro</strong> run locally offline with strictly optional user-triggered API/URL features. <strong>AgencyPixel Hunter Pro</strong> runs locally on your PC but requires an active internet connection to fetch and inspect target websites.</p>
        </div>
        <div class="u-card">
          <h3>{REFUND_POLICY_TITLE}</h3>
          <p style="font-size:0.92rem;margin:0;">{escape(REFUND_POLICY_SUMMARY)} See full details in our <a href="/terms">Terms &amp; Refund Policy</a> and <a href="/support">Support &amp; Onboarding Hub</a>.</p>
        </div>
      </div>
      <div class="u-table-wrap">
        <table class="u-table" aria-label="Windows installer SHA-256 verification checksums">
          <thead>
            <tr>
              <th>Utility</th>
              <th>Network Behavior</th>
              <th>Windows x64 Installer</th>
              <th>SHA-256 Checksum</th>
            </tr>
          </thead>
          <tbody>
            {checksum_rows}
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- GENUINE EVIDENCE & VERIFICATION (NO FABRICATED REVIEWS) -->
  <section class="u-section u-section-alt">
    <div class="u-container">
      <div class="u-section-head">
        <span class="u-eyebrow">Verify Before You Buy</span>
        <h2>No Fabricated Reviews or Inflated Metrics</h2>
        <p>Instead of fake star ratings or made-up user counts, we let you evaluate the actual software workflow and math directly before purchasing.</p>
      </div>
      <div class="u-grid-3">
        <div class="u-card">
          <h3>Test the Exact Math Free</h3>
          <p style="font-size:0.92rem;">Use our free browser pallet max-bid calculator, Chrome Web Store extension, Whatnot US tiered fee calculator, silence estimator, and CSV formatter with zero signup required.</p>
          <a href="/free" style="font-weight:700;margin-top:auto;">Open Free Browser Tools &rarr;</a>
        </div>
        <div class="u-card">
          <h3>Inspect Real UI &amp; Videos</h3>
          <p style="font-size:0.92rem;">Every product page documents supported file formats, real Windows screenshots, a real software demo recording, and honest limitations up front.</p>
          <a href="#demos" style="font-weight:700;margin-top:auto;">Watch Real Demos &rarr;</a>
        </div>
        <div class="u-card">
          <h3>Verified Buyer Feedback</h3>
          <p style="font-size:0.92rem;">Existing customers can leave verified purchase ratings directly on Gumroad or submit feature requests and bug reports through our support hub.</p>
          <a href="/support#feedback" style="font-weight:700;margin-top:auto;">Leave Feedback or Request Support &rarr;</a>
        </div>
      </div>
    </div>
  </section>

  <!-- FAQ -->
  <section id="faq" class="u-section">
    <div class="u-container-narrow">
      <div class="u-section-head">
        <span class="u-eyebrow">Frequently Asked Questions</span>
        <h2>Common Questions About Licensing, Updates &amp; Compatibility</h2>
      </div>
      <div class="u-faq-list">
        <details class="u-faq-item">
          <summary>Are these truly one-time purchases with no mandatory subscriptions?</summary>
          <div class="u-faq-body">Yes. Every individual utility ($39–$59) and the Complete 6-Product Toolkit (${BUNDLE_PRICE}) is sold as a one-time purchase on Gumroad. There are no recurring membership fees, no account logins inside the apps, and no per-file or per-row credit charges.</div>
        </details>
        <details class="u-faq-item">
          <summary>Are all six applications 100% offline?</summary>
          <div class="u-faq-body">Five utilities execute their core workflows locally offline on Windows (CutFlow Pro and DataScrubber Pro have zero network calls; ClipBounty Studio, PalletProfit Pro, and ShowBuilder Pro include strictly optional network helpers). <strong>AgencyPixel Hunter Pro requires an active internet connection</strong> because it fetches and inspects live target websites directly from your Windows PC.</div>
        </details>
        <details class="u-faq-item">
          <summary>What does my perpetual commercial license cover for multiple PCs and updates?</summary>
          <div class="u-faq-body">{escape(LICENSE_SUMMARY_SHORT)} Ownership also includes free minor updates and bug fixes for your purchased major version (e.g., all v1.x releases for v1 apps, all v2.x releases for AgencyPixel Hunter Pro v2), delivered via your Gumroad download library and logged publicly on our <a href="/updates">Release Notes</a> page.</div>
        </details>
        <details class="u-faq-item">
          <summary>What is your refund policy?</summary>
          <div class="u-faq-body">{escape(REFUND_POLICY_SUMMARY)}</div>
        </details>
        <details class="u-faq-item">
          <summary>Do these tools run on macOS or Linux?</summary>
          <div class="u-faq-body">No. All six desktop utilities are built and packaged specifically for 64-bit Windows 10 and Windows 11. Our browser calculators on <a href="/free">/free</a> work on any modern desktop or mobile browser.</div>
        </details>
        <details class="u-faq-item">
          <summary>If I buy one product today, can I upgrade to the Complete 6-Product Toolkit later?</summary>
          <div class="u-faq-body">Yes. Email <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a> with your existing Gumroad receipt(s) for an individually calculated upgrade credit toward the Complete 6-Product Toolkit (${BUNDLE_PRICE}).</div>
        </details>
      </div>
    </div>
  </section>
</main>
<script>
function switchDemoTab(id) {{
  var panels = document.querySelectorAll('.demo-panel-item');
  for (var i = 0; i < panels.length; i++) {{
    var isTarget = panels[i].id === 'demo-panel-' + id;
    panels[i].style.display = isTarget ? 'block' : 'none';
    if (!isTarget) {{
      var v = panels[i].querySelector('video');
      if (v && !v.paused) v.pause();
    }}
  }}
  var tabs = document.querySelectorAll('[data-demo-tab]');
  for (var j = 0; j < tabs.length; j++) {{
    var active = tabs[j].getAttribute('data-demo-tab') === id;
    tabs[j].classList.toggle('u-btn-accent', active);
    tabs[j].classList.toggle('u-btn-secondary', !active);
    tabs[j].setAttribute('aria-selected', active ? 'true' : 'false');
  }}
}}
document.addEventListener('DOMContentLoaded', function() {{
  if (window.ApexCalcUI) {{
    window.ApexCalcUI.mountPalletCalculator('home-pallet-calc', {{
      prefix: 'home_',
      title: 'Liquidation Pallet Max-Bid & ROI Calculator',
      msrp: 5000, recovery: 35, damage: 10, unsold: 5,
      marketplace: 'ebay', orders: 35, freight: 220, buyersPremium: 10, bid: 400, targetRoi: 100
    }});
  }}
}});
</script>
""" + render_footer()

    (DOCS / "index.html").write_text(html, encoding="utf-8")
    print("Built docs/index.html")


def build_product_page(p):
    if p["slug"] in PROTECTED_CUSTOM_SLUGS:
        print(f"Skipping docs/{p['slug']}.html (protected custom-managed flagship page)")
        return
    canonical_path = f"/{p['slug']}"
    jsonld = [
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": BRAND_NAME, "item": f"{SITE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": p["name"], "item": f"{SITE_URL}{canonical_path}"}
            ]
        },
        {
            "@type": "SoftwareApplication",
            "name": f"{p['name']} ({p['version']})",
            "operatingSystem": "Windows 10, Windows 11 (64-bit)",
            "applicationCategory": "BusinessApplication",
            "softwareVersion": p["version"],
            "description": p["short_desc"],
            "screenshot": f"{SITE_URL}{p['screenshot']}",
            "url": f"{SITE_URL}{canonical_path}",
            "featureList": p["what_it_does"],
            "offers": {
                "@type": "Offer",
                "price": f"{p['price']}.00",
                "priceCurrency": "USD",
                "availability": "https://schema.org/InStock",
                "url": p["gumroad_url"]
            }
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a}
                } for q, a in p["faqs"]
            ]
        }
    ]

    # Related / complementary tools from same or adjacent workflow
    related = [x for x in PRODUCTS if x["id"] != p["id"]]
    # Put same-audience companion first
    related.sort(key=lambda x: 0 if x["audience"] == p["audience"] else 1)
    related_cards = "".join(
        f"""<div class="u-card">
  <span class="{x['network_class']}" style="align-self:flex-start;margin-bottom:8px;">{escape(x['network_badge'])}</span>
  <h3><a href="/{x['slug']}" style="color:#fff;">{escape(x['name'])} (${x['price']})</a></h3>
  <p style="font-size:0.9rem;">{escape(x['tagline'])}</p>
  <a href="/{x['slug']}" style="font-weight:700;font-size:0.88rem;margin-top:auto;">View {escape(x['name'])} &rarr;</a>
</div>""" for x in related[:3]
    )

    who_li = "".join(f"<li>{escape(x)}</li>" for x in p["who_for"])
    what_li = "".join(f"<li>{escape(x)}</li>" for x in p["what_it_does"])
    how_li = "".join(f"<li style='margin-bottom:10px;color:var(--text-secondary);'>{escape(x)}</li>" for x in p["how_it_works"])
    lim_li = "".join(f"<li>{escape(x)}</li>" for x in p["limitations"])
    faq_html = "".join(
        f'<details class="u-faq-item"><summary>{escape(q)}</summary><div class="u-faq-body">{escape(a)}</div></details>'
        for q, a in p["faqs"]
    )

    html = render_head(
        title=f"{p['name']} ({p['version']}) — ${p['price']} One-Time Windows License | {BRAND_NAME}",
        description=f"{p['name']} (${p['price']} one-time for Windows 10/11). {p['short_desc']}",
        canonical_path=canonical_path,
        jsonld_graph=jsonld
    ) + render_header("products") + f"""
<main id="main-content">
  <section class="u-section" style="padding-top:36px;padding-bottom:44px;">
    <div class="u-container">
      <nav class="u-breadcrumb" aria-label="Breadcrumb">
        <a href="/">Home</a> <span aria-hidden="true">/</span>
        <a href="/#audience-{p['audience']}">{escape(p['audience_label'])}</a> <span aria-hidden="true">/</span>
        <span aria-current="page">{escape(p['name'])}</span>
      </nav>
      <div class="u-grid-2" style="align-items:center;gap:32px;">
        <div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px;">
            <span class="u-badge-subtle">{escape(p['audience_label'])} • {escape(p['version'])}</span>
            <span class="{p['network_class']}">{escape(p['network_badge'])}</span>
          </div>
          <h1>{escape(p['name'])}</h1>
          <p class="lead">{escape(p['tagline'])}</p>
          <p>{escape(p['short_desc'])}</p>
          <div class="u-btn-row" style="margin-top:20px;">
            <a class="u-btn u-btn-primary" data-product="{p['id']}" href="{p['gumroad_url']}" target="_blank" rel="noopener">Buy {escape(p['name'])} — ${p['price']} Once &rarr;</a>
            <a class="u-btn u-btn-secondary" data-product="bundle" href="{BUNDLE_URL}" target="_blank" rel="noopener">Or Get All 6 Tools (${BUNDLE_PRICE})</a>
          </div>
          <p class="muted" style="font-size:0.85rem;margin-top:14px;margin-bottom:0;">
            Windows 10/11 (64-bit) • Instant Gumroad delivery • {REFUND_POLICY_TITLE}
          </p>
        </div>
        <div class="u-card" style="padding:14px;">
          <div class="u-card-media" style="margin-bottom:10px;" role="button" tabindex="0"
               onclick="openUiLightbox('{p['screenshot']}', '{escape(p['name'])}', '{escape(p['version'])}', '{escape(p['tagline'])}', '{p['gumroad_url']}', 'Buy {escape(p['name'])} (${p['price']})')"
               onkeydown="if(event.key==='Enter'||event.key===' '){{event.preventDefault();this.click();}}">
            <img src="{p['screenshot']}" alt="{escape(p['screenshot_alt'])}" width="1536" height="960" fetchpriority="high" decoding="async">
            <span class="u-zoom-hint">Click to inspect full UI</span>
          </div>
          <p class="muted" style="font-size:0.83rem;margin:0;padding:0 4px;">Actual Windows desktop screenshot of {escape(p['name'])} {escape(p['version'])}.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- WHO IT IS FOR + PROBLEM SOLVED -->
  <section class="u-section u-section-alt">
    <div class="u-container">
      <div class="u-grid-2">
        <div class="u-card">
          <h2>Who {escape(p['name'])} Is For</h2>
          <ul class="u-list">{who_li}</ul>
        </div>
        <div class="u-card">
          <h2>The Problem It Solves</h2>
          <p>{escape(p['problem'])}</p>
          <h3 style="margin-top:18px;">{escape(p['example_title'])}</h3>
          <p style="margin-bottom:0;font-size:0.93rem;">{escape(p['example_body'])}</p>
        </div>
      </div>
    </div>
  </section>

  <!-- WHAT IT ACTUALLY DOES + HOW IT WORKS -->
  <section class="u-section">
    <div class="u-container">
      <div class="u-grid-2">
        <div class="u-card">
          <h2>What {escape(p['name'])} Actually Does</h2>
          <ul class="u-list">{what_li}</ul>
        </div>
        <div class="u-card">
          <h2>How It Works (Step-by-Step)</h2>
          <ol style="padding-left:20px;margin:0;">{how_li}</ol>
        </div>
      </div>
    </div>
  </section>

  <!-- REAL VIDEO DEMONSTRATION -->
  <section id="demo" class="u-section u-section-alt">
    <div class="u-container-narrow">
      <div class="u-section-head">
        <span class="u-eyebrow">Software Walkthrough</span>
        <h2>{escape(p['name'])} Demonstration Video</h2>
        <p>Short screen capture showing the real desktop interface and workflow on Windows.</p>
      </div>
      <div class="u-video-shell">
        <video controls preload="metadata" playsinline poster="{p['screenshot']}" data-product="{p['id']}">
          <source src="{p['demo_video']}" type="video/mp4">
          Your browser does not support HTML5 video playback.
        </video>
      </div>
    </div>
  </section>

  <!-- TECHNICAL SPECS, FORMATS, REQUIREMENTS & KNOWN LIMITATIONS -->
  <section class="u-section">
    <div class="u-container">
      <div class="u-section-head">
        <span class="u-eyebrow">Technical Specifications</span>
        <h2>Formats, System Requirements, Privacy &amp; Honest Limitations</h2>
      </div>
      <div class="u-table-wrap" style="margin-bottom:24px;">
        <table class="u-table" aria-label="{escape(p['name'])} technical specifications">
          <tbody>
            <tr><th style="width:240px;">Supported Input Formats</th><td>{escape(p['inputs'])}</td></tr>
            <tr><th>Supported Output Formats</th><td>{escape(p['outputs'])}</td></tr>
            <tr><th>Hardware &amp; OS Requirements</th><td>{escape(p['requirements'])}</td></tr>
            <tr><th>Privacy &amp; Networking Behavior</th><td>{escape(p['privacy_network'])}</td></tr>
            <tr><th>Windows Installer &amp; SHA-256</th><td><code>{escape(p['installer_file'])}</code> ({escape(p['installer_size'])})<br><code style="font-size:0.78rem;word-break:break-all;">SHA-256: {p['installer_sha256']}</code></td></tr>
            <tr><th>Commercial License Terms</th><td>{escape(LICENSE_SUMMARY_SHORT)} See full <a href="/terms">Terms &amp; License</a>.</td></tr>
            <tr><th>Update Policy</th><td>Includes free minor updates and bug fixes for your purchased major version via Gumroad download library. See <a href="/updates">Release Notes</a>.</td></tr>
            <tr><th>Price &amp; Bundle Option</th><td><strong>${p['price']} one-time</strong> individually, or included in the <a href="/#toolkit">Complete 6-Product Toolkit (${BUNDLE_PRICE} — Save ${BUNDLE_SAVINGS})</a>.</td></tr>
            <tr><th>Refund Policy</th><td>{escape(REFUND_POLICY_SUMMARY)}</td></tr>
            <tr><th>Support Pathway</th><td>Email <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a> or visit our <a href="/support">Support &amp; Installation Guide</a>.</td></tr>
          </tbody>
        </table>
      </div>

      <div class="u-grid-2">
        <div class="u-card" style="border-color:rgba(245,158,11,0.35);">
          <h3>Known Limitations (Read Before Buying)</h3>
          <ul class="u-list u-list-warn" style="margin-bottom:0;">{lim_li}</ul>
        </div>
        <div class="u-card">
          <h3>Installation &amp; Verification</h3>
          <ol style="padding-left:20px;margin:0 0 12px;color:var(--text-secondary);font-size:0.93rem;">
            <li style="margin-bottom:8px;">Complete your one-time checkout on Gumroad to receive an instant download link and email receipt.</li>
            <li style="margin-bottom:8px;">Extract the downloaded ZIP package first if packaged inside a ZIP, open PowerShell in that folder, and verify the SHA-256 hash: <code>Get-FileHash -Path ".\\{escape(p['installer_file'])}" -Algorithm SHA256</code>. Do not run the installer if the hash does not match.</li>
            <li style="margin-bottom:8px;">Run <code>{escape(p['installer_file'])}</code> on 64-bit Windows 10 or Windows 11.</li>
            <li>Need help? Follow our step-by-step <a href="/support">Installation &amp; Troubleshooting Hub</a> or email <a data-contact-email href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>.</li>
          </ol>
          <p class="muted" style="font-size:0.83rem;margin:0;">Note: As an independent studio without an EV certificate, Windows SmartScreen may show an "Unknown Publisher" notice. Never disable Windows Defender or security software—verify the full SHA-256 checksum or scan the binary independently before proceeding.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- PURCHASE BOX -->
  <section class="u-section u-section-alt">
    <div class="u-container-narrow">
      <div class="u-card" style="border-color:rgba(56,189,248,0.4);text-align:center;padding:32px;">
        <span class="u-eyebrow">One-Time Commercial License</span>
        <h2>Get {escape(p['name'])} for ${p['price']}</h2>
        <p style="max-width:620px;margin:0 auto 20px;">Pay once via Gumroad. Instant Windows download, zero recurring fees, and backed by our {REFUND_POLICY_TITLE}.</p>
        <div class="u-btn-row" style="justify-content:center;">
          <a class="u-btn u-btn-primary" data-product="{p['id']}" href="{p['gumroad_url']}" target="_blank" rel="noopener">Buy {escape(p['name'])} (${p['price']}) &rarr;</a>
          <a class="u-btn u-btn-secondary" data-product="bundle" href="{BUNDLE_URL}" target="_blank" rel="noopener">Get All 6 Tools (${BUNDLE_PRICE} — Save ${BUNDLE_SAVINGS})</a>
        </div>
      </div>
    </div>
  </section>

  <!-- FAQ -->
  <section id="faq" class="u-section">
    <div class="u-container-narrow">
      <div class="u-section-head">
        <span class="u-eyebrow">Product FAQ</span>
        <h2>Frequently Asked Questions About {escape(p['name'])}</h2>
      </div>
      <div class="u-faq-list">{faq_html}</div>
    </div>
  </section>

  <!-- COMPLEMENTARY TOOLS -->
  <section class="u-section u-section-alt">
    <div class="u-container">
      <div class="u-section-head">
        <h2>Pair {escape(p['name'])} With Other GetApexLocal Utilities</h2>
      </div>
      <div class="u-grid-3">{related_cards}</div>
    </div>
  </section>
</main>
""" + render_footer()

    (DOCS / f"{p['slug']}.html").write_text(html, encoding="utf-8")
    print(f"Built docs/{p['slug']}.html")


if __name__ == "__main__":
    build_homepage()
    for prod in PRODUCTS:
        build_product_page(prod)
