#!/usr/bin/env python3
"""
build_cloud_mirrors.py
Apex Local Labs - Multi-Cloud Parasite Calculator Generator (Cheat #3)

Generates 6 standalone, zero-dependency, dark-mode interactive HTML/JS calculators:
1. /pallet-bid-calculator/ -> "2026 Liquidation Pallet Max-Bid & Freight ROI Calculator"
2. /silence-retention-calculator/ -> "Video Dead-Air & Viewer Drop-Off Calculator"
3. /whatnot-fee-calculator/ -> "Whatnot & eBay Live Auction Fee + Shipping Weight Profit Calculator"
4. /pixel-loss-estimator/ -> "Agency Retargeting Ad-Spend Leak Calculator"
5. /csv-bounce-estimator/ -> "Cold Email Lead List Deduplication & Domain Burn Calculator"
6. /clipper-saas-comparison/ -> "Cloud Clipper SaaS vs. Offline Desktop 12-Month Cost Calculator"

Outputs are saved to:
- cloud-mirrors/<slug>/index.html
- docs/tools/<slug>/index.html (GitHub Pages)
- C:\\Users\\Shawn\\Desktop\\websitesales\\apex_local_website_backup\\tools\\<slug>\\index.html
"""

import os
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MIRRORS_DIR = os.path.join(BASE_DIR, "cloud-mirrors")
DOCS_TOOLS_DIR = os.path.join(BASE_DIR, "docs", "tools")
PROD_TOOLS_DIR = r"C:\Users\Shawn\Desktop\websitesales\apex_local_website_backup\tools"

COMMON_CSS = """
:root {
  --bg: #090d16;
  --surface: #0f172a;
  --card: #131c31;
  --card-border: #1e293b;
  --input-bg: #0b1120;
  --input-border: #334155;
  --text: #f8fafc;
  --muted: #94a3b8;
  --dim: #64748b;
  --emerald: #10b981;
  --emerald-glow: rgba(16, 185, 129, 0.2);
  --blue: #38bdf8;
  --blue-glow: rgba(56, 189, 248, 0.2);
  --amber: #f59e0b;
  --rose: #f43f5e;
  --purple: #a855f7;
}

* { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; }
body { background: var(--bg); color: var(--text); line-height: 1.5; padding: 0; min-height: 100vh; display: flex; flex-direction: column; }
.header-nav { background: rgba(15, 23, 42, 0.85); backdrop-filter: blur(12px); border-bottom: 1px solid var(--card-border); padding: 14px 24px; display: flex; justify-content: space-between; align-items: center; position: sticky; top: 0; z-index: 50; }
.brand-link { display: flex; align-items: center; gap: 10px; text-decoration: none; color: #fff; font-weight: 700; font-size: 1.1rem; }
.brand-badge { background: linear-gradient(135deg, #2563eb, #38bdf8); color: #fff; font-size: 0.72rem; padding: 2px 8px; border-radius: 9999px; text-transform: uppercase; font-weight: 800; letter-spacing: 0.05em; }
.nav-links { display: flex; gap: 16px; align-items: center; }
.nav-links a { color: var(--muted); text-decoration: none; font-size: 0.9rem; transition: color 0.2s; }
.nav-links a:hover { color: #fff; }
.cta-pill { background: linear-gradient(135deg, #10b981, #059669); color: #fff; font-weight: 600; padding: 6px 14px; border-radius: 6px; font-size: 0.85rem; text-decoration: none; box-shadow: 0 4px 12px var(--emerald-glow); }
.cta-pill:hover { opacity: 0.95; }

.main-container { max-width: 1180px; margin: 32px auto 60px; padding: 0 20px; width: 100%; flex: 1; }
.hero-sec { text-align: center; margin-bottom: 32px; }
.tag-pill { display: inline-flex; align-items: center; gap: 6px; background: rgba(56, 189, 248, 0.1); border: 1px solid rgba(56, 189, 248, 0.3); color: var(--blue); padding: 4px 12px; border-radius: 9999px; font-size: 0.8rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 12px; }
.hero-sec h1 { font-size: 2.2rem; font-weight: 800; letter-spacing: -0.02em; color: #fff; margin-bottom: 12px; line-height: 1.25; }
.hero-sec p { color: var(--muted); font-size: 1.05rem; max-width: 720px; margin: 0 auto; }

.calc-grid { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 28px; }
@media (max-width: 860px) { .calc-grid { grid-template-columns: 1fr; } }

.card { background: var(--card); border: 1px solid var(--card-border); border-radius: 12px; padding: 24px; position: relative; }
.card-header { font-size: 1.15rem; font-weight: 700; color: #fff; margin-bottom: 18px; display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--card-border); padding-bottom: 12px; }
.badge-free { background: rgba(16, 185, 129, 0.15); color: var(--emerald); font-size: 0.75rem; padding: 3px 8px; border-radius: 4px; font-weight: 700; }

.field-group { margin-bottom: 20px; }
.field-label { display: flex; justify-content: space-between; font-size: 0.88rem; font-weight: 600; color: var(--text); margin-bottom: 6px; }
.field-label span.hint { color: var(--dim); font-size: 0.78rem; font-weight: 400; }
.input-wrap { position: relative; display: flex; align-items: center; }
.input-prefix { position: absolute; left: 12px; color: var(--dim); font-weight: 600; font-size: 0.95rem; pointer-events: none; }
.input-suffix { position: absolute; right: 12px; color: var(--dim); font-size: 0.85rem; pointer-events: none; }
.field-input { width: 100%; background: var(--input-bg); border: 1px solid var(--input-border); border-radius: 8px; color: #fff; font-size: 0.98rem; padding: 10px 12px; outline: none; transition: border-color 0.2s, box-shadow 0.2s; }
.field-input.has-prefix { padding-left: 28px; }
.field-input.has-suffix { padding-right: 48px; }
.field-input:focus { border-color: var(--blue); box-shadow: 0 0 0 3px var(--blue-glow); }
.field-select { width: 100%; background: var(--input-bg); border: 1px solid var(--input-border); border-radius: 8px; color: #fff; font-size: 0.95rem; padding: 10px 12px; outline: none; }
.field-slider { width: 100%; margin-top: 8px; accent-color: var(--blue); cursor: pointer; }

.results-card { background: linear-gradient(180deg, #16203a 0%, #111827 100%); border: 1px solid #2b3a58; }
.metric-highlight { background: rgba(11, 17, 32, 0.7); border: 1px solid var(--card-border); border-radius: 10px; padding: 16px; margin-bottom: 16px; text-align: center; }
.metric-title { font-size: 0.82rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); margin-bottom: 4px; }
.metric-val { font-size: 2.2rem; font-weight: 800; color: var(--emerald); line-height: 1.1; }
.metric-val.amber { color: var(--amber); }
.metric-val.blue { color: var(--blue); }
.metric-val.rose { color: var(--rose); }
.metric-subtitle { font-size: 0.8rem; color: var(--dim); margin-top: 4px; }

.breakdown-row { display: flex; justify-content: space-between; align-items: center; padding: 10px 0; border-bottom: 1px solid rgba(255, 255, 255, 0.06); font-size: 0.9rem; }
.breakdown-row:last-child { border-bottom: none; }
.breakdown-label { color: var(--muted); }
.breakdown-value { font-weight: 700; color: #fff; }
.breakdown-value.pos { color: var(--emerald); }
.breakdown-value.neg { color: var(--rose); }

.pitch-box { margin-top: 24px; background: linear-gradient(135deg, rgba(37, 99, 235, 0.15), rgba(16, 185, 129, 0.15)); border: 1px solid rgba(56, 189, 248, 0.35); border-radius: 10px; padding: 20px; }
.pitch-badge { background: #2563eb; color: #fff; font-size: 0.7rem; font-weight: 800; text-transform: uppercase; padding: 2px 8px; border-radius: 4px; display: inline-block; margin-bottom: 8px; }
.pitch-title { font-size: 1.05rem; font-weight: 800; color: #fff; margin-bottom: 6px; }
.pitch-desc { font-size: 0.85rem; color: #cbd5e1; line-height: 1.45; margin-bottom: 16px; }
.pitch-cta-btn { display: block; text-align: center; background: linear-gradient(135deg, #10b981, #059669); color: #fff; font-weight: 700; font-size: 0.95rem; padding: 12px 18px; border-radius: 8px; text-decoration: none; box-shadow: 0 4px 14px var(--emerald-glow); transition: transform 0.15s, opacity 0.15s; }
.pitch-cta-btn:hover { transform: translateY(-1px); opacity: 0.95; }
.alt-buy-links { margin-top: 12px; display: flex; justify-content: center; gap: 12px; font-size: 0.78rem; }
.alt-buy-links a { color: var(--muted); text-decoration: none; border-bottom: 1px dotted var(--dim); }
.alt-buy-links a:hover { color: #fff; }

.comparison-card { margin-top: 40px; background: var(--surface); border: 1px solid var(--card-border); border-radius: 12px; padding: 28px; }
.comparison-card h2 { font-size: 1.4rem; font-weight: 700; color: #fff; margin-bottom: 16px; }
.comparison-card p { color: var(--muted); font-size: 0.95rem; line-height: 1.6; margin-bottom: 16px; }
.table-wrap { overflow-x: auto; margin-top: 20px; }
table.seo-table { width: 100%; border-collapse: collapse; font-size: 0.9rem; text-align: left; }
table.seo-table th { background: #0b1120; color: #fff; padding: 12px 16px; border-bottom: 2px solid var(--card-border); font-weight: 700; }
table.seo-table td { padding: 12px 16px; border-bottom: 1px solid var(--card-border); color: #cbd5e1; }
table.seo-table tr:hover td { background: rgba(255,255,255,0.02); }

.faq-sec { margin-top: 40px; }
.faq-sec h2 { font-size: 1.4rem; font-weight: 700; color: #fff; margin-bottom: 20px; }
.faq-item { background: var(--card); border: 1px solid var(--card-border); border-radius: 8px; padding: 18px 20px; margin-bottom: 12px; }
.faq-item h3 { font-size: 1rem; font-weight: 700; color: #fff; margin-bottom: 8px; }
.faq-item p { color: var(--muted); font-size: 0.9rem; line-height: 1.5; }

footer.site-footer { background: #070a11; border-top: 1px solid var(--card-border); padding: 40px 20px 30px; margin-top: auto; font-size: 0.85rem; color: var(--dim); }
.footer-wrap { max-width: 1180px; margin: 0 auto; display: grid; grid-template-columns: 2fr 1fr 1fr 1fr; gap: 30px; margin-bottom: 30px; }
@media (max-width: 768px) { .footer-wrap { grid-template-columns: 1fr; } }
.footer-col h4 { color: #fff; font-size: 0.92rem; font-weight: 700; margin-bottom: 12px; text-transform: uppercase; letter-spacing: 0.05em; }
.footer-col ul { list-style: none; }
.footer-col ul li { margin-bottom: 8px; }
.footer-col ul li a { color: var(--muted); text-decoration: none; transition: color 0.2s; }
.footer-col ul li a:hover { color: #fff; }
.footer-bottom { max-width: 1180px; margin: 0 auto; padding-top: 20px; border-top: 1px solid var(--card-border); text-align: center; color: var(--dim); }
"""

CALCULATORS = [
    {
        "slug": "pallet-bid-calculator",
        "title": "2026 Liquidation Pallet Max-Bid & Freight ROI Calculator | PalletProfit Pro",
        "h1": "2026 Liquidation Pallet Max-Bid & Freight ROI Calculator",
        "tag": "Wholesale Liquidation Intelligence",
        "description": "Calculate true net recovery, platform fees, inbound freight, and your maximum profitable auction bid before bidding on B-Stock, BULQ, or Direct Liquidation manifests.",
        "pitch_tool": "PalletProfit Pro",
        "pitch_price": "$39",
        "pitch_tagline": "Automate 50,000-Row Manifests in 0.4 Seconds Offline",
        "pitch_body": "Stop manual spreadsheet math. PalletProfit Pro connects offline to calculate unit profitability, condition salvage rates, and category ROI on massive wholesale manifests instantly with zero cloud lag.",
        "main_url": "https://getapexlocal.com/palletprofit-pro",
        "inputs_html": """
          <div class="field-group">
            <div class="field-label"><span>Pallet Retail MSRP Value</span><span class="hint">Total manufacturer retail</span></div>
            <div class="input-wrap">
              <span class="input-prefix">$</span>
              <input type="number" id="palletMSRP" class="field-input has-prefix" value="4500" step="100" min="0">
            </div>
          </div>
          <div class="field-group">
            <div class="field-label"><span>Total Units on Manifest</span><span class="hint">Item count</span></div>
            <input type="number" id="unitCount" class="field-input" value="65" step="1" min="1">
          </div>
          <div class="field-group">
            <div class="field-label"><span>Inventory Condition Grade</span><span class="hint" id="gradeLabel">Customer Returns (35% Recovery)</span></div>
            <select id="conditionGrade" class="field-select">
              <option value="0.75">Brand New / Overstock (75% Recovery)</option>
              <option value="0.55">Like New / Open Box (55% Recovery)</option>
              <option value="0.35" selected>Customer Returns / Mixed (35% Recovery)</option>
              <option value="0.18">Salvage / As-Is / Parts Only (18% Recovery)</option>
            </select>
          </div>
          <div class="field-group">
            <div class="field-label"><span>Inbound Freight & Liftgate Cost</span><span class="hint">LTL freight fee</span></div>
            <div class="input-wrap">
              <span class="input-prefix">$</span>
              <input type="number" id="freightCost" class="field-input has-prefix" value="320" step="10" min="0">
            </div>
          </div>
          <div class="field-group">
            <div class="field-label"><span>Sales Channel & Platform Fee</span><span class="hint">Commission & processing</span></div>
            <select id="platformFee" class="field-select">
              <option value="0.1325" selected>eBay (13.25% + $0.40/order)</option>
              <option value="0.109">Whatnot Live (8.0% + 2.9% + $0.30)</option>
              <option value="0.20">Poshmark (20% flat)</option>
              <option value="0.0">Local Cash / Facebook Marketplace (0%)</option>
            </select>
          </div>
          <div class="field-group">
            <div class="field-label"><span>Target Net Profit Margin</span><span class="hint" id="marginLabel">30%</span></div>
            <input type="range" id="targetMargin" class="field-slider" min="10" max="60" value="30" step="5">
          </div>
        """,
        "script_js": """
          function calculate() {
            const msrp = parseFloat(document.getElementById('palletMSRP').value) || 0;
            const units = parseInt(document.getElementById('unitCount').value) || 1;
            const recoveryRate = parseFloat(document.getElementById('conditionGrade').value);
            const freight = parseFloat(document.getElementById('freightCost').value) || 0;
            const feeRate = parseFloat(document.getElementById('platformFee').value);
            const targetMargin = (parseFloat(document.getElementById('targetMargin').value) || 30) / 100;
            document.getElementById('marginLabel').innerText = Math.round(targetMargin * 100) + '%';

            const grossRecovery = msrp * recoveryRate;
            const platformFees = grossRecovery * feeRate;
            const netAvailable = grossRecovery - platformFees - freight;
            const maxSafeBid = Math.max(0, netAvailable / (1 + targetMargin));
            const projectedProfit = netAvailable - maxSafeBid;
            const roiPercent = maxSafeBid > 0 ? (projectedProfit / (maxSafeBid + freight)) * 100 : 0;
            const profitPerUnit = projectedProfit / units;

            document.getElementById('outMaxBid').innerText = '$' + Math.round(maxSafeBid).toLocaleString();
            document.getElementById('outGrossRecovery').innerText = '$' + Math.round(grossRecovery).toLocaleString();
            document.getElementById('outFees').innerText = '-$' + Math.round(platformFees).toLocaleString();
            document.getElementById('outFreight').innerText = '-$' + Math.round(freight).toLocaleString();
            document.getElementById('outNetProfit').innerText = '$' + Math.round(projectedProfit).toLocaleString();
            document.getElementById('outRoi').innerText = Math.round(roiPercent) + '%';
            document.getElementById('outUnitProfit').innerText = '$' + profitPerUnit.toFixed(2);
          }
          ['palletMSRP', 'unitCount', 'conditionGrade', 'freightCost', 'platformFee', 'targetMargin'].forEach(id => {
            document.getElementById(id).addEventListener('input', calculate);
          });
          calculate();
        """,
        "results_html": """
          <div class="metric-highlight">
            <div class="metric-title">Maximum Recommended Bid</div>
            <div class="metric-val" id="outMaxBid">$0</div>
            <div class="metric-subtitle">Ceiling bid to guarantee your target profit margin</div>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Expected Gross Sales Recovery:</span>
            <span class="breakdown-value" id="outGrossRecovery">$0</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Platform Selling Fees:</span>
            <span class="breakdown-value neg" id="outFees">-$0</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Freight & Delivery:</span>
            <span class="breakdown-value neg" id="outFreight">-$0</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Projected Net Profit:</span>
            <span class="breakdown-value pos" id="outNetProfit">$0</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Projected ROI on Capital:</span>
            <span class="breakdown-value pos" id="outRoi">0%</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Avg Net Profit per Unit:</span>
            <span class="breakdown-value" id="outUnitProfit">$0.00</span>
          </div>
        """,
        "faq": [
            ("What is a safe maximum bid percentage for liquidation pallets?", "For general customer return pallets on B-Stock or Direct Liquidation, professional liquidators bid no higher than 12% to 22% of total retail MSRP depending on freight distance and category. New or overstock pallets can support bids up to 28% to 35%."),
            ("How does freight affect liquidation pallet ROI?", "LTL liftgate residential freight often adds $250 to $450 per pallet. For pallets with retail values under $3,000, freight alone can erode 15% of your total margin, making local pickup or multi-pallet truckload orders significantly more profitable."),
            ("Why use desktop software instead of online spreadsheets for manifest bidding?", "Online Google Sheets crawl and choke on 40,000-line B-Stock CSVs. PalletProfit Pro runs 100% locally on your machine with C-level parsing speed to sort, filter, and score entire manifests in under half a second.")
        ]
    },
    {
        "slug": "silence-retention-calculator",
        "title": "Video Dead-Air & Viewer Drop-Off Calculator | CutFlow Pro",
        "h1": "Video Dead-Air & Viewer Drop-Off Calculator",
        "tag": "Creator Retention Engineering",
        "description": "Calculate exactly how much audience retention, watch time, and manual editing hours you lose to dead air, awkward pauses, and breathing gaps in your video recordings.",
        "pitch_tool": "CutFlow Pro",
        "pitch_price": "$49",
        "pitch_tagline": "Cut Video Dead-Air 100x Faster Offline",
        "pitch_body": "Stop cutting silences with blade tools in Premiere or Final Cut. CutFlow Pro detects decibel thresholds locally, trims dead air with frame accuracy, and exports native XML timelines in seconds without monthly cloud fees.",
        "main_url": "https://getapexlocal.com/cutflow-pro",
        "inputs_html": """
          <div class="field-group">
            <div class="field-label"><span>Raw Video Duration</span><span class="hint" id="durLabel">45 Minutes</span></div>
            <input type="range" id="rawDuration" class="field-slider" min="10" max="180" value="45" step="5">
          </div>
          <div class="field-group">
            <div class="field-label"><span>Monthly Videos Produced</span><span class="hint">Upload volume</span></div>
            <input type="number" id="videoCount" class="field-input" value="8" step="1" min="1">
          </div>
          <div class="field-group">
            <div class="field-label"><span>Speaking Delivery Cadence</span><span class="hint">Dead-air factor</span></div>
            <select id="cadenceFactor" class="field-select">
              <option value="0.14">Rapid-Fire Scripted Solo (14% dead-air)</option>
              <option value="0.22" selected>Natural Conversational Podcast (22% dead-air)</option>
              <option value="0.32">Coding / Tutorial Screencast (32% dead-air)</option>
              <option value="0.28">Live Stream Reaction / Interview (28% dead-air)</option>
            </select>
          </div>
          <div class="field-group">
            <div class="field-label"><span>Average Views per Video</span><span class="hint">Audience reach</span></div>
            <input type="number" id="avgViews" class="field-input" value="8500" step="500" min="100">
          </div>
          <div class="field-group">
            <div class="field-label"><span>Hourly Value of Your Editing Time</span><span class="hint">Freelance or creator rate</span></div>
            <div class="input-wrap">
              <span class="input-prefix">$</span>
              <input type="number" id="hourlyRate" class="field-input has-prefix" value="65" step="5" min="10">
            </div>
          </div>
        """,
        "script_js": """
          function calculate() {
            const rawMins = parseFloat(document.getElementById('rawDuration').value) || 45;
            document.getElementById('durLabel').innerText = rawMins + ' Minutes';
            const count = parseInt(document.getElementById('videoCount').value) || 1;
            const silenceRatio = parseFloat(document.getElementById('cadenceFactor').value);
            const views = parseInt(document.getElementById('avgViews').value) || 1000;
            const rate = parseFloat(document.getElementById('hourlyRate').value) || 50;

            const deadAirMinsPerVideo = rawMins * silenceRatio;
            const totalMonthlyDeadAirHrs = (deadAirMinsPerVideo * count) / 60;
            const manualCutHours = totalMonthlyDeadAirHrs * 1.75; // Hand-cutting takes ~1.75x dead-air duration
            const monthlyLaborSaved = manualCutHours * rate;
            const annualLaborSaved = monthlyLaborSaved * 12;
            const retentionBoost = Math.min(38, Math.round(silenceRatio * 110));
            const extraWatchTimeHrs = Math.round((views * count * (rawMins - deadAirMinsPerVideo) * 0.18) / 60);

            document.getElementById('outDeadAirMins').innerText = Math.round(deadAirMinsPerVideo) + 'm ' + Math.round((deadAirMinsPerVideo % 1) * 60) + 's';
            document.getElementById('outLaborSaved').innerText = '$' + Math.round(annualLaborSaved).toLocaleString();
            document.getElementById('outRetention').innerText = '+' + retentionBoost + '%';
            document.getElementById('outEditHrsSaved').innerText = Math.round(manualCutHours) + ' hrs/mo';
            document.getElementById('outWatchBoost').innerText = '+' + extraWatchTimeHrs.toLocaleString() + ' hrs';
          }
          ['rawDuration', 'videoCount', 'cadenceFactor', 'avgViews', 'hourlyRate'].forEach(id => {
            document.getElementById(id).addEventListener('input', calculate);
          });
          calculate();
        """,
        "results_html": """
          <div class="metric-highlight">
            <div class="metric-title">Annual Editing Labor Wasted</div>
            <div class="metric-val rose" id="outLaborSaved">$0</div>
            <div class="metric-subtitle">Dollar value of manual blade trimming time in your NLE</div>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Dead-Air Cut per Video:</span>
            <span class="breakdown-value" id="outDeadAirMins">0m 00s</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Projected Retention Lift:</span>
            <span class="breakdown-value pos" id="outRetention">+0%</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Manual Editing Hours Saved:</span>
            <span class="breakdown-value pos" id="outEditHrsSaved">0 hrs/mo</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Estimated Added Watch Time:</span>
            <span class="breakdown-value pos" id="outWatchBoost">+0 hrs</span>
          </div>
        """,
        "faq": [
            ("How does removing silence boost YouTube retention curves?", "YouTube audience retention algorithms penalize 1.5+ second pauses heavily. In mobile feeds, a 2-second dead air pause causes up to 24% of viewers to swipe away or click recommended videos. Tight pacing keeps watch time elevated."),
            ("Does CutFlow Pro alter audio pitch or speech cadence?", "No. CutFlow Pro does not speed up audio like chipmunks. It detects quiet intervals below your chosen dB threshold and splices out empty gaps while adding micro-crossfades to prevent audio clicks."),
            ("Can I export cuts directly into Adobe Premiere Pro or DaVinci Resolve?", "Yes. CutFlow Pro generates native Final Cut Pro XML (.fcpxml) and EDL timeline files that open instantly in Premiere Pro, DaVinci Resolve, and Final Cut Pro with every cut and silence ripple pre-applied.")
        ]
    },
    {
        "slug": "whatnot-fee-calculator",
        "title": "Whatnot & eBay Live Auction Fee + Shipping Profit Calculator | ShowBuilder Pro",
        "h1": "Whatnot & eBay Live Auction Fee + Shipping Profit Calculator",
        "tag": "Live Commerce Economics",
        "description": "Calculate exact net take-home payout, platform commissions, payment processing cuts, and shipping costs on Whatnot, eBay Live, and TikTok Shop streams.",
        "pitch_tool": "ShowBuilder Pro",
        "pitch_price": "$49",
        "pitch_tagline": "Build 500 Live Stream Auction Lots in Under 2 Minutes",
        "pitch_body": "Stop typing stream listings on your phone. ShowBuilder Pro generates sequential SKUs, thermal barcode labels, starting bids, and formatted Whatnot CSVs offline in seconds.",
        "main_url": "https://getapexlocal.com/showbuilder-pro",
        "inputs_html": """
          <div class="field-group">
            <div class="field-label"><span>Live Selling Platform</span><span class="hint">Commission structure</span></div>
            <select id="streamPlatform" class="field-select">
              <option value="whatnot" selected>Whatnot Live (8.0% + 2.9% + $0.30)</option>
              <option value="ebaylive">eBay Live (13.25% + $0.40)</option>
              <option value="tiktokshop">TikTok Shop Live (6.0% commission)</option>
            </select>
          </div>
          <div class="field-group">
            <div class="field-label"><span>Average Winning Hammer Price</span><span class="hint">Per lot sold</span></div>
            <div class="input-wrap">
              <span class="input-prefix">$</span>
              <input type="number" id="hammerPrice" class="field-input has-prefix" value="28" step="1" min="1">
            </div>
          </div>
          <div class="field-group">
            <div class="field-label"><span>Average Unit Cost of Goods (COGS)</span><span class="hint">Wholesale cost</span></div>
            <div class="input-wrap">
              <span class="input-prefix">$</span>
              <input type="number" id="cogsPrice" class="field-input has-prefix" value="9" step="0.5" min="0">
            </div>
          </div>
          <div class="field-group">
            <div class="field-label"><span>Auction Lots Sold per Stream</span><span class="hint">Items auctioned</span></div>
            <input type="number" id="lotsCount" class="field-input" value="75" step="5" min="1">
          </div>
          <div class="field-group">
            <div class="field-label"><span>Shipping Promo / Subsidies</span><span class="hint">Buyer vs Free promo</span></div>
            <select id="shippingPromo" class="field-select">
              <option value="0" selected>Buyer Pays Full Shipping ($0 Seller Cost)</option>
              <option value="2.50">Seller Subsidizes Flat $2.50 / Order</option>
              <option value="5.25">Free Shipping Promotion ($5.25 avg / Order)</option>
            </select>
          </div>
          <div class="field-group">
            <div class="field-label"><span>Packaging & Mailer Cost per Order</span><span class="hint">Poly mailers & labels</span></div>
            <div class="input-wrap">
              <span class="input-prefix">$</span>
              <input type="number" id="packageCost" class="field-input has-prefix" value="0.65" step="0.05" min="0">
            </div>
          </div>
        """,
        "script_js": """
          function calculate() {
            const platform = document.getElementById('streamPlatform').value;
            const hammer = parseFloat(document.getElementById('hammerPrice').value) || 0;
            const cogs = parseFloat(document.getElementById('cogsPrice').value) || 0;
            const lots = parseInt(document.getElementById('lotsCount').value) || 1;
            const shipSubsidy = parseFloat(document.getElementById('shippingPromo').value) || 0;
            const packing = parseFloat(document.getElementById('packageCost').value) || 0;

            let feePercent = 0.08;
            let processPercent = 0.029;
            let fixedFee = 0.30;

            if (platform === 'ebaylive') {
              feePercent = 0.1325;
              processPercent = 0.0;
              fixedFee = 0.40;
            } else if (platform === 'tiktokshop') {
              feePercent = 0.06;
              processPercent = 0.0;
              fixedFee = 0.0;
            }

            const platformCutPerLot = (hammer * (feePercent + processPercent)) + fixedFee;
            const netPerLot = hammer - platformCutPerLot - cogs - shipSubsidy - packing;
            const grossSales = hammer * lots;
            const totalFees = platformCutPerLot * lots;
            const totalCogs = cogs * lots;
            const totalNetProfit = netPerLot * lots;
            const effectiveTakeRate = grossSales > 0 ? (totalFees / grossSales) * 100 : 0;
            const profitMargin = grossSales > 0 ? (totalNetProfit / grossSales) * 100 : 0;

            document.getElementById('outNetStream').innerText = '$' + Math.round(totalNetProfit).toLocaleString();
            document.getElementById('outNetLot').innerText = '$' + netPerLot.toFixed(2);
            document.getElementById('outGrossSales').innerText = '$' + Math.round(grossSales).toLocaleString();
            document.getElementById('outTotalFees').innerText = '-$' + Math.round(totalFees).toLocaleString();
            document.getElementById('outTakeRate').innerText = effectiveTakeRate.toFixed(1) + '%';
            document.getElementById('outProfitMargin').innerText = profitMargin.toFixed(1) + '%';
          }
          ['streamPlatform', 'hammerPrice', 'cogsPrice', 'lotsCount', 'shippingPromo', 'packageCost'].forEach(id => {
            document.getElementById(id).addEventListener('input', calculate);
          });
          calculate();
        """,
        "results_html": """
          <div class="metric-highlight">
            <div class="metric-title">Total Stream Net Take-Home</div>
            <div class="metric-val" id="outNetStream">$0</div>
            <div class="metric-subtitle">Net profit after all commissions, fees, COGS & supplies</div>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Net Profit per Sold Lot:</span>
            <span class="breakdown-value pos" id="outNetLot">$0.00</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Total Stream Gross Volume:</span>
            <span class="breakdown-value" id="outGrossSales">$0</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Total Platform Commissions:</span>
            <span class="breakdown-value neg" id="outTotalFees">-$0</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Effective Platform Fee Rate:</span>
            <span class="breakdown-value" id="outTakeRate">0.0%</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Stream Net Profit Margin:</span>
            <span class="breakdown-value pos" id="outProfitMargin">0.0%</span>
          </div>
        """,
        "faq": [
            ("What are Whatnot's total seller commission fees in 2026?", "Whatnot charges an 8.0% commission on the hammer price plus a 2.9% + $0.30 payment processing fee on the total transaction amount (including shipping and applicable sales tax). On a $25 item, fees average roughly 11.1%."),
            ("How does ShowBuilder Pro help live sellers earn more per stream?", "Stream pacing is revenue. ShowBuilder Pro lets sellers prep 500 auction lots with barcodes and starting prices in 2 minutes. By running 60 auctions per hour instead of 25, sellers routinely double their stream revenue."),
            ("Can ShowBuilder Pro format CSV manifests for eBay Live and Whatnot?", "Yes. ShowBuilder Pro exports ready-to-upload CSV files with titles, quantities, categories, and weights specifically formatted for Whatnot and eBay Live batch import tools.")
        ]
    },
    {
        "slug": "pixel-loss-estimator",
        "title": "Agency Retargeting Ad-Spend Leak Calculator | AgencyPixel Hunter Pro",
        "h1": "Agency Retargeting Ad-Spend Leak Calculator",
        "tag": "Digital Agency Performance Audit",
        "description": "Estimate how much paid ad spend and high-intent retargeting revenue your clients bleed out due to missing Meta Pixels, broken GA4 events, and Safari ITP tracking blocks.",
        "pitch_tool": "AgencyPixel Hunter Pro",
        "pitch_price": "$59",
        "pitch_tagline": "Audit 1,000 Client Tracking Stacks in 60 Seconds",
        "pitch_body": "Turn tracking audits into high-ticket retainer clients. AgencyPixel Hunter Pro scans hundreds of prospect domains offline for missing Meta Pixel, TikTok, GA4, Klaviyo, and Conversions API signals instantly.",
        "main_url": "https://getapexlocal.com/agencypixel-hunter-pro",
        "inputs_html": """
          <div class="field-group">
            <div class="field-label"><span>Monthly Paid Ad Spend</span><span class="hint">Meta, Google, TikTok</span></div>
            <div class="input-wrap">
              <span class="input-prefix">$</span>
              <input type="number" id="adSpend" class="field-input has-prefix" value="12500" step="500" min="500">
            </div>
          </div>
          <div class="field-group">
            <div class="field-label"><span>Monthly Website Visitors</span><span class="hint">Paid + organic traffic</span></div>
            <input type="number" id="monthlyTraffic" class="field-input" value="35000" step="1000" min="100">
          </div>
          <div class="field-group">
            <div class="field-label"><span>Average Order / Deal Value (AOV)</span><span class="hint">Revenue per customer</span></div>
            <div class="input-wrap">
              <span class="input-prefix">$</span>
              <input type="number" id="avgOrderVal" class="field-input has-prefix" value="110" step="5" min="5">
            </div>
          </div>
          <div class="field-group">
            <div class="field-label"><span>Baseline Conversion Rate</span><span class="hint" id="convLabel">2.4%</span></div>
            <input type="range" id="convRate" class="field-slider" min="0.5" max="8.0" value="2.4" step="0.1">
          </div>
          <div class="field-group">
            <div class="field-label"><span>Current Tracking Architecture</span><span class="hint">Signal integrity</span></div>
            <select id="trackingSetup" class="field-select">
              <option value="0.32" selected>Client-Side Pixel Only (32% ad signal loss)</option>
              <option value="0.45">Missing Standard Events / Broken Tags (45% signal loss)</option>
              <option value="0.18">Partial Server-Side CAPI (18% signal loss)</option>
              <option value="0.06">Hardened Gateway + First-Party CAPI (6% signal loss)</option>
            </select>
          </div>
        """,
        "script_js": """
          function calculate() {
            const spend = parseFloat(document.getElementById('adSpend').value) || 0;
            const traffic = parseInt(document.getElementById('monthlyTraffic').value) || 1000;
            const aov = parseFloat(document.getElementById('avgOrderVal').value) || 50;
            const conv = (parseFloat(document.getElementById('convRate').value) || 2.0) / 100;
            document.getElementById('convLabel').innerText = (conv * 100).toFixed(1) + '%';
            const lossRate = parseFloat(document.getElementById('trackingSetup').value);

            const wastedSpendMonthly = spend * lossRate;
            const wastedSpendAnnual = wastedSpendMonthly * 12;
            const lostVisitorsMonthly = Math.round(traffic * lossRate);
            const lostConversionsMonthly = Math.round(lostVisitorsMonthly * (conv * 0.4)); // Retargeting converts higher
            const recoverableAnnualRev = lostConversionsMonthly * aov * 12;
            const pitchRetainerValue = Math.round(recoverableAnnualRev * 0.12);

            document.getElementById('outWastedAnnual').innerText = '$' + Math.round(wastedSpendAnnual).toLocaleString();
            document.getElementById('outWastedMonthly').innerText = '$' + Math.round(wastedSpendMonthly).toLocaleString();
            document.getElementById('outLostVisitors').innerText = lostVisitorsMonthly.toLocaleString() + ' users/mo';
            document.getElementById('outRecoverableRev').innerText = '$' + Math.round(recoverableAnnualRev).toLocaleString();
            document.getElementById('outPitchRetainer').innerText = '$' + Math.round(pitchRetainerValue / 12).toLocaleString() + '/mo';
          }
          ['adSpend', 'monthlyTraffic', 'avgOrderVal', 'convRate', 'trackingSetup'].forEach(id => {
            document.getElementById(id).addEventListener('input', calculate);
          });
          calculate();
        """,
        "results_html": """
          <div class="metric-highlight">
            <div class="metric-title">Annual Ad Budget Bleeding Out</div>
            <div class="metric-val rose" id="outWastedAnnual">$0</div>
            <div class="metric-subtitle">Unattributed ad spend caused by iOS blocks & missing pixels</div>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Monthly Wasted Ad Spend:</span>
            <span class="breakdown-value neg" id="outWastedMonthly">-$0</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Lost Retargetable Visitors:</span>
            <span class="breakdown-value" id="outLostVisitors">0 users/mo</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Recoverable Annual Revenue:</span>
            <span class="breakdown-value pos" id="outRecoverableRev">$0</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Justified Agency Retainer Value:</span>
            <span class="breakdown-value pos" id="outPitchRetainer">$0/mo</span>
          </div>
        """,
        "faq": [
            ("Why do client-side Meta Pixels lose over 30% of visitor events?", "Apple's iOS 14.5 App Tracking Transparency (ATT), Safari Intelligent Tracking Prevention (ITP), and popular browser ad blockers (uBlock Origin, Brave) block third-party JavaScript beacons, causing up to 35% of ad conversions to go unrecorded."),
            ("How does AgencyPixel Hunter Pro uncover prospective client leads?", "AgencyPixel Hunter Pro scans thousands of websites locally to detect if they run active ad traffic but lack basic tracking tags (Meta Pixel, Google Tag, TikTok Pixel, Klaviyo). This gives agencies bulletproof proof points for cold email and audit pitches."),
            ("Does AgencyPixel Hunter Pro require monthly subscriptions?", "No. AgencyPixel Hunter Pro is a lifetime desktop software tool ($59 one-time purchase) running completely offline on your Windows or Mac workstation.")
        ]
    },
    {
        "slug": "csv-bounce-estimator",
        "title": "Cold Email Lead List Deduplication & Domain Burn Calculator | DataScrubber Pro",
        "h1": "Cold Email Lead List Deduplication & Domain Burn Calculator",
        "tag": "Deliverability & Lead Hygiene",
        "description": "Calculate wasted email verification credits, duplicate lead costs, and sending domain blacklisting risk before running cold email outreach campaigns.",
        "pitch_tool": "DataScrubber Pro",
        "pitch_price": "$39",
        "pitch_tagline": "Clean 2,000,000 Rows in 3 Seconds 100% Offline",
        "pitch_body": "Never upload raw prospect lists to expensive online cleaners. DataScrubber Pro dedupes millions of rows, formats US phone numbers, fixes broken casing, and splits multi-gigabyte CSVs offline with zero privacy risk.",
        "main_url": "https://getapexlocal.com/datascrubber-pro",
        "inputs_html": """
          <div class="field-group">
            <div class="field-label"><span>Total Raw Prospect List Size</span><span class="hint">Total CSV rows</span></div>
            <input type="number" id="rawRows" class="field-input" value="65000" step="5000" min="1000">
          </div>
          <div class="field-group">
            <div class="field-label"><span>Estimated Duplicate / Junk Rate</span><span class="hint" id="junkLabel">18%</span></div>
            <input type="range" id="junkRate" class="field-slider" min="5" max="45" value="18" step="1">
          </div>
          <div class="field-group">
            <div class="field-label"><span>Email Verification Cost per 1,000</span><span class="hint">NeverBounce/ZeroBounce</span></div>
            <div class="input-wrap">
              <span class="input-prefix">$</span>
              <input type="number" id="verifyCostPerK" class="field-input has-prefix" value="6.50" step="0.5" min="1">
            </div>
          </div>
          <div class="field-group">
            <div class="field-label"><span>Active Sending Domains</span><span class="hint">Secondary cold domains</span></div>
            <input type="number" id="domainCount" class="field-input" value="6" step="1" min="1">
          </div>
          <div class="field-group">
            <div class="field-label"><span>Domain Setup & Warmup Value</span><span class="hint">Google Workspace + DNS per domain</span></div>
            <div class="input-wrap">
              <span class="input-prefix">$</span>
              <input type="number" id="domainSetupVal" class="field-input has-prefix" value="75" step="5" min="10">
            </div>
          </div>
        """,
        "script_js": """
          function calculate() {
            const rows = parseInt(document.getElementById('rawRows').value) || 10000;
            const junkRate = (parseFloat(document.getElementById('junkRate').value) || 15) / 100;
            document.getElementById('junkLabel').innerText = Math.round(junkRate * 100) + '%';
            const verifyCost = parseFloat(document.getElementById('verifyCostPerK').value) || 5;
            const domains = parseInt(document.getElementById('domainCount').value) || 1;
            const domainVal = parseFloat(document.getElementById('domainSetupVal').value) || 50;

            const junkRows = Math.round(rows * junkRate);
            const cleanRows = rows - junkRows;
            const wastedVerifyCredits = (junkRows / 1000) * verifyCost;
            const totalInfrastructureAtRisk = domains * domainVal;
            const burnRiskScore = junkRate > 0.20 ? 'CRITICAL RISK' : (junkRate > 0.12 ? 'HIGH RISK' : 'MODERATE');
            const burnRiskColor = junkRate > 0.20 ? 'rose' : (junkRate > 0.12 ? 'amber' : 'emerald');

            document.getElementById('outWastedCredits').innerText = '$' + Math.round(wastedVerifyCredits).toLocaleString();
            document.getElementById('outJunkRows').innerText = junkRows.toLocaleString() + ' dirty rows';
            document.getElementById('outCleanRows').innerText = cleanRows.toLocaleString() + ' valid leads';
            document.getElementById('outDomainRisk').innerText = burnRiskScore;
            document.getElementById('outDomainRisk').className = 'breakdown-value ' + (junkRate > 0.12 ? 'neg' : 'pos');
            document.getElementById('outInfrastructureVal').innerText = '$' + totalInfrastructureAtRisk.toLocaleString();
          }
          ['rawRows', 'junkRate', 'verifyCostPerK', 'domainCount', 'domainSetupVal'].forEach(id => {
            document.getElementById(id).addEventListener('input', calculate);
          });
          calculate();
        """,
        "results_html": """
          <div class="metric-highlight">
            <div class="metric-title">Wasted Verification API Spend</div>
            <div class="metric-val amber" id="outWastedCredits">$0</div>
            <div class="metric-subtitle">Dollars saved by pre-cleaning CSVs offline before verification</div>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Junk & Duplicate Rows Removed:</span>
            <span class="breakdown-value neg" id="outJunkRows">0 dirty rows</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Verified Deliverable Leads Remaining:</span>
            <span class="breakdown-value pos" id="outCleanRows">0 valid leads</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Domain Inboxing Burn Risk:</span>
            <span class="breakdown-value neg" id="outDomainRisk">HIGH RISK</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Sending Asset Value Protected:</span>
            <span class="breakdown-value pos" id="outInfrastructureVal">$0</span>
          </div>
        """,
        "faq": [
            ("Why is pre-cleaning CSV files offline better than online cleaners?", "Uploading confidential customer or lead lists to online browser tools exposes sensitive corporate data and burns verification API credits on obvious syntax typos, duplicate domains, and blank cells."),
            ("How many rows can DataScrubber Pro handle without crashing?", "DataScrubber Pro uses local memory-mapped stream processing to clean 2,000,000+ row CSVs (up to 8GB) in 3 to 7 seconds without memory leaks or spreadsheet lockups."),
            ("Can DataScrubber Pro standardize US phone number formats?", "Yes. DataScrubber Pro automatically converts messy phone entries into standard E.164, `(XXX) XXX-XXXX`, or numeric formats while removing alphabetic characters and bad extensions.")
        ]
    },
    {
        "slug": "clipper-saas-comparison",
        "title": "Cloud Clipper SaaS vs Offline Desktop 12-Month Cost Calculator | GetApexLocal.com",
        "h1": "Cloud Clipper SaaS vs. Offline Desktop 12-Month Cost Calculator",
        "tag": "SaaS Subscription Elimination",
        "description": "Compare the compounding annual cost of recurring cloud video clippers (Opus Clip, Submagic, Vidyo.ai) against lifetime offline local desktop workstation software.",
        "pitch_tool": "ClipBounty Studio & GetApexLocal Suite",
        "pitch_price": "$49 / $179 Suite",
        "pitch_tagline": "Own Your Video AI Workstation Forever with Zero SaaS Rent",
        "pitch_body": "Stop paying $350 to $1,200 every year for cloud rendering queues and strict minute limits. ClipBounty Studio runs local GPU speech recognition, silence detection, and auto-captioning directly on your PC or Mac.",
        "main_url": "https://getapexlocal.com/clipbounty-studio",
        "inputs_html": """
          <div class="field-group">
            <div class="field-label"><span>Current Cloud Clipper SaaS</span><span class="hint">Subscription tier</span></div>
            <select id="saasProvider" class="field-select">
              <option value="29" selected>Opus Clip Pro ($29/month - 300 mins)</option>
              <option value="50">Submagic Pro ($50/month - 400 mins)</option>
              <option value="30">Vidyo.ai Pro ($30/month - 300 mins)</option>
              <option value="24">Descript Creator ($24/month / editor)</option>
            </select>
          </div>
          <div class="field-group">
            <div class="field-label"><span>Active Creator Seats / Team Members</span><span class="hint">Users on plan</span></div>
            <input type="number" id="teamSeats" class="field-input" value="1" step="1" min="1">
          </div>
          <div class="field-group">
            <div class="field-label"><span>Videos Processed per Month</span><span class="hint">Upload volume</span></div>
            <input type="number" id="monthlyUploads" class="field-input" value="16" step="2" min="1">
          </div>
          <div class="field-group">
            <div class="field-label"><span>Average Cloud Upload & Queue Delay</span><span class="hint" id="queueLabel">18 Mins / Video</span></div>
            <input type="range" id="cloudDelay" class="field-slider" min="5" max="45" value="18" step="1">
          </div>
          <div class="field-group">
            <div class="field-label"><span>GetApexLocal Alternative Option</span><span class="hint">One-time purchase</span></div>
            <select id="apexOption" class="field-select">
              <option value="49" selected>ClipBounty Studio ($49 one-time)</option>
              <option value="179">Complete 6-Tool Workstation Bundle ($179 one-time)</option>
            </select>
          </div>
        """,
        "script_js": """
          function calculate() {
            const monthlySaaS = parseFloat(document.getElementById('saasProvider').value) || 29;
            const seats = parseInt(document.getElementById('teamSeats').value) || 1;
            const uploads = parseInt(document.getElementById('monthlyUploads').value) || 10;
            const delayMins = parseInt(document.getElementById('cloudDelay').value) || 15;
            document.getElementById('queueLabel').innerText = delayMins + ' Mins / Video';
            const apexCost = parseFloat(document.getElementById('apexOption').value) || 49;

            const year1SaaS = monthlySaaS * seats * 12;
            const year3SaaS = year1SaaS * 3;
            const lifetimeSaved = year3SaaS - apexCost;
            const annualQueueHrs = Math.round((uploads * delayMins * 12) / 60);
            const breakevenMonths = Math.max(1, Math.ceil(apexCost / (monthlySaaS * seats)));

            document.getElementById('outSaved3Yr').innerText = '$' + Math.round(lifetimeSaved).toLocaleString();
            document.getElementById('outYear1SaaS').innerText = '$' + Math.round(year1SaaS).toLocaleString();
            document.getElementById('outYear3SaaS').innerText = '$' + Math.round(year3SaaS).toLocaleString();
            document.getElementById('outApexCost').innerText = '$' + Math.round(apexCost);
            document.getElementById('outQueueHrs').innerText = annualQueueHrs + ' hrs/yr';
            document.getElementById('outBreakeven').innerText = 'Month ' + breakevenMonths;
          }
          ['saasProvider', 'teamSeats', 'monthlyUploads', 'cloudDelay', 'apexOption'].forEach(id => {
            document.getElementById(id).addEventListener('input', calculate);
          });
          calculate();
        """,
        "results_html": """
          <div class="metric-highlight">
            <div class="metric-title">3-Year Dollars Saved with GetApexLocal</div>
            <div class="metric-val" id="outSaved3Yr">$0</div>
            <div class="metric-subtitle">Money kept in your business vs. recurring cloud SaaS subscriptions</div>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">1-Year Cloud SaaS Total Bill:</span>
            <span class="breakdown-value neg" id="outYear1SaaS">$0</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">3-Year Compounding SaaS Bill:</span>
            <span class="breakdown-value neg" id="outYear3SaaS">$0</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">GetApexLocal Lifetime Cost:</span>
            <span class="breakdown-value pos" id="outApexCost">$49</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">Cloud Queue Wait Time Eliminated:</span>
            <span class="breakdown-value pos" id="outQueueHrs">0 hrs/yr</span>
          </div>
          <div class="breakdown-row">
            <span class="breakdown-label">ROI Payback Period:</span>
            <span class="breakdown-value pos" id="outBreakeven">Month 1</span>
          </div>
        """,
        "faq": [
            ("Why are creators ditching cloud video clippers for offline software?", "Cloud video platforms impose severe monthly minute caps, throttle queues during peak hours, and compress video quality during multi-gigabyte browser uploads. Offline desktop tools process directly using your local GPU with unlimited minutes."),
            ("Do I need an expensive high-end graphics card to run ClipBounty Studio?", "No. ClipBounty Studio is optimized to run smoothly on standard modern consumer hardware, including modern Intel/AMD laptops with integrated GPUs and Apple Silicon (M1/M2/M3/M4) Macs."),
            ("What is included in the GetApexLocal 6-Tool Workstation Bundle?", "The Complete Pro Bundle ($179 lifetime) includes CutFlow Pro, ClipBounty Studio, PalletProfit Pro, ShowBuilder Pro, AgencyPixel Hunter Pro, and DataScrubber Pro with lifetime updates and zero subscriptions.")
        ]
    }
]

def render_calculator_page(calc):
    slug = calc["slug"]
    canonical_url = f"https://getapexlocal.com/tools/{slug}/"
    faq_html = ""
    for q, a in calc["faq"]:
        faq_html += f"""
        <div class="faq-item">
          <h3>{q}</h3>
          <p>{a}</p>
        </div>
        """

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{calc["title"]}</title>
  <meta name="description" content="{calc["description"]}">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
  <link rel="canonical" href="{canonical_url}">
  <link rel="icon" type="image/svg+xml" href="https://getapexlocal.com/favicon.svg">

  <!-- OpenGraph / Social -->
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical_url}">
  <meta property="og:title" content="{calc["title"]}">
  <meta property="og:description" content="{calc["description"]}">
  <meta property="og:site_name" content="GetApexLocal.com">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{calc["title"]}">
  <meta name="twitter:description" content="{calc["description"]}">

  <!-- Schema.org WebApplication -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "WebApplication",
    "name": "{calc["h1"]}",
    "url": "{canonical_url}",
    "applicationCategory": "BusinessApplication",
    "operatingSystem": "All",
    "offers": {{
      "@type": "Offer",
      "price": "0.00",
      "priceCurrency": "USD"
    }},
    "author": {{
      "@type": "Organization",
      "name": "GetApexLocal.com",
      "url": "https://getapexlocal.com"
    }}
  }}
  </script>

  <style>
{COMMON_CSS}
  </style>
</head>
<body>

  <header class="header-nav">
    <a href="https://getapexlocal.com" class="brand-link">
      <span>GetApexLocal</span>
      <span class="brand-badge">Tools</span>
    </a>
    <nav class="nav-links">
      <a href="https://getapexlocal.com/#tools">All 6 Tools</a>
      <a href="https://getapexlocal.com/compare/">Comparisons</a>
      <a href="https://apexlocallabs.gumroad.com" target="_blank" rel="noopener">Gumroad</a>
      <a href="https://getapexlocal.com" class="cta-pill">Explore Workstations</a>
    </nav>
  </header>

  <main class="main-container">
    <section class="hero-sec">
      <div class="tag-pill">{calc["tag"]}</div>
      <h1>{calc["h1"]}</h1>
      <p>{calc["description"]}</p>
    </section>

    <div class="calc-grid">
      <!-- INPUTS COLUMN -->
      <div class="card">
        <div class="card-header">
          <span>Calculator Parameters</span>
          <span class="badge-free">100% Free / Client-Side</span>
        </div>
        {calc["inputs_html"]}
      </div>

      <!-- RESULTS COLUMN -->
      <div>
        <div class="card results-card">
          <div class="card-header">
            <span>Real-Time Projections</span>
            <span class="badge-free">Instant Calculation</span>
          </div>
          {calc["results_html"]}

          <!-- PITCH BOX -->
          <div class="pitch-box">
            <span class="pitch-badge">Desktop Workstation Alternative</span>
            <div class="pitch-title">{calc["pitch_tool"]} ({calc["pitch_price"]} Lifetime)</div>
            <p class="pitch-desc">{calc["pitch_body"]}</p>
            <a href="{calc["main_url"]}" class="pitch-cta-btn" target="_blank" rel="noopener">
              Get {calc["pitch_tool"]} Lifetime &rarr;
            </a>
            <div class="alt-buy-links">
              <a href="https://apexlocallabs.gumroad.com" target="_blank" rel="noopener">Gumroad Store</a>
              &bull;
              <a href="https://payhip.com/getapexlocal" target="_blank" rel="noopener">Payhip Store</a>
              &bull;
              <a href="https://whop.com/apexlocallabs" target="_blank" rel="noopener">Whop Store</a>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- COMPARISON SECTION -->
    <div class="comparison-card">
      <h2>Why Smart Operators Choose Offline Desktop Software over Cloud Subscriptions</h2>
      <p>Cloud SaaS tools force creators, agencies, and liquidators into infinite monthly subscriptions, bandwidth-choking upload queues, and third-party data tracking. GetApexLocal workstation tools process 100% of your data offline on your local CPU/GPU with zero privacy leaks and zero recurring bills.</p>
      <div class="table-wrap">
        <table class="seo-table">
          <thead>
            <tr>
              <th>Feature & Capability</th>
              <th>Typical Cloud SaaS</th>
              <th>GetApexLocal Offline Suite</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Pricing Model</strong></td>
              <td>$29 &ndash; $295 / month compounding forever</td>
              <td><strong>One-time lifetime license ($39 &ndash; $59)</strong></td>
            </tr>
            <tr>
              <td><strong>Data Privacy & Security</strong></td>
              <td>Uploads your proprietary data to cloud servers</td>
              <td><strong>100% Offline. Zero telemetry, zero uploads</strong></td>
            </tr>
            <tr>
              <td><strong>Processing Speed & Limits</strong></td>
              <td>Throttled queue times, strict minute/row caps</td>
              <td><strong>Hardware-accelerated C/GPU speed, unlimited runs</strong></td>
            </tr>
            <tr>
              <td><strong>Internet Requirement</strong></td>
              <td>Requires continuous high-speed broadband</td>
              <td><strong>Works on airplanes, remote locations, no internet</strong></td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- FAQS -->
    <section class="faq-sec">
      <h2>Frequently Asked Questions</h2>
      {faq_html}
    </section>
  </main>

  <footer class="site-footer">
    <div class="footer-wrap">
      <div class="footer-col">
        <h4>GetApexLocal.com</h4>
        <p style="color: var(--muted); margin-bottom: 12px; line-height: 1.5;">
          High-performance, offline-first desktop tools built for video creators, live auction sellers, wholesale liquidators, and growth agencies. No subscriptions. No cloud locks.
        </p>
        <p style="color: var(--dim);">&copy; 2026 GetApexLocal. All rights reserved.</p>
      </div>
      <div class="footer-col">
        <h4>Offline Tools</h4>
        <ul>
          <li><a href="https://getapexlocal.com/cutflow-pro">CutFlow Pro ($49)</a></li>
          <li><a href="https://getapexlocal.com/clipbounty-studio">ClipBounty Studio ($49)</a></li>
          <li><a href="https://getapexlocal.com/palletprofit-pro">PalletProfit Pro ($39)</a></li>
          <li><a href="https://getapexlocal.com/showbuilder-pro">ShowBuilder Pro ($49)</a></li>
          <li><a href="https://getapexlocal.com/agencypixel-hunter-pro">AgencyPixel Hunter ($59)</a></li>
          <li><a href="https://getapexlocal.com/datascrubber-pro">DataScrubber Pro ($39)</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Free Calculators</h4>
        <ul>
          <li><a href="https://getapexlocal.com/tools/pallet-bid-calculator/">Pallet Bid Calculator</a></li>
          <li><a href="https://getapexlocal.com/tools/silence-retention-calculator/">Silence Retention Tool</a></li>
          <li><a href="https://getapexlocal.com/tools/whatnot-fee-calculator/">Whatnot Fee Calculator</a></li>
          <li><a href="https://getapexlocal.com/tools/pixel-loss-estimator/">Pixel Loss Estimator</a></li>
          <li><a href="https://getapexlocal.com/tools/csv-bounce-estimator/">CSV Bounce Estimator</a></li>
          <li><a href="https://getapexlocal.com/tools/clipper-saas-comparison/">SaaS Cost Calculator</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Storefronts</h4>
        <ul>
          <li><a href="https://getapexlocal.com" target="_blank" rel="noopener">Official Website</a></li>
          <li><a href="https://apexlocallabs.gumroad.com" target="_blank" rel="noopener">Gumroad Store</a></li>
          <li><a href="https://payhip.com/getapexlocal" target="_blank" rel="noopener">Payhip Store</a></li>
          <li><a href="https://whop.com/apexlocallabs" target="_blank" rel="noopener">Whop Marketplace</a></li>
          <li><a href="https://github.com/mixedgoods/GetApexLocal-Offline-Workstation-Suite" target="_blank" rel="noopener">GitHub Repository</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      GetApexLocal.com &bull; Designed & engineered for private, offline desktop productivity.
    </div>
  </footer>

  <script>
{calc["script_js"]}
  </script>
</body>
</html>
"""
    return html

def main():
    print("=" * 70)
    print("Apex Local Labs - Multi-Cloud Parasite Calculator Generator")
    print("=" * 70)

    for calc in CALCULATORS:
        slug = calc["slug"]
        html_content = render_calculator_page(calc)

        # 1. Save in cloud-mirrors/<slug>/index.html
        mirror_folder = os.path.join(MIRRORS_DIR, slug)
        os.makedirs(mirror_folder, exist_ok=True)
        mirror_file = os.path.join(mirror_folder, "index.html")
        with open(mirror_file, "w", encoding="utf-8") as f:
            f.write(html_content)

        # 2. Save in docs/tools/<slug>/index.html (GitHub Pages)
        docs_tool_folder = os.path.join(DOCS_TOOLS_DIR, slug)
        os.makedirs(docs_tool_folder, exist_ok=True)
        docs_file = os.path.join(docs_tool_folder, "index.html")
        with open(docs_file, "w", encoding="utf-8") as f:
            f.write(html_content)

        # 3. Save in prod/tools/<slug>/index.html
        prod_tool_folder = os.path.join(PROD_TOOLS_DIR, slug)
        os.makedirs(prod_tool_folder, exist_ok=True)
        prod_file = os.path.join(prod_tool_folder, "index.html")
        with open(prod_file, "w", encoding="utf-8") as f:
            f.write(html_content)

        print(f"[+] Generated Calculator: {slug} -> {mirror_file}")

    print("\n[+] All 6 Calculators built and distributed to:")
    print(f"    - {MIRRORS_DIR}")
    print(f"    - {DOCS_TOOLS_DIR}")
    print(f"    - {PROD_TOOLS_DIR}")

if __name__ == "__main__":
    main()
