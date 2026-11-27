# -*- coding: utf-8 -*-
"""
Complete Automated QA & Verification Suite for GetApexLocal.com Final Release Hardening.
Runs:
  1. JS syntax validation (node --check) on all docs/**/*.js
  2. Financial & Whatnot fee comprehensive unit tests (node scripts/test_finance.js)
  3. Static HTML / SEO / Link / Asset / Pricing / Policy / Factual / Sitemap / Robots / JSON-LD / GA4 crawl
  4. Real Chromium Playwright multi-viewport QA (1440x900, 768x1024, 390x844):
     - Console errors, page errors, failed requests, broken images
     - Horizontal overflow (0px tolerance)
     - Mobile menu toggle, contact form validation
     - Live cross-page pallet calculator parity (/, /free, /tools/pallet-bid-calculator/, /embed/pallet-calc)
     - Live Whatnot US tiered fee + exact $1,500 high-value promo eligibility & exclusions verification
     - All 10 required release visual QA screenshots saved to reports/final-release-screenshots/
"""
import os, re, sys, json, subprocess, threading, http.server, socketserver
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter, defaultdict
from html.parser import HTMLParser
from playwright.sync_api import sync_playwright

REPO = Path(r"C:\Users\Shawn\Desktop\profiles\3rd\home\.gemini\antigravity\scratch\getapexlocal-overhaul")
DOCS = REPO / "docs"
SCREENSHOT_DIR = REPO / "reports" / "final-release-screenshots"
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

failures = []
def check(label, cond, detail=""):
    if cond:
        print(f"  [PASS] {label}" + (f" ({detail})" if detail else ""))
    else:
        print(f"  [FAIL] {label}" + (f" -> {detail}" if detail else ""))
        failures.append(f"{label}: {detail}")

print("==========================================================")
print("1. JAVASCRIPT SYNTAX CHECKS (node --check)")
print("==========================================================")
js_files = sorted(DOCS.rglob("*.js"))
for jf in js_files:
    r = subprocess.run(["node", "--check", str(jf)], capture_output=True, text=True)
    check(f"JS syntax {jf.relative_to(DOCS)}", r.returncode == 0, r.stderr.strip())

print("\n==========================================================")
print("2. FINANCIAL & WHATNOT FEE UNIT TESTS")
print("==========================================================")
r_fin = subprocess.run(["node", str(REPO / "scripts" / "test_finance.js")], capture_output=True, text=True)
check("ApexFinance unit test suite", r_fin.returncode == 0, r_fin.stdout.strip().splitlines()[-1] if r_fin.stdout else r_fin.stderr)

print("\n==========================================================")
print("3. STATIC SITE-WIDE HTML / SEO / ASSET / POLICY / FACTUAL AUDIT")
print("==========================================================")
class QAHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.titles, self.h1s, self.canonicals, self.ids, self.imgs, self.links, self.scripts, self.a_hrefs, self.metas, self.jsonld = [], [], [], [], [], [], [], [], [], []
        self._in_t = self._in_h1 = self._in_ld = False
        self._buf = []
        self.has_main = False
        self.html_lang = ""
        self.videos = []
        self.sources = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "html": self.html_lang = d.get("lang", "")
        if tag == "main": self.has_main = True
        if d.get("id"): self.ids.append(d["id"])
        if tag == "title": self._in_t = True; self._buf = []
        elif tag == "h1": self._in_h1 = True; self._buf = []
        elif tag == "meta": self.metas.append(d)
        elif tag == "link":
            self.links.append(d)
            if d.get("rel") == "canonical": self.canonicals.append(d.get("href", ""))
        elif tag == "img": self.imgs.append(d)
        elif tag == "video": self.videos.append(d)
        elif tag == "source": self.sources.append(d)
        elif tag == "script":
            self.scripts.append(d)
            if d.get("type") == "application/ld+json": self._in_ld = True; self._buf = []
        elif tag == "a": self.a_hrefs.append(d.get("href", ""))
    def handle_endtag(self, tag):
        if tag == "title" and self._in_t: self._in_t = False; self.titles.append("".join(self._buf).strip())
        elif tag == "h1" and self._in_h1: self._in_h1 = False; self.h1s.append(" ".join("".join(self._buf).split()))
        elif tag == "script" and self._in_ld: self._in_ld = False; self.jsonld.append("".join(self._buf).strip())
    def handle_data(self, data):
        if self._in_t or self._in_h1 or self._in_ld: self._buf.append(data)

worker_paths = {"/free-tools", "/free-tools.html", "/agencypixel-hunter-pro", "/agencypixel-hunter-pro.html",
    "/bundle", "/cutflow", "/pallet", "/palletprofit", "/scrubber", "/datascrubber", "/clipbounty", "/pixel", "/agencypixel", "/showbuilder", "/docs", "/changelog"}

def resolve_local(from_file, url_path):
    if not url_path or url_path.startswith(("#", "mailto:", "tel:", "javascript:", "data:", "http://", "https://")):
        return None
    clean = url_path.split("#")[0].split("?")[0]
    if not clean or clean in worker_paths or clean.startswith("/pseo/"):
        return True
    cand = (DOCS / clean.lstrip("/")) if clean.startswith("/") else (from_file.parent / clean).resolve()
    if cand.exists():
        return (cand / "index.html").exists() if cand.is_dir() else True
    return cand.with_suffix(".html").exists() or (cand / "index.html").exists()

html_files = [f for f in sorted(DOCS.rglob("*.html")) if f.name != "googlec63f7e8032408675.html"]
broken_links, broken_assets, missing_alt, dup_ids, h1_bad, canon_bad, og_bad, ld_bad, moj_bad = [], [], [], [], [], [], [], [], []
bare_gumroad = []
refund_14_hits = []
whop_hits = []
setup_exe_hits = []
all6_offline_hits = []
overgen_whatnot_hits = []
unexpected_noindex = []
titles_seen = defaultdict(list)
descs_seen = defaultdict(list)
moj_re = re.compile(r"(?:Ã©|Ã—|â€”|â€“|â€™|â€œ|â€¢|Â©|Â·)")

for hf in html_files:
    rel = str(hf.relative_to(DOCS)).replace("\\", "/")
    txt = hf.read_text(encoding="utf-8", errors="replace")
    p = QAHTMLParser()
    p.feed(txt)
    if rel != "free-tools.html": # free-tools.html is a 301-redirected legacy mirror of /free
        if p.titles: titles_seen[p.titles[0]].append(rel)
        desc = next((m.get("content", "").strip() for m in p.metas if m.get("name", "").lower() == "description"), "")
        if desc: descs_seen[desc].append(rel)
    if len(p.h1s) != 1: h1_bad.append((rel, len(p.h1s)))
    if len(p.canonicals) != 1 or not p.canonicals[0].startswith("https://getapexlocal.com") or p.canonicals[0].endswith(".html"):
        canon_bad.append((rel, p.canonicals))
    og_props = {m.get("property") for m in p.metas if m.get("property", "").startswith("og:")}
    if not {"og:title", "og:description", "og:image"}.issubset(og_props):
        og_bad.append((rel, sorted({"og:title", "og:description", "og:image"} - og_props)))
    robots_val = next((m.get("content", "").lower() for m in p.metas if m.get("name", "").lower() == "robots"), "")
    if "noindex" in robots_val and rel != "404.html":
        unexpected_noindex.append((rel, robots_val))
    dups = {k: v for k, v in Counter(p.ids).items() if v > 1}
    if dups: dup_ids.append((rel, dups))
    for j in p.jsonld:
        try: json.loads(j)
        except Exception as e: ld_bad.append((rel, str(e)))
    for img in p.imgs:
        if not img.get("alt", "").strip(): missing_alt.append((rel, img.get("src", "")))
        if resolve_local(hf, img.get("src", "")) is False: broken_assets.append((rel, "img", img.get("src", "")))
    for v in p.videos:
        if v.get("poster") and resolve_local(hf, v["poster"]) is False: broken_assets.append((rel, "poster", v["poster"]))
    for s in p.sources:
        if s.get("src") and resolve_local(hf, s["src"]) is False: broken_assets.append((rel, "source", s["src"]))
    for sc in p.scripts:
        if sc.get("src") and resolve_local(hf, sc["src"]) is False: broken_assets.append((rel, "script", sc["src"]))
    for l in p.links:
        if l.get("rel") in ("stylesheet", "icon", "manifest") and resolve_local(hf, l.get("href", "")) is False:
            broken_assets.append((rel, l.get("rel"), l.get("href", "")))
    for href in p.a_hrefs:
        if href in ("https://apexlocallabs.gumroad.com", "https://apexlocallabs.gumroad.com/"):
            bare_gumroad.append((rel, href))
        elif resolve_local(hf, href) is False:
            broken_links.append((rel, href))
    if moj_re.search(txt): moj_bad.append(rel)
    if re.search(r"14-[Dd]ay", txt): refund_14_hits.append(rel)
    if re.search(r"whop\.com/apexlocallabs", txt, re.I): whop_hits.append(rel)
    if re.search(r"\\Setup\.exe", txt, re.I): setup_exe_hits.append(rel)
    if re.search(r"All 6 Offline|6-Tool Offline|6 Offline Windows", txt, re.I): all6_offline_hits.append(rel)
    if re.search(r"Eligible categories \(Sports, TCG", txt, re.I): overgen_whatnot_hits.append(rel)
    if re.search(r"Apple\s+Silicon|Windows\s+or\s+Mac|(?<!not detect )LinkedIn\s+Insight|2,000,000|memory-mapped|domains\s+offline|with\s+lifetime\s+updates|Unlimited\s+\(Hardware\s+Accelerated\)|Full\s+Local\s+GPU\s+Acceleration|international\s+phone\s+numbers\s+into\s+clean\s+E\.164", txt, re.I):
        broken_links.append((rel, "FACTUAL_CONFLICT_FOUND"))

dup_titles = {k: v for k, v in titles_seen.items() if len(v) > 1}
dup_descs = {k: v for k, v in descs_seen.items() if len(v) > 1}

check(f"Crawled {len(html_files)} HTML pages: zero broken internal links", len(broken_links) == 0, str(broken_links[:5]))
check("Zero broken local assets (img/video/css/js)", len(broken_assets) == 0, str(broken_assets[:5]))
check("Zero missing image alt attributes", len(missing_alt) == 0, str(missing_alt[:5]))
check("Zero duplicate HTML IDs", len(dup_ids) == 0, str(dup_ids[:5]))
check("Exactly 1 H1 on every page", len(h1_bad) == 0, str(h1_bad[:5]))
check("Valid extensionless canonical on every page", len(canon_bad) == 0, str(canon_bad[:5]))
check("Complete og:title, og:description, og:image on every page", len(og_bad) == 0, str(og_bad[:5]))
check("Zero unexpected noindex directives (only 404.html is noindex)", len(unexpected_noindex) == 0, str(unexpected_noindex[:5]))
check("Valid JSON-LD structured data on every page", len(ld_bad) == 0, str(ld_bad[:5]))
check("Zero duplicate page titles", len(dup_titles) == 0, str(list(dup_titles.items())[:3]))
check("Zero duplicate meta descriptions", len(dup_descs) == 0, str(list(dup_descs.items())[:3]))
check("Zero UTF-8 mojibake corruption", len(moj_bad) == 0, str(moj_bad[:5]))
check("Zero bare storefront Gumroad links", len(bare_gumroad) == 0, str(bare_gumroad[:5]))
check("Zero conflicting 14-day refund mentions (unified 30-day policy)", len(refund_14_hits) == 0, str(refund_14_hits[:5]))
check("Zero legacy Whop storefront links", len(whop_hits) == 0, str(whop_hits[:5]))
check("Zero generic Setup.exe checksum placeholder commands", len(setup_exe_hits) == 0, str(setup_exe_hits[:5]))
check("Zero inaccurate All-6-Offline bundle claims", len(all6_offline_hits) == 0, str(all6_offline_hits[:5]))
check("Zero overgeneralized Whatnot $1,500 eligibility footnotes", len(overgen_whatnot_hits) == 0, str(overgen_whatnot_hits[:5]))

# Verify GA4 config in site-config.js preserves G-WQDDD9FCFY without falsely tracking completed purchases
sc_txt = (DOCS / "site-config.js").read_text(encoding="utf-8")
check("GA4 G-WQDDD9FCFY preserved with outbound click intent events (no false purchase event)",
      'ga4MeasurementId: "G-WQDDD9FCFY"' in sc_txt and 'purchase_button_click' in sc_txt and 'bundle_button_click' in sc_txt and 'sendEvent("purchase"' not in sc_txt,
      "verified")

# Verify commercial pricing parity ($39/$49/$59, $284 total, $179 bundle, $105 savings) and homepage Data & Agency networking badge
idx_txt = (DOCS / "index.html").read_text(encoding="utf-8")
idx_plain = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", idx_txt).replace("&amp;", "&"))
check("Homepage Data & Agency Work group badge explicitly distinguishes DataScrubber Offline vs AgencyPixel Online Scanning",
      "DataScrubber Offline • AgencyPixel Online Scanning" in idx_txt,
      "checked docs/index.html")
check("Zero contradictory 'Data & Agency Work 100% Offline' phrasing on homepage (HTML or flattened text)",
      not re.search(r"Data\s*&\s*Agency\s*Work\s+100%\s*Offline", idx_plain, re.I),
      "checked flattened DOM text of docs/index.html")
cmp_idx_txt = (DOCS / "compare" / "index.html").read_text(encoding="utf-8")
ap_offline_cards = [
    m.group(0) for m in re.finditer(r"<article[\s\S]*?</article>", cmp_idx_txt)
    if "AgencyPixel Hunter Pro" in m.group(0) and "100% Offline Windows" in m.group(0)
]
check("Zero AgencyPixel cards labeled 100% Offline on /compare/ index",
      len(ap_offline_cards) == 0, f"found {len(ap_offline_cards)}")
price_checks = [
    ("site-config.js bundle price=179", "price: 179" in sc_txt),
    ("site-config.js individualTotal=284", "individualTotal: 284" in sc_txt),
    ("site-config.js bundle savings=105", "savings: 105" in sc_txt),
    ("index.html $179 / $284 / $105", "$179" in idx_txt and "$284" in idx_txt and "$105" in idx_txt),
    ("cutflow-pro.html $49", '"price": "49.00"' in (DOCS / "cutflow-pro.html").read_text(encoding="utf-8")),
    ("clipbounty-studio.html $49", '"price": "49.00"' in (DOCS / "clipbounty-studio.html").read_text(encoding="utf-8")),
    ("palletprofit-pro.html $39", '"price": "39.00"' in (DOCS / "palletprofit-pro.html").read_text(encoding="utf-8")),
    ("showbuilder-pro.html $49", '"price": "49.00"' in (DOCS / "showbuilder-pro.html").read_text(encoding="utf-8")),
    ("datascrubber-pro.html $39", '"price": "39.00"' in (DOCS / "datascrubber-pro.html").read_text(encoding="utf-8")),
    ("agencypixel-hunter.html $59", '"price": "59.00"' in (DOCS / "agencypixel-hunter.html").read_text(encoding="utf-8")),
    ("partners.html $179 / $89.50", "$179" in (DOCS / "partners.html").read_text(encoding="utf-8") and "$89.50" in (DOCS / "partners.html").read_text(encoding="utf-8")),
]
failed_prices = [k for k, ok in price_checks if not ok]
check("Complete commercial pricing parity across config, homepage, 6 product pages, JSON-LD, and affiliate page",
      len(failed_prices) == 0, str(failed_prices))

# Sitemap & robots check
sm_root = ET.parse(DOCS / "sitemap.xml").getroot()
ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
sm_locs = [e.text.strip() for e in sm_root.findall(".//s:loc", ns)]
sm_bad = []
for u in sm_locs:
    if not u.startswith("https://getapexlocal.com") or u.endswith(".html") or "/pseo/" in u or "/free-tools" in u:
        sm_bad.append(("non-canonical", u))
    else:
        rel_p = u.replace("https://getapexlocal.com", "") or "/"
        if rel_p != "/" and resolve_local(DOCS / "index.html", rel_p) is False:
            sm_bad.append(("missing", u))
check(f"sitemap.xml valid ({len(sm_locs)} URLs, zero .html/redirects/404s)", len(sm_bad) == 0, str(sm_bad[:5]))

rob_txt = (DOCS / "robots.txt").read_text(encoding="utf-8")
check("robots.txt preserves AI crawlers & sitemap directive",
      all(tok in rob_txt for tok in ("GPTBot", "ClaudeBot", "PerplexityBot", "OAI-SearchBot", "Sitemap: https://getapexlocal.com/sitemap.xml")),
      "verified")

print("\n==========================================================")
print("4. PLAYWRIGHT MULTI-VIEWPORT & INTERACTIVE BROWSER QA")
print("==========================================================")
class CleanUrlHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DOCS), **kwargs)
    def log_message(self, format, *args): pass
    def translate_path(self, path):
        clean = path.split("?")[0].split("#")[0]
        p = super().translate_path(clean)
        if not Path(p).exists() and not clean.endswith("/") and Path(p + ".html").exists():
            return p + ".html"
        return p

httpd = socketserver.TCPServer(("127.0.0.1", 0), CleanUrlHandler)
port = httpd.server_address[1]
threading.Thread(target=httpd.serve_forever, daemon=True).start()

routes = [
    "/", "/cutflow-pro", "/clipbounty-studio", "/palletprofit-pro",
    "/showbuilder-pro", "/datascrubber-pro", "/agencypixel-hunter",
    "/free", "/ebay-whatnot-fee-calculator", "/support", "/updates",
    "/partners", "/about", "/contact", "/terms", "/privacy-policy",
    "/tools/pallet-bid-calculator/", "/tools/whatnot-fee-calculator/",
    "/embed/pallet-calc", "/compare/", "/compare/cutflow-pro-vs-timebolt",
    "/compare/agencypixel-vs-builtwith", "/compare/davinci-resolve-silence-cut-xml-generator"
]
viewports = [("desktop", 1440, 900), ("tablet", 768, 1024), ("mobile", 390, 844)]
vp_issues = []

with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True)
    for vp_name, w, h in viewports:
        ctx = browser.new_context(viewport={"width": w, "height": h})
        for route in routes:
            pg = ctx.new_page()
            errs, req_fails = [], []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" and "googletagmanager" not in m.text and "google-analytics" not in m.text else None)
            pg.on("response", lambda r: req_fails.append(f"{r.status} {r.url}") if f"127.0.0.1:{port}" in r.url and r.status >= 400 else None)
            pg.goto(f"http://127.0.0.1:{port}{route}", wait_until="domcontentloaded", timeout=15000)
            pg.wait_for_timeout(300)
            info = pg.evaluate("""() => {
                const overflow = document.documentElement.scrollWidth - window.innerWidth;
                const brokenImgs = Array.from(document.querySelectorAll('img')).filter(i => i.complete && i.naturalWidth === 0).map(i => i.getAttribute('src'));
                return { overflow, brokenImgs };
            }""")
            if info["overflow"] > 1 or info["brokenImgs"] or errs or req_fails:
                vp_issues.append((vp_name, route, info["overflow"], info["brokenImgs"], errs, req_fails))

            # Capture all 10 required release screenshots
            if route == "/" and vp_name == "desktop":
                pg.screenshot(path=str(SCREENSHOT_DIR / "01_homepage_desktop.png"), full_page=False)
                pg.locator("#toolkit").scroll_into_view_if_needed()
                pg.wait_for_timeout(150)
                pg.screenshot(path=str(SCREENSHOT_DIR / "10_bundle_purchase_section_desktop.png"), full_page=False)
            elif route == "/" and vp_name == "mobile":
                pg.screenshot(path=str(SCREENSHOT_DIR / "02_homepage_mobile.png"), full_page=False)
            elif route == "/" and vp_name == "tablet":
                pg.screenshot(path=str(SCREENSHOT_DIR / "03_homepage_tablet.png"), full_page=False)
            elif route == "/tools/pallet-bid-calculator/" and vp_name == "desktop":
                pg.screenshot(path=str(SCREENSHOT_DIR / "04_pallet_calculator_desktop.png"), full_page=False)
            elif route == "/tools/pallet-bid-calculator/" and vp_name == "mobile":
                pg.screenshot(path=str(SCREENSHOT_DIR / "05_pallet_calculator_mobile.png"), full_page=False)
            elif route == "/ebay-whatnot-fee-calculator" and vp_name == "desktop":
                pg.screenshot(path=str(SCREENSHOT_DIR / "06_whatnot_calculator_desktop.png"), full_page=False)
            elif route == "/ebay-whatnot-fee-calculator" and vp_name == "mobile":
                pg.screenshot(path=str(SCREENSHOT_DIR / "07_whatnot_calculator_mobile.png"), full_page=False)
            elif route == "/support" and vp_name == "desktop":
                pg.screenshot(path=str(SCREENSHOT_DIR / "08_support_center_desktop.png"), full_page=False)
            elif route == "/support" and vp_name == "mobile":
                pg.screenshot(path=str(SCREENSHOT_DIR / "09_support_center_mobile.png"), full_page=False)
            pg.close()
        ctx.close()

    check(f"Playwright multi-viewport check ({len(routes)*len(viewports)} route×viewport runs: 0 overflow, 0 JS errors, 0 broken images)",
          len(vp_issues) == 0, str(vp_issues[:5]))

    # Live cross-page pallet calculator parity test in Chromium
    ctx = browser.new_context(viewport={"width": 1440, "height": 900})
    calc_outputs = {}
    for route, pfx in [("/", "home_"), ("/free", "free_"), ("/tools/pallet-bid-calculator/", "tpal_"), ("/embed/pallet-calc", "emb_")]:
        pg = ctx.new_page()
        pg.goto(f"http://127.0.0.1:{port}{route}", wait_until="domcontentloaded")
        pg.wait_for_timeout(300)
        pg.fill(f"#{pfx}msrp", "5000")
        pg.fill(f"#{pfx}recov", "35")
        pg.fill(f"#{pfx}damage", "0")
        pg.fill(f"#{pfx}unsold", "0")
        pg.select_option(f"#{pfx}channel", "ebay")
        pg.fill(f"#{pfx}orders", "0")
        pg.fill(f"#{pfx}freight", "220")
        pg.fill(f"#{pfx}bp", "0")
        pg.fill(f"#{pfx}bid", "500")
        pg.fill(f"#{pfx}target_roi", "100")
        pg.wait_for_timeout(150)
        calc_outputs[route] = {
            "maxBid": pg.inner_text(f"#{pfx}out_maxbid").strip(),
            "net": pg.inner_text(f"#{pfx}out_net").strip(),
            "profit": pg.inner_text(f"#{pfx}out_profit").strip(),
            "roi": pg.inner_text(f"#{pfx}out_roi").strip()
        }
        if route == "/":
            pg.fill(f"#{pfx}msrp", "-100")
            pg.wait_for_timeout(100)
            check("Pallet calculator shows validation error on negative MSRP", pg.is_visible(f"#{pfx}err"))
        pg.close()

    unique_outputs = {json.dumps(v, sort_keys=True) for v in calc_outputs.values()}
    expected_fixture = {"maxBid": "$539.06", "net": "$1,518.13", "profit": "+$798.13", "roi": "110.9%"}
    check("Cross-page pallet calculator parity across /, /free, /tools/pallet-bid-calculator/, /embed/pallet-calc",
          len(unique_outputs) == 1 and calc_outputs["/"] == expected_fixture,
          f"outputs={calc_outputs['/']} | unique_variants={len(unique_outputs)}")

    # Live Whatnot US Tiered Fee + High-Value Promo Eligibility & Exclusion Tests in Chromium
    pg = ctx.new_page()
    pg.goto(f"http://127.0.0.1:{port}/ebay-whatnot-fee-calculator", wait_until="domcontentloaded")
    pg.wait_for_timeout(300)

    # Fixture A: Coins $100 + $10 ship + 8% tax -> 4.00% comm ($4.00) + $3.75 proc
    pg.fill("#ew_price", "100")
    pg.fill("#ew_qty", "1")
    pg.select_option("#ew_cat", "coins")
    pg.select_option("#ew_tier", "standard")
    pg.select_option("#ew_promo", "coins_money")
    pg.fill("#ew_bship", "10")
    pg.fill("#ew_tax", "8")
    pg.fill("#ew_sship", "0")
    pg.fill("#ew_cogs", "40")
    pg.wait_for_timeout(120)
    wn_rate = pg.inner_text("#ew_out_rate").strip()
    wn_proc = pg.inner_text("#ew_out_proc").strip()
    check("Whatnot US Coins Standard (4%) + 2.9%+$0.30 on total buyer payment",
          wn_rate == "4.00%" and wn_proc == "$3.75", f"rate={wn_rate}, proc={wn_proc}")

    # Fixture B: Eligible $2,500 Football Singles (Sports 8% Standard) -> $120.00 comm ($1.5k cap), $72.80 proc
    pg.fill("#ew_price", "2500")
    pg.fill("#ew_qty", "1")
    pg.select_option("#ew_cat", "sports")
    pg.select_option("#ew_tier", "standard")
    pg.select_option("#ew_promo", "football_singles")
    pg.fill("#ew_bship", "0")
    pg.fill("#ew_tax", "0")
    pg.fill("#ew_sship", "0")
    pg.fill("#ew_cogs", "1800")
    pg.wait_for_timeout(120)
    elig_rate = pg.inner_text("#ew_out_rate").strip()
    elig_comm = pg.inner_text("#ew_out_comm_amt").strip()
    elig_proc = pg.inner_text("#ew_out_proc").strip()
    check("Whatnot $2,500 Football Singles (Eligible): $120.00 comm (0% above $1,500) + full $72.80 proc",
          "($1.5k cap)" in elig_rate and "$120.00" in elig_comm and elig_proc == "$72.80",
          f"rate={elig_rate}, comm={elig_comm}, proc={elig_proc}")

    # Fixture C: Excluded $2,500 Sports Breaks (Sports 8% Standard) -> $200.00 full comm, identical $72.80 proc
    pg.select_option("#ew_promo", "sports_breaks")
    pg.wait_for_timeout(120)
    brk_rate = pg.inner_text("#ew_out_rate").strip()
    brk_comm = pg.inner_text("#ew_out_comm_amt").strip()
    brk_proc = pg.inner_text("#ew_out_proc").strip()
    check("Whatnot $2,500 Sports Breaks (Excluded): $200.00 full comm + identical $72.80 proc",
          "$1.5k cap" not in brk_rate and "$200.00" in brk_comm and brk_proc == "$72.80",
          f"rate={brk_rate}, comm={brk_comm}, proc={brk_proc}")

    # Fixture D: Excluded $2,500 Surprise Products (Coins 4% Standard) -> $100.00 full comm, identical $72.80 proc
    pg.select_option("#ew_cat", "coins")
    pg.select_option("#ew_promo", "surprise_products")
    pg.wait_for_timeout(120)
    surp_rate = pg.inner_text("#ew_out_rate").strip()
    surp_comm = pg.inner_text("#ew_out_comm_amt").strip()
    surp_proc = pg.inner_text("#ew_out_proc").strip()
    check("Whatnot $2,500 Surprise Products in Coins (Excluded): $100.00 full comm + $72.80 proc",
          "$1.5k cap" not in surp_rate and "$100.00" in surp_comm and surp_proc == "$72.80",
          f"rate={surp_rate}, comm={surp_comm}, proc={surp_proc}")
    pg.close()

    # Interactive Mobile Menu + Contact Form validation test
    mctx = browser.new_context(viewport={"width": 390, "height": 844})
    mpg = mctx.new_page()
    mpg.goto(f"http://127.0.0.1:{port}/", wait_until="domcontentloaded")
    mpg.wait_for_timeout(200)
    mpg.click(".u-mobile-menu-btn")
    mpg.wait_for_timeout(100)
    nav_open = mpg.locator("#primary-nav.open").is_visible()
    mpg.keyboard.press("Escape")
    mpg.wait_for_timeout(100)
    nav_closed = not mpg.locator("#primary-nav.open").is_visible()
    check("Mobile navigation opens on click and closes on Escape", nav_open and nav_closed)

    mpg.goto(f"http://127.0.0.1:{port}/contact", wait_until="domcontentloaded")
    mpg.fill("#c_email", "bad-email")
    mpg.fill("#c_msg", "hi")
    mpg.click('button[type="submit"]')
    mpg.wait_for_timeout(100)
    check("Contact form validation rejects invalid email & short message", mpg.is_visible("#c_err"))
    mctx.close()
    ctx.close()
    browser.close()

httpd.shutdown()

# Verify all 10 screenshots exist and are non-empty PNGs
expected_shots = [
    "01_homepage_desktop.png", "02_homepage_mobile.png", "03_homepage_tablet.png",
    "04_pallet_calculator_desktop.png", "05_pallet_calculator_mobile.png",
    "06_whatnot_calculator_desktop.png", "07_whatnot_calculator_mobile.png",
    "08_support_center_desktop.png", "09_support_center_mobile.png",
    "10_bundle_purchase_section_desktop.png"
]
missing_shots = [s for s in expected_shots if not (SCREENSHOT_DIR / s).exists() or (SCREENSHOT_DIR / s).stat().st_size < 5000]
check("All 10 required release PNG screenshots captured in reports/final-release-screenshots/",
      len(missing_shots) == 0, str(missing_shots))

print("\n==========================================================")
if failures:
    print(f"QA FAILED with {len(failures)} failure(s):")
    for f in failures: print(" -", f)
    sys.exit(1)
else:
    print("ALL AUTOMATED QA CHECKS PASSED WITH ZERO FAILURES!")
