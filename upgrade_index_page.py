import os, re
from lightbox_assets import COMMON_LIGHTBOX_CSS, COMMON_LIGHTBOX_HTML, COMMON_LIGHTBOX_JS

BASE = r"C:\Users\Shawn\Desktop\profiles\newnew\home\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite"
INDEX_PATH = os.path.join(BASE, "index.html")

with open(INDEX_PATH, "r", encoding="utf-8") as f:
    html = f.read()

# 1. Update JSON-LD SoftwareApplication blocks to include "screenshot"
screenshots_map = {
    "CutFlow Pro": "https://getapexlocal.com/assets/media/cutflow-ui.webp",
    "PalletProfit Pro": "https://getapexlocal.com/assets/media/palletprofit-ui.webp",
    "DataScrubber Pro": "https://getapexlocal.com/assets/media/datascrubber-ui.webp",
    "ClipBounty Studio": "https://getapexlocal.com/assets/media/clipbounty-ui.webp",
    "AgencyPixel Hunter": "https://getapexlocal.com/assets/media/agencypixel-ui.webp",
    "ShowBuilder Pro": "https://getapexlocal.com/assets/media/showbuilder-ui.webp",
}

for app_name, shot_url in screenshots_map.items():
    pattern = rf'("@type":\s*"SoftwareApplication"[\s\S]*?"name":\s*"[^"]*{app_name}[^"]*")'
    replacement = rf'\1,\n          "screenshot": "{shot_url}"'
    html = re.sub(pattern, replacement, html)

# 2. Add hero CSS and modal CSS before </head>
HERO_CSS = """
/* Hero UI Showcase Stage Styles */
.hero-stage-container {
    max-width: 1240px;
    margin: 32px auto 0;
    padding: 0 16px;
}
.hero-split-grid {
    display: grid;
    grid-template-columns: 1.05fr 1.15fr;
    gap: 36px;
    align-items: center;
    text-align: left;
}
.hero-left-content {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
}
.hero-left-content h1 {
    font-size: 2.35rem;
    line-height: 1.16;
    margin: 14px 0 16px;
    color: #f8fafc;
    font-weight: 800;
}
.hero-left-content p.hero-lead {
    font-size: 1.1rem;
    color: var(--muted);
    line-height: 1.55;
    margin-bottom: 24px;
}
.hero-cta-group {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    align-items: center;
    margin-top: 14px;
}
.hero-stage-right {
    display: flex;
    flex-direction: column;
    gap: 12px;
}
.hero-nav-tabs {
    display: flex;
    gap: 6px;
    overflow-x: auto;
    padding-bottom: 6px;
    scrollbar-width: thin;
}
.hero-nav-tab {
    background: rgba(30, 41, 59, 0.7);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #94a3b8;
    padding: 7px 13px;
    border-radius: 6px;
    font-size: 0.78rem;
    font-weight: 700;
    cursor: pointer;
    white-space: nowrap;
    transition: all 0.2s ease;
}
.hero-nav-tab:hover {
    background: rgba(56, 189, 248, 0.15);
    color: #f8fafc;
    border-color: rgba(56, 189, 248, 0.4);
}
.hero-nav-tab.active {
    background: rgba(56, 189, 248, 0.2);
    color: #38bdf8;
    border-color: #38bdf8;
    box-shadow: 0 0 12px rgba(56, 189, 248, 0.35);
}
.hero-win11-window {
    background: rgba(15, 23, 42, 0.88);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-radius: 12px;
    box-shadow: 0 24px 60px -12px rgba(0, 0, 0, 0.8), 0 0 40px rgba(56, 189, 248, 0.15);
    overflow: hidden;
    position: relative;
}
.hero-win11-window .win11-titlebar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 9px 14px;
    background: rgba(30, 41, 59, 0.85);
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    font-size: 0.82rem;
    color: #94a3b8;
}
.hero-win11-window .ui-zoom-container {
    aspect-ratio: 16 / 10;
    width: 100%;
}
.hero-win11-window .ui-zoom-container img {
    height: 100%;
    object-fit: cover;
    object-position: top center;
}
@media (max-width: 980px) {
    .hero-split-grid {
        grid-template-columns: 1fr;
        gap: 28px;
        text-align: center;
    }
    .hero-left-content {
        align-items: center;
    }
    .hero-cta-group {
        justify-content: center;
    }
}
@media (max-width: 640px) {
    .hero-left-content h1 {
        font-size: 1.7rem;
    }
    .hero-nav-tabs {
        justify-content: flex-start;
    }
}
"""

style_tag_pos = html.rfind("</style>")
if style_tag_pos != -1:
    html = html[:style_tag_pos] + "\n" + COMMON_LIGHTBOX_CSS + "\n" + HERO_CSS + "\n" + html[style_tag_pos:]

# 3. Replace Hero section with 2-column split hero stage
NEW_HERO_SECTION = """<section class="hero" style="text-align:left;padding:36px 0 28px;">
    <div class="hero-stage-container">
        <div class="hero-split-grid">
            <!-- Left Column: Value Prop, Persona Filter, & CTAs -->
            <div class="hero-left-content">
                <span class="badge" style="display:inline-block;margin-bottom:10px;">100% Offline Windows 10 &amp; 11 Utilities • Zero Monthly Cloud Fees</span>
                <h1>100% Offline Windows Utilities That Replace $300/mo SaaS Subscriptions.</h1>
                <p class="hero-lead">Lightweight, 100% local Windows software that auto-chops silent video pauses, calculates wholesale pallet max-bids, and cleans 50,000+ row CSV spreadsheets in seconds.</p>
                
                <!-- Interactive Persona Filter Bar -->
                <div class="persona-filter-container" style="width:100%;margin:0 0 20px;text-align:left;">
                    <div style="font-size:0.8rem;text-transform:uppercase;letter-spacing:0.08em;color:var(--blue);font-weight:800;margin-bottom:10px;">SELECT YOUR WORKFLOW TO FILTER TOOLS:</div>
                    <div class="persona-tabs" role="tablist" style="display:flex;gap:8px;flex-wrap:wrap;">
                        <button type="button" class="persona-tab active" onclick="filterPersona('all', this)" style="background:#1e293b;color:#f8fafc;border:1px solid #38bdf8;padding:8px 16px;border-radius:9999px;font-weight:700;font-size:0.88rem;cursor:pointer;transition:all 0.2s;">All 6 Tools</button>
                        <button type="button" class="persona-tab" onclick="filterPersona('creators', this)" style="background:#0f172a;color:#94a3b8;border:1px solid #334155;padding:8px 16px;border-radius:9999px;font-weight:700;font-size:0.88rem;cursor:pointer;transition:all 0.2s;">🎬 Creators &amp; Clippers</button>
                        <button type="button" class="persona-tab" onclick="filterPersona('resellers', this)" style="background:#0f172a;color:#94a3b8;border:1px solid #334155;padding:8px 16px;border-radius:9999px;font-weight:700;font-size:0.88rem;cursor:pointer;transition:all 0.2s;">📦 Resellers &amp; Liquidators</button>
                        <button type="button" class="persona-tab" onclick="filterPersona('agencies', this)" style="background:#0f172a;color:#94a3b8;border:1px solid #334155;padding:8px 16px;border-radius:9999px;font-weight:700;font-size:0.88rem;cursor:pointer;transition:all 0.2s;">📊 Agencies &amp; Lead Gen</button>
                    </div>
                </div>

                <div class="hero-cta-group">
                    <a href="https://apexlocallabs.gumroad.com/l/apex-pro-bundle" target="_blank" rel="noopener" class="cta-primary" style="margin:0;">Buy Complete 6-Tool Toolkit ($179)</a>
                    <a href="/free-tools.html#free-scrubber" class="cta-secondary" style="margin:0;">Try Free Browser Scrubber &rarr;</a>
                </div>
            </div>

            <!-- Right Column: Interactive Windows 11 Desktop UI Showcase Stage -->
            <div class="hero-stage-right">
                <!-- Tab bar directly above hero frame -->
                <div class="hero-nav-tabs" role="tablist" aria-label="Software UI Showcase Tabs">
                    <button type="button" class="hero-nav-tab active" data-app="cutflow" onclick="switchHeroApp('cutflow', this)">CutFlow Pro</button>
                    <button type="button" class="hero-nav-tab" data-app="clipbounty" onclick="switchHeroApp('clipbounty', this)">ClipBounty Studio</button>
                    <button type="button" class="hero-nav-tab" data-app="palletprofit" onclick="switchHeroApp('palletprofit', this)">PalletProfit Pro</button>
                    <button type="button" class="hero-nav-tab" data-app="showbuilder" onclick="switchHeroApp('showbuilder', this)">ShowBuilder Pro</button>
                    <button type="button" class="hero-nav-tab" data-app="datascrubber" onclick="switchHeroApp('datascrubber', this)">DataScrubber Pro</button>
                    <button type="button" class="hero-nav-tab" data-app="agencypixel" onclick="switchHeroApp('agencypixel', this)">AgencyPixel Hunter</button>
                </div>

                <!-- Windows 11 Dark Mode Frame -->
                <div class="hero-win11-window">
                    <div class="win11-titlebar">
                        <div class="win11-left">
                            <span style="font-size:0.95rem;">🪟</span>
                            <span id="heroWinTitle">CutFlow Pro v1.0</span>
                            <span id="heroWinBadge" class="win11-badge">v1.0 Desktop Edition</span>
                        </div>
                        <div class="win11-controls">
                            <!-- Minimize -->
                            <svg width="11" height="11" viewBox="0 0 12 12" fill="currentColor"><path d="M0 6h12v1H0z"/></svg>
                            <!-- Maximize -->
                            <svg width="11" height="11" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.2"><rect x="1" y="1" width="10" height="10"/></svg>
                            <!-- Close -->
                            <svg width="11" height="11" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.2"><path d="M1 1l10 10M11 1L1 11"/></svg>
                        </div>
                    </div>
                    
                    <div class="ui-zoom-container" id="heroZoomTrigger" onclick="openHeroLightbox()">
                        <img id="heroShowcaseImg" src="/assets/media/cutflow-ui.webp?v=20261115" alt="CutFlow Pro offline Windows 11 desktop UI automatically removing silent pauses from MP4 video" width="948" height="796" fetchpriority="high" loading="eager" decoding="async">
                        <span class="ui-zoom-badge">🔍 Click to Inspect Full UI</span>
                    </div>

                    <div style="padding:10px 14px;background:rgba(15,23,42,0.95);border-top:1px solid rgba(255,255,255,0.08);display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;">
                        <span id="heroWinCaption" style="font-size:0.82rem;color:#94a3b8;font-weight:500;">Local audio waveform visualizer and multi-track silence-cutting engine with -14 LUFS broadcast normalization.</span>
                        <a id="heroWinBuyBtn" href="https://apexlocallabs.gumroad.com/l/cutflow-pro" target="_blank" rel="noopener" class="buy-btn" style="padding:6px 14px;font-size:0.82rem;margin:0;">Buy CutFlow Pro ($49) &rarr;</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>"""

hero_match = re.search(r'<section class="hero"[\s\S]*?</section>', html)
if hero_match:
    html = html[:hero_match.start()] + NEW_HERO_SECTION + html[hero_match.end():]
else:
    print("Warning: hero section pattern not matched!")

# 4. Upgrade all 6 Product Cards in index.html to 16/10 aspect ratio and metric corner badge
card_replacements = [
    (
        r"<img src='/assets/media/cutflow-ui\.webp\?v=20261115' alt='[^']*' loading='lazy' [^>]*>",
        """<div class="card-ui-wrapper ui-zoom-container" onclick="openUiLightbox('/assets/media/cutflow-ui.webp?v=20261115', 'CutFlow Pro', 'v1.0 Desktop Edition', 'Local audio waveform visualizer and multi-track silence-cutting engine with -14 LUFS broadcast normalization.', 'https://apexlocallabs.gumroad.com/l/cutflow-pro', 'Buy CutFlow Pro ($49) &rarr;')">
                    <span class="card-metric-badge">-35 dB Auto-Cut</span>
                    <img src="/assets/media/cutflow-ui.webp?v=20261115" alt="CutFlow Pro offline Windows 11 desktop UI automatically removing silent pauses from MP4 video" loading="lazy" decoding="async" width="948" height="796">
                    <span class="ui-zoom-badge">🔍 Click to Inspect Full UI</span>
                </div>"""
    ),
    (
        r"<img src='/assets/media/palletprofit-ui\.webp\?v=20261115' alt='[^']*' loading='lazy' [^>]*>",
        """<div class="card-ui-wrapper ui-zoom-container" onclick="openUiLightbox('/assets/media/palletprofit-ui.webp?v=20261115', 'PalletProfit Pro', 'v1.1.1 Desktop Edition', 'High-speed liquidation manifest auditor calculating maximum safe bids with automated freight and marketplace fees.', 'https://apexlocallabs.gumroad.com/l/palletprofit-pro', 'Buy PalletProfit Pro ($39) &rarr;')">
                    <span class="card-metric-badge">10k Rows in 0.8s</span>
                    <img src="/assets/media/palletprofit-ui.webp?v=20261115" alt="PalletProfit Pro offline Windows 11 desktop UI auditing wholesale liquidation manifests and calculating max bids" loading="lazy" decoding="async" width="960" height="674">
                    <span class="ui-zoom-badge">🔍 Click to Inspect Full UI</span>
                </div>"""
    ),
    (
        r"<img src='/assets/media/datascrubber-ui\.webp\?v=20261115' alt='[^']*' loading='lazy' [^>]*>",
        """<div class="card-ui-wrapper ui-zoom-container" onclick="openUiLightbox('/assets/media/datascrubber-ui.webp?v=20261115', 'DataScrubber Pro', 'v1.0 Desktop Edition', 'Zero-telemetry local RAM cleaner removing spam traps, syntax errors, and duplicates from enterprise CSV files.', 'https://apexlocallabs.gumroad.com/l/datascrubber-pro', 'Buy DataScrubber Pro ($39) &rarr;')">
                    <span class="card-metric-badge">50k+ Rows Offline</span>
                    <img src="/assets/media/datascrubber-ui.webp?v=20261115" alt="DataScrubber Pro offline Windows 11 desktop UI deduplicating and cleaning 50k row CSV lead spreadsheets in RAM" loading="lazy" decoding="async" width="960" height="704">
                    <span class="ui-zoom-badge">🔍 Click to Inspect Full UI</span>
                </div>"""
    ),
    (
        r"<img src='/assets/media/clipbounty-ui\.webp\?v=20261115' alt='[^']*' loading='lazy' [^>]*>",
        """<div class="card-ui-wrapper ui-zoom-container" onclick="openUiLightbox('/assets/media/clipbounty-ui.webp?v=20261115', 'ClipBounty Studio', 'v1.0 Desktop Edition', 'Dual-pane GPU video pipeline generating vertical TikTok and YouTube Shorts with burned captions.', 'https://apexlocallabs.gumroad.com/l/clipbounty-studio', 'Buy ClipBounty Studio ($49) &rarr;')">
                    <span class="card-metric-badge">9:16 Batch Engine</span>
                    <img src="/assets/media/clipbounty-ui.webp?v=20261115" alt="ClipBounty Studio offline Windows 11 desktop UI rendering 9:16 split-screen vertical video hooks" loading="lazy" decoding="async" width="960" height="542">
                    <span class="ui-zoom-badge">🔍 Click to Inspect Full UI</span>
                </div>"""
    ),
    (
        r"<img src='/assets/media/agencypixel-ui\.webp\?v=20261115' alt='[^']*' loading='lazy' [^>]*>",
        """<div class="card-ui-wrapper ui-zoom-container" onclick="openUiLightbox('/assets/media/agencypixel-ui.webp?v=20261115', 'AgencyPixel Hunter Pro', 'v2.4 Desktop Edition', 'Multi-threaded local web audit crawler scanning client domains for missing Meta, Google, and TikTok tracking pixels.', 'https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro', 'Buy AgencyPixel Hunter Pro ($59) &rarr;')">
                    <span class="card-metric-badge">Meta/TikTok Pixel Scan</span>
                    <img src="/assets/media/agencypixel-ui.webp?v=20261115" alt="AgencyPixel Hunter Pro offline Windows 11 desktop UI detecting Meta and TikTok ad pixels on business websites" loading="lazy" decoding="async" width="960" height="842">
                    <span class="ui-zoom-badge">🔍 Click to Inspect Full UI</span>
                </div>"""
    ),
    (
        r"<img src='/assets/media/showbuilder-ui\.webp\?v=20261115' alt='[^']*' loading='lazy' [^>]*>",
        """<div class="card-ui-wrapper ui-zoom-container" onclick="openUiLightbox('/assets/media/showbuilder-ui.webp?v=20261115', 'ShowBuilder Pro', 'v1.0 Desktop Edition', 'Hardware USB barcode scanner station generating instant Whatnot Live Show and eBay Seller Hub inventory CSVs.', 'https://apexlocallabs.gumroad.com/l/showbuilder-pro', 'Buy ShowBuilder Pro ($49) &rarr;')">
                    <span class="card-metric-badge">1-Click Whatnot CSV</span>
                    <img src="/assets/media/showbuilder-ui.webp?v=20261115" alt="ShowBuilder Pro offline Windows 11 desktop UI converting barcode scans to Whatnot and eBay CSV imports" loading="lazy" decoding="async" width="960" height="656">
                    <span class="ui-zoom-badge">🔍 Click to Inspect Full UI</span>
                </div>"""
    )
]

for pat, repl in card_replacements:
    html = re.sub(pat, repl, html, count=1)

# Also wrap the two below-the-fold demo screenshots in index.html (agencypixel and showbuilder)
# AgencyPixel below the fold:
html = re.sub(
    r'<div style="position:relative;width:100%;aspect-ratio:16/9;border-radius:8px;overflow:hidden;border:1px solid var\(--border\);background:#000;margin-bottom:10px;">\s*<img src="/assets/media/agencypixel-ui\.webp\?v=20261115"[^>]*>\s*</div>',
    """<div class="ui-zoom-container" style="position:relative;width:100%;aspect-ratio:16/9;border-radius:8px;overflow:hidden;border:1px solid var(--border);background:#000;margin-bottom:10px;" onclick="openUiLightbox('/assets/media/agencypixel-ui.webp?v=20261115', 'AgencyPixel Hunter Pro', 'v2.4 Desktop Edition', 'Multi-threaded local web audit crawler scanning client domains for missing Meta, Google, and TikTok tracking pixels.', 'https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro', 'Buy AgencyPixel Hunter Pro ($59) &rarr;')">
                    <img src="/assets/media/agencypixel-ui.webp?v=20261115" alt="AgencyPixel Hunter Pro offline Windows 11 desktop UI detecting Meta and TikTok ad pixels on business websites" style="width:100%;height:100%;object-fit:cover;" loading="lazy" decoding="async" width="960" height="842">
                    <span class="ui-zoom-badge">🔍 Click to Inspect Full UI</span>
                </div>""",
    html
)

# ShowBuilder below the fold:
html = re.sub(
    r'<div style="position:relative;width:100%;aspect-ratio:16/9;border-radius:8px;overflow:hidden;border:1px solid var\(--border\);background:#000;margin-bottom:10px;">\s*<img src="/assets/media/showbuilder-ui\.webp\?v=20261115"[^>]*>\s*</div>',
    """<div class="ui-zoom-container" style="position:relative;width:100%;aspect-ratio:16/9;border-radius:8px;overflow:hidden;border:1px solid var(--border);background:#000;margin-bottom:10px;" onclick="openUiLightbox('/assets/media/showbuilder-ui.webp?v=20261115', 'ShowBuilder Pro', 'v1.0 Desktop Edition', 'Hardware USB barcode scanner station generating instant Whatnot Live Show and eBay Seller Hub inventory CSVs.', 'https://apexlocallabs.gumroad.com/l/showbuilder-pro', 'Buy ShowBuilder Pro ($49) &rarr;')">
                    <img src="/assets/media/showbuilder-ui.webp?v=20261115" alt="ShowBuilder Pro offline Windows 11 desktop UI converting barcode scans to Whatnot and eBay CSV imports" style="width:100%;height:100%;object-fit:cover;" loading="lazy" decoding="async" width="960" height="656">
                    <span class="ui-zoom-badge">🔍 Click to Inspect Full UI</span>
                </div>""",
    html
)

# 5. Insert Modal HTML and JS before </body>
HERO_JS = """
<script>
var HERO_APPS = {
    cutflow: {
        title: "CutFlow Pro v1.0",
        badge: "v1.0 Desktop Edition",
        src: "/assets/media/cutflow-ui.webp?v=20261115",
        alt: "CutFlow Pro offline Windows 11 desktop UI automatically removing silent pauses from MP4 video",
        caption: "Local audio waveform visualizer and multi-track silence-cutting engine with -14 LUFS broadcast normalization.",
        buyUrl: "https://apexlocallabs.gumroad.com/l/cutflow-pro",
        buyText: "Buy CutFlow Pro ($49) &rarr;",
        w: 948,
        h: 796
    },
    clipbounty: {
        title: "ClipBounty Studio v1.0",
        badge: "v1.0 Desktop Edition",
        src: "/assets/media/clipbounty-ui.webp?v=20261115",
        alt: "ClipBounty Studio offline Windows 11 desktop UI rendering 9:16 split-screen vertical video hooks",
        caption: "Dual-pane GPU video pipeline generating vertical TikTok and YouTube Shorts with burned captions.",
        buyUrl: "https://apexlocallabs.gumroad.com/l/clipbounty-studio",
        buyText: "Buy ClipBounty Studio ($49) &rarr;",
        w: 960,
        h: 542
    },
    palletprofit: {
        title: "PalletProfit Pro v1.1.1",
        badge: "v1.1.1 Desktop Edition",
        src: "/assets/media/palletprofit-ui.webp?v=20261115",
        alt: "PalletProfit Pro offline Windows 11 desktop UI auditing wholesale liquidation manifests and calculating max bids",
        caption: "High-speed liquidation manifest auditor calculating maximum safe bids with automated freight and marketplace fees.",
        buyUrl: "https://apexlocallabs.gumroad.com/l/palletprofit-pro",
        buyText: "Buy PalletProfit Pro ($39) &rarr;",
        w: 960,
        h: 674
    },
    showbuilder: {
        title: "ShowBuilder Pro v1.0",
        badge: "v1.0 Desktop Edition",
        src: "/assets/media/showbuilder-ui.webp?v=20261115",
        alt: "ShowBuilder Pro offline Windows 11 desktop UI converting barcode scans to Whatnot and eBay CSV imports",
        caption: "Hardware USB barcode scanner station generating instant Whatnot Live Show and eBay Seller Hub inventory CSVs.",
        buyUrl: "https://apexlocallabs.gumroad.com/l/showbuilder-pro",
        buyText: "Buy ShowBuilder Pro ($49) &rarr;",
        w: 960,
        h: 656
    },
    datascrubber: {
        title: "DataScrubber Pro v1.0",
        badge: "v1.0 Desktop Edition",
        src: "/assets/media/datascrubber-ui.webp?v=20261115",
        alt: "DataScrubber Pro offline Windows 11 desktop UI deduplicating and cleaning 50k row CSV lead spreadsheets in RAM",
        caption: "Zero-telemetry local RAM cleaner removing spam traps, syntax errors, and duplicates from enterprise CSV files.",
        buyUrl: "https://apexlocallabs.gumroad.com/l/datascrubber-pro",
        buyText: "Buy DataScrubber Pro ($39) &rarr;",
        w: 960,
        h: 704
    },
    agencypixel: {
        title: "AgencyPixel Hunter Pro v2.4",
        badge: "v2.4 Desktop Edition",
        src: "/assets/media/agencypixel-ui.webp?v=20261115",
        alt: "AgencyPixel Hunter Pro offline Windows 11 desktop UI detecting Meta and TikTok ad pixels on business websites",
        caption: "Multi-threaded local web audit crawler scanning client domains for missing Meta, Google, and TikTok tracking pixels.",
        buyUrl: "https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro",
        buyText: "Buy AgencyPixel Hunter Pro ($59) &rarr;",
        w: 960,
        h: 842
    }
};

var currentHeroAppKey = 'cutflow';

function switchHeroApp(appKey, btn) {
    var app = HERO_APPS[appKey];
    if (!app) return;
    currentHeroAppKey = appKey;

    document.querySelectorAll('.hero-nav-tab').forEach(function(t) {
        t.classList.remove('active');
    });
    if (btn) {
        btn.classList.add('active');
    } else {
        var foundBtn = document.querySelector('.hero-nav-tab[data-app="' + appKey + '"]');
        if (foundBtn) foundBtn.classList.add('active');
    }

    var img = document.getElementById('heroShowcaseImg');
    img.src = app.src;
    img.alt = app.alt;
    img.width = app.w;
    img.height = app.h;

    document.getElementById('heroWinTitle').textContent = app.title;
    document.getElementById('heroWinBadge').textContent = app.badge;
    document.getElementById('heroWinCaption').textContent = app.caption;
    
    var buyBtn = document.getElementById('heroWinBuyBtn');
    buyBtn.href = app.buyUrl;
    buyBtn.innerHTML = app.buyText;
}

function openHeroLightbox() {
    var app = HERO_APPS[currentHeroAppKey];
    if (!app) return;
    openUiLightbox(app.src, app.title, app.badge, app.caption, app.buyUrl, app.buyText);
}

// Update filterPersona to also sync hero stage
var origFilterPersona = window.filterPersona;
function filterPersona(persona, btn) {
    document.querySelectorAll('.persona-tab').forEach(function(t) {
        t.classList.remove('active');
        t.style.background = '#0f172a';
        t.style.color = '#94a3b8';
        t.style.borderColor = '#334155';
    });
    btn.classList.add('active');
    btn.style.background = '#1e293b';
    btn.style.color = '#f8fafc';
    btn.style.borderColor = '#38bdf8';

    var cards = document.querySelectorAll('#products .card');
    cards.forEach(function(card) {
        var p = card.getAttribute('data-persona') || '';
        if (persona === 'all' || p.indexOf(persona) !== -1) {
            card.style.display = 'flex';
        } else {
            card.style.display = 'none';
        }
    });

    if (persona === 'creators') {
        switchHeroApp('cutflow');
        var t = document.querySelector('.demo-tab[onclick*="cutflow"]');
        if (t && typeof switchDemo === 'function') switchDemo('cutflow', t);
    } else if (persona === 'resellers') {
        switchHeroApp('palletprofit');
        var t = document.querySelector('.demo-tab[onclick*="pallet"]');
        if (t && typeof switchDemo === 'function') switchDemo('pallet', t);
    } else if (persona === 'agencies') {
        switchHeroApp('agencypixel');
        var t = document.querySelector('.demo-tab[onclick*="scrubber"]');
        if (t && typeof switchDemo === 'function') switchDemo('scrubber', t);
    } else if (persona === 'all') {
        switchHeroApp('cutflow');
    }
}
</script>
"""

# Replace existing filterPersona definition in index.html to avoid duplicate declaration
html = re.sub(r'function filterPersona\(persona,\s*btn\)[\s\S]*?\}\s*</script>', '</script>', html)

body_close_pos = html.rfind("</body>")
if body_close_pos != -1:
    html = html[:body_close_pos] + "\n" + COMMON_LIGHTBOX_HTML + "\n" + COMMON_LIGHTBOX_JS + "\n" + HERO_JS + "\n" + html[body_close_pos:]

with open(INDEX_PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("index.html upgraded successfully!")
