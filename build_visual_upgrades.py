import os, re, json

BASE = r"C:\Users\Shawn\Desktop\profiles\newnew\home\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite"

# Map apps
APP_DATA = {
    "cutflow": {
        "id": "cutflow",
        "name": "CutFlow Pro",
        "badge": "v1.0 Desktop Edition",
        "title": "CutFlow Pro v1.0",
        "img": "/assets/media/cutflow-ui.webp?v=20261115",
        "full_img": "https://getapexlocal.com/assets/media/cutflow-ui.webp",
        "alt": "CutFlow Pro offline Windows 11 desktop UI automatically removing silent pauses from MP4 video",
        "metric": "-35 dB Auto-Cut",
        "caption": "Local audio waveform visualizer and multi-track silence-cutting engine with -14 LUFS broadcast normalization.",
        "buy_url": "https://apexlocallabs.gumroad.com/l/cutflow-pro",
        "buy_text": "Buy CutFlow Pro ($49) &rarr;",
        "persona": "creators",
        "status_tag": "● LOCAL AUDIO WAVEFORM ENGINE READY"
    },
    "clipbounty": {
        "id": "clipbounty",
        "name": "ClipBounty Studio",
        "badge": "v1.0 Desktop Edition",
        "title": "ClipBounty Studio v1.0",
        "img": "/assets/media/clipbounty-ui.webp?v=20261115",
        "full_img": "https://getapexlocal.com/assets/media/clipbounty-ui.webp",
        "alt": "ClipBounty Studio offline Windows 11 desktop UI rendering 9:16 split-screen vertical video hooks",
        "metric": "9:16 Batch Engine",
        "caption": "Dual-pane GPU video pipeline generating vertical TikTok and YouTube Shorts with burned captions.",
        "buy_url": "https://apexlocallabs.gumroad.com/l/clipbounty-studio",
        "buy_text": "Buy ClipBounty Studio ($49) &rarr;",
        "persona": "creators",
        "status_tag": "● DUAL-PANE GPU PIPELINE ACTIVE"
    },
    "palletprofit": {
        "id": "palletprofit",
        "name": "PalletProfit Pro",
        "badge": "v1.1.1 Desktop Edition",
        "title": "PalletProfit Pro v1.1.1",
        "img": "/assets/media/palletprofit-ui.webp?v=20261115",
        "full_img": "https://getapexlocal.com/assets/media/palletprofit-ui.webp",
        "alt": "PalletProfit Pro offline Windows 11 desktop UI auditing wholesale liquidation manifests and calculating max bids",
        "metric": "10k Rows in 0.8s",
        "caption": "High-speed liquidation manifest auditor calculating maximum safe bids with automated freight and marketplace fees.",
        "buy_url": "https://apexlocallabs.gumroad.com/l/palletprofit-pro",
        "buy_text": "Buy PalletProfit Pro ($39) &rarr;",
        "persona": "resellers",
        "status_tag": "● 50,000 ROW MANIFEST ENGINE READY"
    },
    "showbuilder": {
        "id": "showbuilder",
        "name": "ShowBuilder Pro",
        "badge": "v1.0 Desktop Edition",
        "title": "ShowBuilder Pro v1.0",
        "img": "/assets/media/showbuilder-ui.webp?v=20261115",
        "full_img": "https://getapexlocal.com/assets/media/showbuilder-ui.webp",
        "alt": "ShowBuilder Pro offline Windows 11 desktop UI converting barcode scans to Whatnot and eBay CSV imports",
        "metric": "1-Click Whatnot CSV",
        "caption": "Hardware USB barcode scanner station generating instant Whatnot Live Show and eBay Seller Hub inventory CSVs.",
        "buy_url": "https://apexlocallabs.gumroad.com/l/showbuilder-pro",
        "buy_text": "Buy ShowBuilder Pro ($49) &rarr;",
        "persona": "resellers",
        "status_tag": "● HARDWARE SCANNER PORT CONNECTED"
    },
    "datascrubber": {
        "id": "datascrubber",
        "name": "DataScrubber Pro",
        "badge": "v1.0 Desktop Edition",
        "title": "DataScrubber Pro v1.0",
        "img": "/assets/media/datascrubber-ui.webp?v=20261115",
        "full_img": "https://getapexlocal.com/assets/media/datascrubber-ui.webp",
        "alt": "DataScrubber Pro offline Windows 11 desktop UI deduplicating and cleaning 50k row CSV lead spreadsheets in RAM",
        "metric": "50k+ Rows Offline",
        "caption": "Zero-telemetry local RAM cleaner removing spam traps, syntax errors, and duplicates from enterprise CSV files.",
        "buy_url": "https://apexlocallabs.gumroad.com/l/datascrubber-pro",
        "buy_text": "Buy DataScrubber Pro ($39) &rarr;",
        "persona": "agencies",
        "status_tag": "● ZERO-TELEMETRY RAM HYGIENE ENGINE"
    },
    "agencypixel": {
        "id": "agencypixel",
        "name": "AgencyPixel Hunter Pro",
        "badge": "v2.4 Desktop Edition",
        "title": "AgencyPixel Hunter Pro v2.4",
        "img": "/assets/media/agencypixel-ui.webp?v=20261115",
        "full_img": "https://getapexlocal.com/assets/media/agencypixel-ui.webp",
        "alt": "AgencyPixel Hunter Pro offline Windows 11 desktop UI detecting Meta and TikTok ad pixels on business websites",
        "metric": "Meta/TikTok Pixel Scan",
        "caption": "Multi-threaded local web audit crawler scanning client domains for missing Meta, Google, and TikTok tracking pixels.",
        "buy_url": "https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro",
        "buy_text": "Buy AgencyPixel Hunter Pro ($59) &rarr;",
        "persona": "agencies",
        "status_tag": "● MULTI-THREADED AUDIT THREADS ACTIVE"
    }
}

print("App data prepared successfully.")
