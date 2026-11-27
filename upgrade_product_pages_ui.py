import os, re
from lightbox_assets import COMMON_LIGHTBOX_CSS, COMMON_LIGHTBOX_HTML, COMMON_LIGHTBOX_JS

BASE = r"C:\Users\Shawn\Desktop\profiles\newnew\home\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite"

PAGES = [
    {
        "file": "cutflow-pro.html",
        "app_name": "CutFlow Pro",
        "title": "CutFlow Pro v1.0",
        "badge": "v1.0 Desktop Edition",
        "img": "/assets/media/cutflow-ui.webp?v=20261115",
        "full_img": "https://getapexlocal.com/assets/media/cutflow-ui.webp",
        "alt": "CutFlow Pro offline Windows 11 desktop UI automatically removing silent pauses from MP4 video",
        "width": 948,
        "height": 796,
        "caption": "Local audio waveform visualizer and multi-track silence-cutting engine with -14 LUFS broadcast normalization.",
        "buy_url": "https://apexlocallabs.gumroad.com/l/cutflow-pro",
        "buy_text": "Buy CutFlow Pro ($49) &rarr;",
        "csv_img": None
    },
    {
        "file": "clipbounty-studio.html",
        "app_name": "ClipBounty Studio",
        "title": "ClipBounty Studio v1.0",
        "badge": "v1.0 Desktop Edition",
        "img": "/assets/media/clipbounty-ui.webp?v=20261115",
        "full_img": "https://getapexlocal.com/assets/media/clipbounty-ui.webp",
        "alt": "ClipBounty Studio offline Windows 11 desktop UI rendering 9:16 split-screen vertical video hooks",
        "width": 960,
        "height": 542,
        "caption": "Dual-pane GPU video pipeline generating vertical TikTok and YouTube Shorts with burned captions.",
        "buy_url": "https://apexlocallabs.gumroad.com/l/clipbounty-studio",
        "buy_text": "Buy ClipBounty Studio ($49) &rarr;",
        "csv_img": None
    },
    {
        "file": "palletprofit-pro.html",
        "app_name": "PalletProfit Pro",
        "title": "PalletProfit Pro v1.1.1",
        "badge": "v1.1.1 Desktop Edition",
        "img": "/assets/media/palletprofit-ui.webp?v=20261115",
        "full_img": "https://getapexlocal.com/assets/media/palletprofit-ui.webp",
        "alt": "PalletProfit Pro offline Windows 11 desktop UI auditing wholesale liquidation manifests and calculating max bids",
        "width": 960,
        "height": 674,
        "caption": "High-speed liquidation manifest auditor calculating maximum safe bids with automated freight and marketplace fees.",
        "buy_url": "https://apexlocallabs.gumroad.com/l/palletprofit-pro",
        "buy_text": "Buy PalletProfit Pro ($39) &rarr;",
        "csv_img": {
            "img": "/assets/media/palletprofit-csv.webp",
            "title": "PalletProfit Pro CSV Export Audit",
            "badge": "Spreadsheet Audit View",
            "caption": "Side-by-side cleaned manifest export with MSRP, target bid, eBay fees, and net profit margin.",
            "alt": "PalletProfit Pro exported clean wholesale manifest CSV comparison preview",
            "width": 960,
            "height": 674
        }
    },
    {
        "file": "showbuilder-pro.html",
        "app_name": "ShowBuilder Pro",
        "title": "ShowBuilder Pro v1.0",
        "badge": "v1.0 Desktop Edition",
        "img": "/assets/media/showbuilder-ui.webp?v=20261115",
        "full_img": "https://getapexlocal.com/assets/media/showbuilder-ui.webp",
        "alt": "ShowBuilder Pro offline Windows 11 desktop UI converting barcode scans to Whatnot and eBay CSV imports",
        "width": 960,
        "height": 656,
        "caption": "Hardware USB barcode scanner station generating instant Whatnot Live Show and eBay Seller Hub inventory CSVs.",
        "buy_url": "https://apexlocallabs.gumroad.com/l/showbuilder-pro",
        "buy_text": "Buy ShowBuilder Pro ($49) &rarr;",
        "csv_img": {
            "img": "/assets/media/showbuilder-csv.webp",
            "title": "ShowBuilder Pro Whatnot CSV Export",
            "badge": "Inventory CSV Export",
            "caption": "Exported bulk CSV inventory spreadsheet pre-formatted for 1-click Whatnot and eBay Seller Hub uploads.",
            "alt": "ShowBuilder Pro exported clean Whatnot and eBay bulk inventory CSV spreadsheet comparison",
            "width": 960,
            "height": 656
        }
    },
    {
        "file": "datascrubber-pro.html",
        "app_name": "DataScrubber Pro",
        "title": "DataScrubber Pro v1.0",
        "badge": "v1.0 Desktop Edition",
        "img": "/assets/media/datascrubber-ui.webp?v=20261115",
        "full_img": "https://getapexlocal.com/assets/media/datascrubber-ui.webp",
        "alt": "DataScrubber Pro offline Windows 11 desktop UI deduplicating and cleaning 50k row CSV lead spreadsheets in RAM",
        "width": 960,
        "height": 704,
        "caption": "Zero-telemetry local RAM cleaner removing spam traps, syntax errors, and duplicates from enterprise CSV files.",
        "buy_url": "https://apexlocallabs.gumroad.com/l/datascrubber-pro",
        "buy_text": "Buy DataScrubber Pro ($39) &rarr;",
        "csv_img": None
    },
    {
        "file": "agencypixel-hunter.html",
        "app_name": "AgencyPixel Hunter Pro",
        "title": "AgencyPixel Hunter Pro v2.4",
        "badge": "v2.4 Desktop Edition",
        "img": "/assets/media/agencypixel-ui.webp?v=20261115",
        "full_img": "https://getapexlocal.com/assets/media/agencypixel-ui.webp",
        "alt": "AgencyPixel Hunter Pro offline Windows 11 desktop UI detecting Meta and TikTok ad pixels on business websites",
        "width": 960,
        "height": 842,
        "caption": "Multi-threaded local web audit crawler scanning client domains for missing Meta, Google, and TikTok tracking pixels.",
        "buy_url": "https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro",
        "buy_text": "Buy AgencyPixel Hunter Pro ($59) &rarr;",
        "csv_img": {
            "img": "/assets/media/agencypixel-csv.webp",
            "title": "AgencyPixel Hunter Pro Lead CSV Export",
            "badge": "Enriched Leads CSV View",
            "caption": "Enriched lead table displaying extracted business emails, detected tracking pixels, and pitch angles.",
            "alt": "AgencyPixel Hunter Pro before vs after enriched agency leads CSV output spreadsheet preview",
            "width": 960,
            "height": 842
        }
    }
]

for cfg in PAGES:
    p_path = os.path.join(BASE, cfg["file"])
    with open(p_path, "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Update JSON-LD SoftwareApplication schema with screenshot URL
    pattern = rf'("@type":\s*"SoftwareApplication"[\s\S]*?"name":\s*"[^"]*{cfg["app_name"]}[^"]*")'
    replacement = rf'\1,\n      "screenshot": "{cfg["full_img"]}"'
    html = re.sub(pattern, replacement, html)

    # 2. Add Lightbox CSS
    style_pos = html.rfind("</style>")
    if style_pos != -1 and ".ui-zoom-container" not in html:
        html = html[:style_pos] + "\n" + COMMON_LIGHTBOX_CSS + "\n" + html[style_pos:]

    # 3. Upgrade primary UI screenshot in body
    # Notice we must target only the <img> tag in the body, not the <meta property="og:image"> in head
    # The body img tag has src="/assets/media/...-ui.webp?v=20261115"
    old_img_pat = rf'<img src=[\'\"]/assets/media/{cfg["file"].split(".")[0].split("-")[0]}-ui\.webp\?v=20261115[\'\"][^>]*>'
    
    # Escape quotes for js onclick call
    escaped_caption = cfg["caption"].replace("'", "\\'")
    escaped_buy_text = cfg["buy_text"].replace("'", "\\'")

    new_img_html = f'''<div class="ui-zoom-container" onclick="openUiLightbox('{cfg["img"]}', '{cfg["title"]}', '{cfg["badge"]}', '{escaped_caption}', '{cfg["buy_url"]}', '{escaped_buy_text}')" style="border:1px solid #1f2937;margin-bottom:12px;">
                    <img src="{cfg["img"]}" alt="{cfg["alt"]}" loading="lazy" decoding="async" width="{cfg["width"]}" height="{cfg["height"]}">
                    <span class="ui-zoom-badge">🔍 Click to Inspect Full UI</span>
                </div>'''

    html = re.sub(old_img_pat, new_img_html, html, count=1)

    # 4. If CSV image exists, upgrade it too
    if cfg["csv_img"]:
        csv_cfg = cfg["csv_img"]
        old_csv_pat = rf'<img src=[\'\"]{csv_cfg["img"]}[\'\"][^>]*>'
        escaped_csv_cap = csv_cfg["caption"].replace("'", "\\'")
        
        new_csv_html = f'''<div class="ui-zoom-container" onclick="openUiLightbox('{csv_cfg["img"]}', '{csv_cfg["title"]}', '{csv_cfg["badge"]}', '{escaped_csv_cap}', '{cfg["buy_url"]}', '{escaped_buy_text}')" style="border:1px solid #374151;margin-bottom:12px;">
                    <img src="{csv_cfg["img"]}" alt="{csv_cfg["alt"]}" loading="lazy" decoding="async" width="{csv_cfg["width"]}" height="{csv_cfg["height"]}">
                    <span class="ui-zoom-badge">🔍 Click to Inspect Full Spreadsheet</span>
                </div>'''
        html = re.sub(old_csv_pat, new_csv_html, html, count=1)

    # 5. Insert Modal HTML & JS before </body>
    if "uiLightboxModal" not in html:
        body_pos = html.rfind("</body>")
        if body_pos != -1:
            html = html[:body_pos] + "\n" + COMMON_LIGHTBOX_HTML + "\n" + COMMON_LIGHTBOX_JS + "\n" + html[body_pos:]

    with open(p_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Upgraded {cfg['file']} successfully!")

print("All 6 product pages upgraded!")
