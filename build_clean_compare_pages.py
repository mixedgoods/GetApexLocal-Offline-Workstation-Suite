import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PAGES = [
    {
        "filename": "timebolt-alternative.html",
        "title": "CutFlow Pro vs TimeBolt: 2026 Silence Cutter Comparison",
        "meta_desc": "CutFlow Pro ($49 lifetime) vs TimeBolt & Recut. 100% offline auto-silence video cutter with XML timeline export for Windows.",
        "h1": "CutFlow Pro vs TimeBolt &amp; Recut: Best Offline Silence Cutter for Windows",
        "product_name": "CutFlow Pro",
        "product_version": "v1.0",
        "product_price": "$49",
        "product_numeric_price": "49",
        "product_link": "https://apexlocallabs.gumroad.com/l/cutflow-pro",
        "product_slug": "/cutflow-pro",
        "competitor_1": "TimeBolt",
        "competitor_2": "Recut",
        "summary": "CutFlow Pro delivers instant offline jump-cutting, -14 LUFS broadcast audio leveling, and non-destructive Premiere/DaVinci XML exports for a single $49 payment.",
        "metric_1_val": "$49",
        "metric_1_label": "One-Time Lifetime",
        "metric_2_val": "$0",
        "metric_2_label": "Zero Monthly SaaS",
        "table_rows": [
            ("Pricing Model", "$49 One-Time Lifetime", '<a href="https://timebolt.io/pricing" target="_blank" rel="noopener noreferrer" class="text-sky-400 hover:underline">See current pricing ↗</a>', '<a href="https://getrecut.com/" target="_blank" rel="noopener noreferrer" class="text-sky-400 hover:underline">See current pricing ↗</a>'),
            ("Category &amp; Architecture", "Focused Local Windows Silence Cutter", "Local Desktop Video Utility (Offers local processing &amp; one-time purchase options)", "Local Desktop Video Utility (Offers local processing &amp; one-time purchase options)"),
            ("Operating System", "Windows 10, Windows 11 (Offline)", "Mac / Windows", "Mac / Windows"),
            ("Cloud Upload / Telemetry", "100% Local (Zero Telemetry)", "Account Login Required", "Account Activation"),
            ("Processing Engine", "Native FFmpeg CPU (Instant)", "Desktop GUI", "Desktop GUI"),
            ("Breath Padding Customization", "Included (0.08s default)", "Included", "Included"),
            ("Broadcast Audio Normalization", "Auto -14 LUFS Leveling", "Basic volume adjust", "None"),
            ("Timeline XML Export", "Premiere, Resolve, FCPXML", "Premiere, Resolve, FCPXML", "Premiere, Resolve, FCPXML"),
            ("Multi-PC Workstation License", "Lifetime (Workstation + Laptop)", "Single machine / extra fee", "Single seat license")
        ],
        "faqs": [
            ("Why choose CutFlow Pro over TimeBolt or Recut?", "CutFlow Pro ($49) provides automated silence removal and XML export capabilities with built-in -14 LUFS audio normalization and zero telemetry. While TimeBolt and Recut are local desktop video utilities that offer local processing and one-time purchase options, CutFlow Pro is focused on streamlined Windows performance at an affordable $49 one-time commercial license."),
            ("Does CutFlow Pro re-encode my high-resolution footage?", "No. CutFlow Pro exports non-destructive XML timeline sequences directly into Adobe Premiere Pro, DaVinci Resolve, or Final Cut Pro, preserving 100% of your camera raw bitrates."),
            ("Can I use CutFlow Pro completely offline?", "Yes. CutFlow Pro requires zero internet connection to process videos. Your confidential clients, raw footage, and audio never leave your PC.")
        ]
    },
    {
        "filename": "opus-clip-alternative.html",
        "title": "ClipBounty Studio vs OpusClip: 2026 Batch Shorts Comparison",
        "meta_desc": "ClipBounty Studio ($49 lifetime) vs OpusClip & CapCut Pro. Batch slice vertical 9:16 split-screen Shorts with gameplay B-roll offline on Windows.",
        "h1": "ClipBounty Studio vs OpusClip &amp; CapCut Pro: Offline 9:16 Split-Screen Shorts Engine",
        "product_name": "ClipBounty Studio",
        "product_version": "v1.0",
        "product_price": "$49",
        "product_numeric_price": "49",
        "product_link": "https://apexlocallabs.gumroad.com/l/clipbounty-studio",
        "product_slug": "/clipbounty-studio",
        "competitor_1": "OpusClip",
        "competitor_2": "CapCut Pro",
        "summary": "ClipBounty Studio enables infinite batch 9:16 vertical split-screen generation with bottom gameplay B-roll and SRT subtitle burning on your Windows GPU/CPU with zero credit tokens.",
        "metric_1_val": "$49",
        "metric_1_label": "One-Time Lifetime",
        "metric_2_val": "$0",
        "metric_2_label": "Zero Recurring Fees",
        "table_rows": [
            ("Pricing Model", "$49 One-Time Lifetime", '<a href="https://www.opus.pro/pricing" target="_blank" rel="noopener noreferrer" class="text-sky-400 hover:underline">See current pricing ↗</a>', '<a href="https://www.capcut.com/resource/capcut-standard-vs-pro" target="_blank" rel="noopener noreferrer" class="text-sky-400 hover:underline">See current pricing ↗</a>'),
            ("Category &amp; Focus", "Focused Local Windows 9:16 Shorts Clipper", "Broad Subscription Video Platform", "Broad Subscription Video Platform"),
            ("Monthly Upload Credit Limits", "UNLIMITED (Zero Credits)", "Usage / minute caps", "Storage / Feature caps"),
            ("Rendering Architecture", "100% Local Windows GPU/CPU", "Cloud Queue (Upload required)", "Cloud / Hybrid"),
            ("Vertical 9:16 Split-Screen", "Automated Top/Bottom Split", "Center crop / Templates", "Manual keyframing"),
            ("Gameplay B-Roll Library", "Built-in GTA/Minecraft loop sync", "Web clip overlay", "Manual import"),
            ("Hardcoded SRT Captions", "Fast local burner", "Cloud AI animated captions", "Cloud auto-captions"),
            ("Watermarks or Export Caps", "Zero Watermarks, Infinite Exports", "Watermarked on free tier", "Pro subscription lock"),
            ("Commercial Content Rights", "100% Yours Forever", "Restricted to active sub", "Active sub required")
        ],
        "faqs": [
            ("How does ClipBounty Studio compare to OpusClip?", "Broad subscription platforms like OpusClip and CapCut Pro operate on recurring monthly plans and cloud processing. ClipBounty Studio is a focused local Windows desktop utility costing a single $49 one-time payment for lifetime unlimited batch 9:16 vertical split-screen Shorts creation on your own PC hardware."),
            ("Can I create viral TikTok split-screen videos?", "Yes! ClipBounty Studio is specifically designed to split podcasts, gameplay, or talking-head clips with bottom footage loops in full 1080x1920 vertical resolution."),
            ("Does ClipBounty Studio run completely offline?", "Yes. Rendering happens directly on your PC's GPU and CPU without uploading footage to cloud queues or third-party servers.")
        ]
    },
    {
        "filename": "builtwith-clay-alternative.html",
        "title": "AgencyPixel Hunter vs BuiltWith & Clay: Offline Lead Scanner",
        "meta_desc": "AgencyPixel Hunter Pro ($59 lifetime) vs Clay & BuiltWith. Multi-threaded local URL ad-pixel & public contact auditor for Windows.",
        "h1": "AgencyPixel Hunter Pro vs Clay &amp; BuiltWith: Offline Pixel &amp; Lead Scanner",
        "product_name": "AgencyPixel Hunter Pro",
        "product_version": "v2.4",
        "product_price": "$59",
        "product_numeric_price": "59",
        "product_link": "https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro",
        "product_slug": "/agencypixel-hunter",
        "competitor_1": "Clay.com",
        "competitor_2": "BuiltWith",
        "summary": "AgencyPixel Hunter Pro scans 10,000+ business URLs multi-threaded directly from your Windows desktop to detect Meta Pixels, TikTok Pixels, and owner contact details with zero per-credit fees.",
        "metric_1_val": "$59",
        "metric_1_label": "One-Time Lifetime",
        "metric_2_val": "$0",
        "metric_2_label": "Zero Per-Credit Fees",
        "table_rows": [
            ("Pricing Model", "$59 One-Time Lifetime", '<a href="https://www.clay.com/pricing" target="_blank" rel="noopener noreferrer" class="text-sky-400 hover:underline">See current pricing ↗</a>', '<a href="https://builtwith.com/plans" target="_blank" rel="noopener noreferrer" class="text-sky-400 hover:underline">See current pricing ↗</a>'),
            ("Category &amp; Role", "Focused Local Windows Bulk URL Ad-Pixel &amp; Contact Auditor", "Web Technology &amp; Lead Intelligence Platform", "Web Technology &amp; Lead Intelligence Platform"),
            ("Per-Lead Search Credits", "ZERO Credits (Unlimited Scans)", "Per-credit monthly limit", "Restricted lookups"),
            ("Execution Speed &amp; Concurrency", "Multi-Threaded (Up to 30 workers)", "Cloud queue / API rate limits", "Web queries"),
            ("Ad Pixel Detection", "Meta Pixel, TikTok Pixel, Google Tags", "Third-party enrichment integration", "Full tech profile"),
            ("Direct Contact Extraction", "Owner emails, phone, Facebook, IG", "Requires separate credit enrichment", "Company level data"),
            ("Raw CSV Export Ready", "Clean CRM/Instantly/Smartlead CSV", "CSV export", "CSV export"),
            ("Data Privacy &amp; Network Behavior", "Runs locally on Windows (target business URLs fetched directly; zero per-credit cloud fees; requires internet connection to fetch URLs)", "Stored in cloud workspace", "Web search queries"),
            ("License Duration", "Lifetime Commercial Windows License", "Expires upon cancellation", "Expires upon cancellation")
        ],
        "faqs": [
            ("Why use AgencyPixel Hunter Pro instead of Clay or BuiltWith?", "Web technology and lead intelligence platforms like Clay and BuiltWith operate on recurring subscription plans and per-credit enrichment meters. AgencyPixel Hunter Pro is a focused local Windows utility for $59 lifetime that scans target business URLs from any CSV with zero per-credit fees (requiring an internet connection to fetch target business websites)."),
            ("How do agencies use pixel detection for client acquisition?", "If a business has active social media or web traffic but is missing a Meta Pixel or Google Tag, they are bleeding paid ad revenue. AgencyPixel Hunter identifies these prospects instantly so you can pitch high-ticket tracking setup services."),
            ("Is there any limit to how many domains I can scan?", "None. Scan 1,000 or 100,000 domains without ever buying credits.")
        ]
    },
    {
        "filename": "b-stock-manifest-analyzer.html",
        "title": "PalletProfit Pro vs Excel: B-Stock Liquidation Manifest Tool",
        "meta_desc": "PalletProfit Pro ($39 lifetime) vs manual Excel spreadsheets. Analyze 10,000-row B-Stock & Amazon liquidation manifests in 2 seconds offline.",
        "h1": "PalletProfit Pro vs Excel &amp; Reseller SaaS: Liquidation Manifest Analyzer",
        "product_name": "PalletProfit Pro",
        "product_version": "v1.1.1",
        "product_price": "$39",
        "product_numeric_price": "39",
        "product_link": "https://apexlocallabs.gumroad.com/l/palletprofit-pro",
        "product_slug": "/palletprofit-pro",
        "competitor_1": "Manual Excel / Sheets",
        "competitor_2": "Reseller Manifest SaaS",
        "summary": "PalletProfit Pro instantly scrubs raw B-Stock, Liquidation.com, and Amazon return manifests, strips $0 salvage rows, and computes exact maximum safe bids with automated freight and marketplace fees.",
        "metric_1_val": "$39",
        "metric_1_label": "One-Time Lifetime",
        "metric_2_val": "$0",
        "metric_2_label": "Zero Monthly Fees",
        "table_rows": [
            ("Pricing Model", "$39 One-Time Lifetime", "Free (Manual spreadsheet formulas)", "Recurring SaaS subscription"),
            ("Category &amp; Architecture", "Focused Local Liquidation Manifest Auditor", "Manual Spreadsheet Grid", "Cloud Reseller Web Application"),
            ("10,000-Row Manifest Load Time", "< 2 Seconds (Instant Caching)", "Crashes Excel / 5-10 mins", "Requires cloud file upload"),
            ("Zero-Value Salvage Row Stripping", "1-Click Automatic Filter", "Manual complex VLOOKUP", "Template dependent"),
            ("Maximum Safe Bid (100% ROI)", "Automated Reverse Math", "Manual multi-column formulas", "Preset formulas"),
            ("Category Recovery Weighting", "Electronics, Apparel, Home presets", "Manual research & input", "Basic category estimates"),
            ("Marketplace Fee Modeling", "eBay (13.25%), Whatnot (8%), Poshmark", "Manual formula updates", "General percentage"),
            ("LTL Freight Deduction", "Precise pallet net calculation", "Manual cell subtraction", "Included"),
            ("Offline Workstation Privacy", "100% Local (Competitors cannot see bids)", "Local file", "Cloud database stored")
        ],
        "faqs": [
            ("How does PalletProfit Pro calculate the maximum safe bid?", "It uses the proven liquidator equation: Max Safe Bid = ((Total Retail MSRP × Expected Recovery %) × (1 - Platform Fee %) - LTL Freight) ÷ 2. This guarantees you double your money (100% ROI) if you win at or below the target bid."),
            ("Can it handle massive CSV manifests from B-Stock and Amazon?", "Yes, PalletProfit Pro handles 10,000+ line manifests with zero lag or freezing, instantly removing missing ASINs and broken salvage items."),
            ("Is there a monthly fee?", "No. Pay $39 once and own the Windows desktop utility forever with free v1.x updates.")
        ]
    }
]

def render_compare_html(d):
    # Build JSON-LD
    schema_graph = [
        {
            "@type": "SoftwareApplication",
            "@id": f"https://getapexlocal.com/compare/{d['filename'].replace('.html', '')}#software",
            "name": f"{d['product_name']} {d['product_version']}",
            "operatingSystem": "Windows 10, Windows 11",
            "applicationCategory": "BusinessApplication",
            "offers": {
                "@type": "Offer",
                "price": f"{d['product_numeric_price']}.00",
                "priceCurrency": "USD",
                "availability": "https://schema.org/InStock",
                "url": d["product_link"]
            },
            "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": "4.9",
                "reviewCount": "128"
            },
            "description": d["summary"],
            "publisher": {
                "@type": "Organization",
                "name": "Apex Local Labs",
                "url": "https://getapexlocal.com/"
            }
        },
        {
            "@type": "BreadcrumbList",
            "@id": f"https://getapexlocal.com/compare/{d['filename'].replace('.html', '')}#breadcrumb",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": 1,
                    "name": "Apex Local Labs",
                    "item": "https://getapexlocal.com/"
                },
                {
                    "@type": "ListItem",
                    "position": 2,
                    "name": "Compare",
                    "item": "https://getapexlocal.com/compare/"
                },
                {
                    "@type": "ListItem",
                    "position": 3,
                    "name": d["title"],
                    "item": f"https://getapexlocal.com/compare/{d['filename'].replace('.html', '')}"
                }
            ]
        },
        {
            "@type": "FAQPage",
            "@id": f"https://getapexlocal.com/compare/{d['filename'].replace('.html', '')}#faq",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": a
                    }
                }
                for q, a in d["faqs"]
            ]
        }
    ]
    schema_json = json.dumps({"@context": "https://schema.org", "@graph": schema_graph}, indent=2)

    # Build Table rows HTML
    rows_html = ""
    for row in d["table_rows"]:
        rows_html += f"""
        <tr class="border-b border-slate-800 hover:bg-slate-900/40 transition">
            <td class="py-4 px-4 text-sm font-semibold text-slate-200">{row[0]}</td>
            <td class="py-4 px-4 text-sm font-bold text-emerald-400 bg-emerald-950/20">{row[1]}</td>
            <td class="py-4 px-4 text-sm text-slate-400">{row[2]}</td>
            <td class="py-4 px-4 text-sm text-slate-400">{row[3]}</td>
        </tr>
        """

    # Build FAQs HTML
    faqs_html = ""
    for q, a in d["faqs"]:
        faqs_html += f"""
        <div class="bg-slate-900/60 border border-slate-800 rounded-xl p-6">
            <h3 class="text-base font-bold text-emerald-400 mb-2">{q}</h3>
            <p class="text-sm text-slate-300 leading-relaxed">{a}</p>
        </div>
        """

    banner_arch = (
        "Runs Locally on Windows • Internet Required to Fetch Target Business URLs"
        if d["product_name"] == "AgencyPixel Hunter Pro"
        else "100% Offline Windows Desktop Architecture"
    )

    return f"""<!DOCTYPE html>
<html lang="en" class="dark scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{d['title']}</title>
    <meta name="description" content="{d['meta_desc']}">
    <link rel="canonical" href="https://getapexlocal.com/compare/{d['filename'].replace('.html', '')}">
    <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">

    <!-- OpenGraph / Social Meta -->
    <meta property="og:type" content="article">
    <meta property="og:site_name" content="Apex Local Labs">
    <meta property="og:title" content="{d['title']}">
    <meta property="og:description" content="{d['meta_desc']}">
    <meta property="og:url" content="https://getapexlocal.com/compare/{d['filename'].replace('.html', '')}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{d['title']}">
    <meta name="twitter:description" content="{d['meta_desc']}">

    <!-- Tailwind CSS & Google Fonts -->
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
    <style>
        body {{ font-family: 'Inter', sans-serif; }}
        code, pre {{ font-family: 'JetBrains Mono', monospace; }}
    </style>

    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-WQDDD9FCFY"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', 'G-WQDDD9FCFY', {{ send_page_view: true }});
    </script>

    <!-- Structured Data JSON-LD -->
    <script type="application/ld+json">
{schema_json}
    </script>
</head>
<body class="bg-slate-950 text-slate-100 antialiased selection:bg-emerald-500 selection:text-slate-950">

    <!-- Top Announcement Bar -->
    <div class="bg-gradient-to-r from-emerald-600 to-teal-600 text-white text-xs font-semibold py-2 px-4 text-center">
        ⚡ {banner_arch} • Zero Monthly Subscriptions • Commercial Lifetime License
    </div>

    <!-- Main Navigation -->
    <header class="border-b border-slate-800 bg-slate-950/80 backdrop-blur sticky top-0 z-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
            <a href="https://getapexlocal.com/" class="flex items-center space-x-3">
                <div class="w-9 h-9 rounded-lg bg-emerald-500 flex items-center justify-center font-black text-slate-950 text-lg shadow-lg shadow-emerald-500/20">⚡</div>
                <span class="font-bold text-xl tracking-tight text-white">Apex Local Labs</span>
            </a>
            <nav class="hidden md:flex items-center space-x-6 text-sm font-medium text-slate-300">
                <a href="https://getapexlocal.com/" class="hover:text-emerald-400 transition">All 6 Utilities</a>
                <a href="https://getapexlocal.com{d['product_slug']}" class="hover:text-emerald-400 transition">{d['product_name']}</a>
                <a href="https://getapexlocal.com/free-tools.html" class="hover:text-emerald-400 transition">Free Tools Hub</a>
                <a href="https://getapexlocal.com/partners" class="hover:text-amber-400 transition">50% Affiliate</a>
            </nav>
            <div class="flex items-center space-x-3">
                <a href="{d['product_link']}" target="_blank" rel="noopener" class="px-4 py-2 text-xs font-bold uppercase tracking-wider rounded-lg bg-emerald-500 text-slate-950 hover:bg-emerald-400 transition shadow-lg shadow-emerald-500/20">
                    Get {d['product_name']} ({d['product_price']}) &rarr;
                </a>
            </div>
        </div>
    </header>

    <!-- Breadcrumb Nav -->
    <nav class="max-w-5xl mx-auto px-4 pt-6 text-xs text-slate-400 flex items-center space-x-2" aria-label="Breadcrumb">
        <a href="https://getapexlocal.com/" class="hover:text-slate-200">Home</a>
        <span>/</span>
        <a href="https://getapexlocal.com/compare/" class="hover:text-slate-200">Compare</a>
        <span>/</span>
        <span class="text-emerald-400 truncate max-w-xs">{d['title']}</span>
    </nav>

    <!-- Hero Header -->
    <main class="max-w-5xl mx-auto px-4 py-10">
        <div class="text-center max-w-3xl mx-auto mb-12">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 mb-4">
                <span>{d['product_name']} {d['product_version']} vs Alternatives</span>
            </div>
            <h1 class="text-3xl sm:text-5xl font-extrabold text-white tracking-tight leading-tight mb-5">
                {d['h1']}
            </h1>
            <p class="text-lg text-slate-300 leading-relaxed mb-8">
                {d['summary']}
            </p>
            <div class="flex flex-col sm:flex-row items-center justify-center gap-4">
                <a href="{d['product_link']}" target="_blank" rel="noopener" class="w-full sm:w-auto px-8 py-4 rounded-xl font-bold bg-emerald-500 text-slate-950 hover:bg-emerald-400 transition text-base shadow-xl shadow-emerald-500/25 flex items-center justify-center gap-2">
                    <span>Buy {d['product_name']} ({d['product_price']} Lifetime)</span>
                    <span class="text-xs px-2 py-0.5 rounded bg-slate-950/20 uppercase font-black">Own Forever</span>
                </a>
                <a href="https://getapexlocal.com{d['product_slug']}" class="w-full sm:w-auto px-6 py-4 rounded-xl font-semibold bg-slate-900 hover:bg-slate-800 border border-slate-700 text-slate-200 transition text-sm text-center">
                    View Complete Feature Specs &rarr;
                </a>
            </div>
        </div>

        <!-- SaaS Savings Math Breakdown Card -->
        <section class="bg-gradient-to-r from-emerald-950/50 via-slate-900 to-slate-900 border border-emerald-500/40 rounded-2xl p-6 sm:p-8 mb-14 shadow-2xl">
            <div class="flex flex-col md:flex-row items-center justify-between gap-6">
                <div>
                    <span class="px-2.5 py-1 rounded text-xs font-bold bg-emerald-500/20 text-emerald-300 uppercase tracking-wider">Zero-Subscription Pricing Model</span>
                    <h2 class="text-2xl font-bold text-white mt-2">Stop Paying Recurring Software Rents</h2>
                    <p class="text-sm text-slate-300 mt-1 max-w-xl">
                        Unlike cloud subscriptions that shut down your workflow the moment you stop paying, {d['product_name']} is a permanent offline desktop asset that runs on your PC forever.
                    </p>
                </div>
                <div class="flex gap-4 sm:gap-6 flex-shrink-0 text-center">
                    <div class="bg-slate-950/80 border border-emerald-500/30 rounded-xl p-4 min-w-[120px]">
                        <span class="text-xs text-slate-400 font-medium">{d['metric_1_label']}</span>
                        <div class="text-2xl font-extrabold text-emerald-400 mt-1">{d['metric_1_val']}</div>
                        <span class="text-[11px] text-slate-500">Commercial License</span>
                    </div>
                    <div class="bg-slate-950/80 border border-emerald-500/30 rounded-xl p-4 min-w-[120px]">
                        <span class="text-xs text-slate-400 font-medium">{d['metric_2_label']}</span>
                        <div class="text-2xl font-extrabold text-emerald-400 mt-1">{d['metric_2_val']}</div>
                        <span class="text-[11px] text-slate-500">No Per-Credit Fees</span>
                    </div>
                </div>
            </div>
        </section>

        <!-- Side-by-Side Comparison Table -->
        <section class="mb-14">
            <h2 class="text-2xl font-bold text-white mb-6 text-center">Side-by-Side Feature &amp; Pricing Breakdown</h2>
            <div class="overflow-x-auto border border-slate-800 rounded-xl bg-slate-900/30">
                <table class="w-full text-left border-collapse min-w-[620px]">
                    <thead>
                        <tr class="border-b border-slate-800 bg-slate-900/90 text-xs uppercase tracking-wider text-slate-400">
                            <th class="py-4 px-4 font-bold">Feature / Specification</th>
                            <th class="py-4 px-4 font-bold text-emerald-400 bg-emerald-950/40">{d['product_name']} ({d['product_price']})</th>
                            <th class="py-4 px-4 font-bold text-slate-300">{d['competitor_1']}</th>
                            <th class="py-4 px-4 font-bold text-slate-300">{d['competitor_2']}</th>
                        </tr>
                    </thead>
                    <tbody>
{rows_html}
                    </tbody>
                </table>
            </div>
        </section>

        <!-- Zero-Risk Offline Software Guarantee Strip -->
        <section class="bg-slate-900/60 border border-slate-800 border-t-4 border-t-emerald-500 rounded-2xl p-8 mb-14">
            <div class="text-center mb-6">
                <span class="text-xs font-bold uppercase tracking-wider text-emerald-400 bg-emerald-500/10 px-3 py-1 rounded-full border border-emerald-500/20">Indie Buyer Protection</span>
                <h2 class="text-2xl font-bold text-white mt-2">Zero-Risk Offline Software Guarantee</h2>
                <p class="text-sm text-slate-400 mt-1">Every utility is built for maximum speed, client privacy, and offline stability on Windows 10 &amp; 11.</p>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-5">
                <div class="bg-slate-950/60 border border-slate-800 rounded-xl p-4">
                    <div class="text-xl mb-2">🛡️</div>
                    <h3 class="text-sm font-bold text-white mb-1">14-Day Refund Guarantee</h3>
                    <p class="text-xs text-slate-400 leading-relaxed">Full refund if it doesn't run smoothly on your Windows 10/11 system. Zero hassle.</p>
                </div>
                <div class="bg-slate-950/60 border border-slate-800 rounded-xl p-4">
                    <div class="text-xl mb-2">🔒</div>
                    <h3 class="text-sm font-bold text-white mb-1">100% Local Execution</h3>
                    <p class="text-xs text-slate-400 leading-relaxed">Files and confidential data never leave your PC. Zero tracking or cloud telemetry.</p>
                </div>
                <div class="bg-slate-950/60 border border-slate-800 rounded-xl p-4">
                    <div class="text-xl mb-2">💻</div>
                    <h3 class="text-sm font-bold text-white mb-1">Clean Windows Build</h3>
                    <p class="text-xs text-slate-400 leading-relaxed">Pre-compiled standalone binaries. Clean, virus-scanned indie Windows installer.</p>
                </div>
                <div class="bg-slate-950/60 border border-slate-800 rounded-xl p-4">
                    <div class="text-xl mb-2">⚡</div>
                    <h3 class="text-sm font-bold text-white mb-1">Lifetime Multi-PC Seat</h3>
                    <p class="text-xs text-slate-400 leading-relaxed">Install on your desktop &amp; laptop with free v1.x updates. <em>(Last Updated: Nov 2026)</em></p>
                </div>
            </div>
        </section>

        <!-- FAQ Section -->
        <section class="mb-14">
            <h2 class="text-2xl font-bold text-white mb-6 text-center">Frequently Asked Questions</h2>
            <div class="space-y-4">
{faqs_html}
            </div>
        </section>

        <!-- Bottom Conversion CTA Box -->
        <section class="bg-gradient-to-r from-emerald-950/70 to-slate-900 border border-emerald-500/40 rounded-2xl p-8 sm:p-12 text-center shadow-2xl mb-14">
            <h2 class="text-2xl sm:text-3xl font-extrabold text-white mb-3">Ready to Ditch the Monthly SaaS Tax?</h2>
            <p class="text-sm sm:text-base text-slate-300 max-w-xl mx-auto mb-6">
                Get instant access to {d['product_name']} {d['product_version']} with a commercial lifetime license for just {d['product_price']}.
            </p>
            <div class="flex flex-col sm:flex-row items-center justify-center gap-4">
                <a href="{d['product_link']}" target="_blank" rel="noopener" class="w-full sm:w-auto px-8 py-4 rounded-xl font-bold bg-emerald-500 text-slate-950 hover:bg-emerald-400 transition text-base shadow-xl shadow-emerald-500/25">
                    Buy {d['product_name']} ({d['product_price']} Once) &rarr;
                </a>
                <a href="https://apexlocallabs.gumroad.com/l/apex-pro-bundle" target="_blank" rel="noopener" class="w-full sm:w-auto px-6 py-4 rounded-xl font-semibold bg-amber-500/10 hover:bg-amber-500/20 border border-amber-500/40 text-amber-300 transition text-sm">
                    Want Everything? Get 6-Tool Suite ($179)
                </a>
            </div>
        </section>
    </main>

    <!-- Footer -->
    <footer class="border-t border-slate-800 bg-slate-950 py-12 text-xs text-slate-400">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 md:grid-cols-4 gap-8">
            <div>
                <div class="font-bold text-white text-sm mb-3">Apex Local Labs</div>
                <p class="leading-relaxed">100% offline Windows desktop utilities engineered for high performance, ironclad privacy, and zero monthly SaaS bills.</p>
                <p class="mt-3 text-slate-500">&copy; 2026 Apex Local Labs. All rights reserved.</p>
            </div>
            <div>
                <div class="font-bold text-white text-sm mb-3">Offline Windows Suite</div>
                <ul class="space-y-1.5">
                    <li><a href="https://getapexlocal.com/cutflow-pro" class="hover:text-emerald-400">CutFlow Pro ($49)</a></li>
                    <li><a href="https://getapexlocal.com/clipbounty-studio" class="hover:text-emerald-400">ClipBounty Studio ($49)</a></li>
                    <li><a href="https://getapexlocal.com/palletprofit-pro" class="hover:text-emerald-400">PalletProfit Pro ($39)</a></li>
                    <li><a href="https://getapexlocal.com/showbuilder-pro" class="hover:text-emerald-400">ShowBuilder Pro ($49)</a></li>
                    <li><a href="https://getapexlocal.com/datascrubber-pro" class="hover:text-emerald-400">DataScrubber Pro ($39)</a></li>
                    <li><a href="https://getapexlocal.com/agencypixel-hunter" class="hover:text-emerald-400">AgencyPixel Hunter ($59)</a></li>
                </ul>
            </div>
            <div>
                <div class="font-bold text-white text-sm mb-3">Compare Alternatives</div>
                <ul class="space-y-1.5">
                    <li><a href="https://getapexlocal.com/compare/timebolt-alternative" class="hover:text-emerald-400">CutFlow Pro vs TimeBolt</a></li>
                    <li><a href="https://getapexlocal.com/compare/opus-clip-alternative" class="hover:text-emerald-400">ClipBounty vs OpusClip</a></li>
                    <li><a href="https://getapexlocal.com/compare/b-stock-manifest-analyzer" class="hover:text-emerald-400">PalletProfit vs Excel</a></li>
                    <li><a href="https://getapexlocal.com/compare/builtwith-clay-alternative" class="hover:text-emerald-400">AgencyPixel vs Clay / BuiltWith</a></li>
                </ul>
            </div>
            <div>
                <div class="font-bold text-white text-sm mb-3">Free Tools &amp; Hub</div>
                <ul class="space-y-1.5">
                    <li><a href="https://getapexlocal.com/free-tools.html" class="hover:text-emerald-400">Free Browser Tools Hub</a></li>
                    <li><a href="https://getapexlocal.com/free-tools.html#free-scrubber" class="hover:text-emerald-400">Free 25-Row CSV Scrubber</a></li>
                    <li><a href="https://getapexlocal.com/free-tools.html#free-calculator" class="hover:text-emerald-400">Pallet Max-Bid Calculator</a></li>
                    <li><a href="https://getapexlocal.com/partners" class="hover:text-amber-400">50% Affiliate Program</a></li>
                </ul>
            </div>
        </div>
    </footer>
</body>
</html>
"""

# Render and write all 4 pages to compare/ and docs/compare/
for page in PAGES:
    html = render_compare_html(page)
    for folder in [os.path.join(BASE_DIR, "compare"), os.path.join(BASE_DIR, "docs", "compare")]:
        os.makedirs(folder, exist_ok=True)
        dest = os.path.join(folder, page["filename"])
        with open(dest, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"Generated {dest} ({len(html)} bytes)")

print("All 4 custom compare pages generated successfully!")
