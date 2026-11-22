/**
 * GetApexLocal.com - Profit & Savings Flex Card Engine, Shareable Links, Embed Snippets & PWA Manager
 * Strictly uses "GetApexLocal.com" on all watermarks, share cards, and embed footers.
 */

var deferredPrompt = null;

// Initialize when DOM loads
document.addEventListener('DOMContentLoaded', function() {
    initSharedAuditBanner();
    initPWA();
    initAutoCalc();
});

// Toast notification helper
function showToast(msg) {
    var toast = document.getElementById('flex-toast');
    if (!toast) {
        toast = document.createElement('div');
        toast.id = 'flex-toast';
        toast.style.cssText = 'position:fixed;bottom:24px;left:50%;transform:translateX(-50%);background:#10b981;color:#042f2e;padding:10px 22px;border-radius:30px;font-weight:700;font-size:13px;z-index:99999;box-shadow:0 8px 24px rgba(0,0,0,0.5);display:none;letter-spacing:0.3px;';
        document.body.appendChild(toast);
    }
    toast.innerText = msg;
    toast.style.display = 'block';
    setTimeout(function() { toast.style.display = 'none'; }, 3200);
}

// 1. TOP CALLOUT BANNER FOR SHARED AUDIT LINKS
function initSharedAuditBanner() {
    var params = new URLSearchParams(window.location.search);
    var profit = params.get('profit');
    var tool = params.get('tool');

    if (profit || tool) {
        var banner = document.getElementById('shared-audit-banner');
        if (!banner) {
            banner = document.createElement('div');
            banner.id = 'shared-audit-banner';
            banner.style.cssText = 'background:linear-gradient(90deg,#0f172a 0%,#064e3b 50%,#0f172a 100%);border-bottom:2px solid #10b981;color:#fff;padding:12px 18px;font-size:13px;position:sticky;top:0;z-index:9999;box-shadow:0 6px 20px rgba(0,0,0,0.4);';
            var inner = document.createElement('div');
            inner.style.cssText = 'max-width:1160px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px;';
            
            var toolName = 'ROI Audit';
            if (tool === 'pallet') toolName = 'Pallet Liquidation Profit Audit';
            else if (tool === 'clipping') toolName = 'Whop Content Rewards Clipping Audit';
            else if (tool === 'agency') toolName = 'Agency SaaS & Data Savings Audit';

            var metricStr = profit ? ('$' + parseFloat(profit).toLocaleString() + ' Value') : 'Shared Numbers';

            inner.innerHTML = '<div style="display:flex;align-items:center;gap:8px;">' +
                '<span style="background:#10b981;color:#042f2e;font-weight:800;font-size:11px;padding:3px 8px;border-radius:6px;text-transform:uppercase;">🎯 Shared Audit</span>' +
                '<span>Someone ran a <strong>' + toolName + '</strong> showing <strong style="color:#34d399;">' + metricStr + '</strong>! Test your own numbers below or unlock the full offline desktop tool.</span>' +
                '</div>' +
                '<div style="display:flex;align-items:center;gap:10px;">' +
                '<a href="#calculators-hub" style="background:#38bdf8;color:#0b0f19;font-weight:700;padding:5px 12px;border-radius:6px;text-decoration:none;font-size:12px;">Run Your Numbers ↓</a>' +
                '<button onclick="closeSharedBanner()" style="background:none;border:none;color:#9ca3af;font-size:16px;cursor:pointer;padding:0 4px;">✕</button>' +
                '</div>';
            banner.appendChild(inner);
            document.body.insertBefore(banner, document.body.firstChild);
        }
    }
}

function closeSharedBanner() {
    var b = document.getElementById('shared-audit-banner');
    if (b) b.style.display = 'none';
}

// 2. PALLET PROFIT & SAFE-BID CALCULATOR
function calcPallet(pfx) {
    pfx = pfx || '';
    var elMsrp = document.getElementById(pfx + 'pallet_msrp') || document.getElementById('msrp');
    var elRecov = document.getElementById(pfx + 'pallet_recov') || document.getElementById('recov') || document.getElementById('recovery');
    var elFee = document.getElementById(pfx + 'pallet_fee') || document.getElementById('fee');
    var elFreight = document.getElementById(pfx + 'pallet_freight') || document.getElementById('freight');
    var elCost = document.getElementById(pfx + 'pallet_cost') || document.getElementById('bid');

    var msrp = parseFloat(elMsrp ? elMsrp.value : 5000) || 0;
    var recov = (parseFloat(elRecov ? elRecov.value : 35) || 0) / 100;
    var fee = (parseFloat(elFee ? elFee.value : 13.25) || 0) / 100;
    var freight = parseFloat(elFreight ? elFreight.value : 220) || 0;
    var cost = parseFloat(elCost ? elCost.value : 500) || 0;

    var gross = msrp * recov;
    var feeAmount = gross * fee;
    var deductions = feeAmount + freight;
    var netPayout = Math.max(0, gross - deductions);
    var netProfit = netPayout - cost;
    var roi = cost > 0 ? (netProfit / cost * 100) : 0;
    var maxSafeBid = netPayout / 2; // Target 100% ROI

    // Update DOM if elements exist
    var outGross = document.getElementById(pfx + 'pallet_out_gross');
    if (outGross) outGross.innerText = '$' + gross.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2});

    var outNetPayout = document.getElementById(pfx + 'pallet_out_netpayout');
    if (outNetPayout) outNetPayout.innerText = '$' + netPayout.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2});

    var outProfit = document.getElementById(pfx + 'pallet_out_profit') || document.getElementById('profitOutput');
    if (outProfit) {
        var strProfit = (netProfit >= 0 ? '+$' : '-$') + Math.abs(netProfit).toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2});
        outProfit.innerText = strProfit;
        outProfit.style.color = netProfit >= 0 ? '#34d399' : '#f87171';
    }

    var outMaxBid = document.getElementById(pfx + 'pallet_out_maxbid') || document.getElementById('bidOutput');
    if (outMaxBid) {
        outMaxBid.innerText = 'Maximum Safe Bid (For 100% ROI / Double Your Money): $' + maxSafeBid.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2});
    }

    var outRoi = document.getElementById(pfx + 'pallet_out_roi');
    if (outRoi) outRoi.innerText = 'ROI: ' + roi.toFixed(1) + '%';

    return {
        tool: 'pallet',
        msrp: msrp,
        recov: (recov * 100).toFixed(0),
        fee: (fee * 100).toFixed(2),
        freight: freight,
        cost: cost,
        gross: gross,
        netPayout: netPayout,
        netProfit: netProfit,
        roi: roi,
        maxSafeBid: maxSafeBid
    };
}

// 3. WHOP CONTENT REWARDS & SHORT-FORM CLIPPING CALCULATOR
function calcClipping(pfx) {
    pfx = pfx || '';
    var elViews = document.getElementById(pfx + 'clip_views');
    var elRpm = document.getElementById(pfx + 'clip_rpm');
    var elChannels = document.getElementById(pfx + 'clip_channels');
    var elSaas = document.getElementById(pfx + 'clip_saas');

    var views = parseFloat(elViews ? elViews.value : 1500000) || 0;
    var rpm = parseFloat(elRpm ? elRpm.value : 1.50) || 0;
    var channels = parseFloat(elChannels ? elChannels.value : 3) || 1;
    var saas = parseFloat(elSaas ? elSaas.value : 87) || 0;

    var payout = (views / 1000) * rpm;
    var annualSaas = saas * 12;
    var totalMonthly = payout + saas;
    var hoursSaved = Math.round((views / 100000) * 2.8);

    var outPayout = document.getElementById(pfx + 'clip_out_payout');
    if (outPayout) outPayout.innerText = '$' + payout.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2});

    var outTotal = document.getElementById(pfx + 'clip_out_total');
    if (outTotal) outTotal.innerText = '$' + totalMonthly.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2}) + ' / mo';

    var outAnnual = document.getElementById(pfx + 'clip_out_annual');
    if (outAnnual) outAnnual.innerText = '$' + annualSaas.toLocaleString() + '/yr SaaS Fees Eliminated with ClipBounty Studio';

    var outHours = document.getElementById(pfx + 'clip_out_hours');
    if (outHours) outHours.innerText = '~' + hoursSaved + ' Hours/mo Saved Offline';

    return {
        tool: 'clipping',
        views: views,
        rpm: rpm,
        channels: channels,
        saas: saas,
        payout: payout,
        totalMonthly: totalMonthly,
        annualSaas: annualSaas,
        hoursSaved: hoursSaved
    };
}

// 4. AGENCY PIXEL & CSV DATA AUTOMATION SAVINGS CALCULATOR
function calcAgency(pfx) {
    pfx = pfx || '';
    var elLeads = document.getElementById(pfx + 'agency_leads');
    var elSaas = document.getElementById(pfx + 'agency_saas');
    var elHours = document.getElementById(pfx + 'agency_hours');

    var leads = parseFloat(elLeads ? elLeads.value : 5000) || 0;
    var monthlySaas = parseFloat(elSaas ? elSaas.value : 543) || 0; // BuiltWith + Clay + Scraper
    var hours = parseFloat(elHours ? elHours.value : 15) || 0;

    var annualSaas = monthlySaas * 12;
    var laborSaved = hours * 40; // $40/hr agency time
    var totalMonthly = monthlySaas + laborSaved;
    var totalYearly = totalMonthly * 12;

    var outSaas = document.getElementById(pfx + 'agency_out_saas');
    if (outSaas) outSaas.innerText = '$' + annualSaas.toLocaleString() + '/yr Eliminated';

    var outLabor = document.getElementById(pfx + 'agency_out_labor');
    if (outLabor) outLabor.innerText = '$' + laborSaved.toLocaleString() + '/mo Labor Saved';

    var outTotal = document.getElementById(pfx + 'agency_out_total');
    if (outTotal) outTotal.innerText = '$' + totalYearly.toLocaleString() + '/yr Total Realized Value';

    return {
        tool: 'agency',
        leads: leads,
        monthlySaas: monthlySaas,
        hours: hours,
        annualSaas: annualSaas,
        totalYearly: totalYearly,
        laborSaved: laborSaved
    };
}

// 5. AUTO-CALCULATION & QUERY PARAM PRE-FILL ON LOAD
function initAutoCalc() {
    var p = new URLSearchParams(window.location.search);
    var tool = p.get('tool');

    if (tool === 'pallet' || p.has('msrp')) {
        var elMsrp = document.getElementById('pallet_msrp') || document.getElementById('msrp');
        if (elMsrp && p.has('msrp')) elMsrp.value = p.get('msrp');
        var elRecov = document.getElementById('pallet_recov') || document.getElementById('recov') || document.getElementById('recovery');
        if (elRecov && p.has('recov')) elRecov.value = p.get('recov');
        var elFee = document.getElementById('pallet_fee') || document.getElementById('fee');
        if (elFee && p.has('fee')) elFee.value = p.get('fee');
        var elFreight = document.getElementById('pallet_freight') || document.getElementById('freight');
        if (elFreight && p.has('freight')) elFreight.value = p.get('freight');
        var elCost = document.getElementById('pallet_cost') || document.getElementById('bid');
        if (elCost && p.has('bid')) elCost.value = p.get('bid');
    } else if (tool === 'clipping' || p.has('views')) {
        var elViews = document.getElementById('clip_views');
        if (elViews && p.has('views')) elViews.value = p.get('views');
        var elRpm = document.getElementById('clip_rpm');
        if (elRpm && p.has('rpm')) elRpm.value = p.get('rpm');
        var elChannels = document.getElementById('clip_channels');
        if (elChannels && p.has('channels')) elChannels.value = p.get('channels');
        var elSaas = document.getElementById('clip_saas');
        if (elSaas && p.has('saas')) elSaas.value = p.get('saas');
    } else if (tool === 'agency' || p.has('leads')) {
        var elLeads = document.getElementById('agency_leads');
        if (elLeads && p.has('leads')) elLeads.value = p.get('leads');
        var elSaasA = document.getElementById('agency_saas');
        if (elSaasA && p.has('saas')) elSaasA.value = p.get('saas');
        var elHours = document.getElementById('agency_hours');
        if (elHours && p.has('hours')) elHours.value = p.get('hours');
    }

    // Trigger all calculations
    if (document.getElementById('pallet_msrp') || document.getElementById('msrp')) calcPallet();
    if (document.getElementById('clip_views')) calcClipping();
    if (document.getElementById('agency_leads')) calcAgency();
}

// 6. VIRAL HTML5 CANVAS FLEX CARD GENERATOR
function saveFlexCard(toolType, pfx) {
    pfx = pfx || '';
    var data = null;
    var title = '';
    var badgeText = '';
    var mainMetric = '';
    var subMetric = '';
    var paramList = [];
    var filename = 'GetApexLocal-Profit-Card.png';

    if (toolType === 'pallet') {
        data = calcPallet(pfx);
        title = 'Wholesale Pallet ROI & Safe Bid Breakdown';
        badgeText = 'LIQUIDATION PALLET ROI AUDIT';
        mainMetric = (data.netProfit >= 0 ? '+$' : '-$') + Math.abs(data.netProfit).toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2}) + ' Net Profit';
        subMetric = 'Max Safe Bid (100% ROI): $' + data.maxSafeBid.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2}) + ' | ROI: ' + data.roi.toFixed(1) + '%';
        paramList = [
            { label: 'PALLET MSRP', val: '$' + Number(data.msrp).toLocaleString() },
            { label: 'RECOVERY RATE', val: data.recov + '%' },
            { label: 'CHANNEL FEE', val: data.fee + '%' },
            { label: 'EST. PALLET COST', val: '$' + Number(data.cost).toLocaleString() }
        ];
        filename = 'GetApexLocal-Pallet-Profit-Card.png';
    } else if (toolType === 'clipping') {
        data = calcClipping(pfx);
        title = 'Whop Content Rewards & Clipping Payout';
        badgeText = 'WHOP CLIPPING & CONTENT REWARDS AUDIT';
        mainMetric = '$' + data.totalMonthly.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2}) + ' / mo Realized Value';
        subMetric = '$' + data.annualSaas.toLocaleString() + '/yr SaaS Fees Eliminated with ClipBounty Studio';
        paramList = [
            { label: 'MONTHLY VIEWS', val: (data.views / 1000000).toFixed(1) + 'M' },
            { label: 'REWARD RPM', val: '$' + data.rpm.toFixed(2) },
            { label: 'CHANNELS', val: data.channels + ' Active' },
            { label: 'TIME SAVED', val: '~' + data.hoursSaved + ' hrs/mo' }
        ];
        filename = 'GetApexLocal-Clipping-Earnings-Card.png';
    } else if (toolType === 'agency') {
        data = calcAgency(pfx);
        title = 'Agency Tech-Stack & CSV Data Savings';
        badgeText = 'AGENCY TECH-STACK & AUTOMATION AUDIT';
        mainMetric = '$' + data.annualSaas.toLocaleString() + '/yr SaaS Fees Eliminated';
        subMetric = '$' + data.totalYearly.toLocaleString() + '/yr Combined Value with AgencyPixel Hunter Pro';
        paramList = [
            { label: 'MONTHLY LEADS', val: Number(data.leads).toLocaleString() },
            { label: 'REPLACED SAAS', val: '$' + data.monthlySaas + '/mo' },
            { label: 'HOURS SAVED', val: data.hours + ' hrs/mo' },
            { label: 'LABOR SAVED', val: '$' + data.laborSaved + '/mo' }
        ];
        filename = 'GetApexLocal-Agency-Savings-Card.png';
    }

    if (!data) return;

    var canvas = document.createElement('canvas');
    canvas.width = 1200;
    canvas.height = 630;
    var ctx = canvas.getContext('2d');

    // Background Gradient
    var grad = ctx.createLinearGradient(0, 0, 1200, 630);
    grad.addColorStop(0, '#090d16');
    grad.addColorStop(0.5, '#0e1626');
    grad.addColorStop(1, '#08101e');
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, 1200, 630);

    // Frame border
    ctx.strokeStyle = '#1e293b';
    ctx.lineWidth = 4;
    ctx.strokeRect(30, 30, 1140, 570);

    // Top Tag Badge
    ctx.fillStyle = toolType === 'clipping' ? '#7c3aed' : (toolType === 'agency' ? '#0369a1' : '#059669');
    ctx.beginPath();
    ctx.roundRect(60, 55, 360, 36, 8);
    ctx.fill();
    ctx.fillStyle = '#ffffff';
    ctx.font = 'bold 16px sans-serif';
    ctx.fillText(badgeText, 78, 79);

    // Main Header
    ctx.fillStyle = '#ffffff';
    ctx.font = 'bold 44px sans-serif';
    ctx.fillText(title, 60, 145);

    // Parameter Cards row
    paramList.forEach(function(p, i) {
        var x = 60 + (i * 275);
        ctx.fillStyle = '#111827';
        ctx.beginPath();
        ctx.roundRect(x, 175, 260, 90, 10);
        ctx.fill();
        ctx.strokeStyle = '#1f2937';
        ctx.lineWidth = 2;
        ctx.stroke();

        ctx.fillStyle = '#9ca3af';
        ctx.font = '12px sans-serif';
        ctx.fillText(p.label, x + 16, 204);

        ctx.fillStyle = '#f3f4f6';
        ctx.font = 'bold 24px sans-serif';
        ctx.fillText(p.val, x + 16, 242);
    });

    // Big Center Highlight Box
    var boxGrad = ctx.createLinearGradient(60, 290, 1140, 480);
    if (toolType === 'clipping') {
        boxGrad.addColorStop(0, '#3b0764');
        boxGrad.addColorStop(1, '#581c87');
    } else if (toolType === 'agency') {
        boxGrad.addColorStop(0, '#0c4a6e');
        boxGrad.addColorStop(1, '#075985');
    } else {
        boxGrad.addColorStop(0, '#064e3b');
        boxGrad.addColorStop(1, '#065f46');
    }
    ctx.fillStyle = boxGrad;
    ctx.beginPath();
    ctx.roundRect(60, 290, 1080, 210, 16);
    ctx.fill();
    ctx.strokeStyle = toolType === 'clipping' ? '#a855f7' : (toolType === 'agency' ? '#38bdf8' : '#10b981');
    ctx.lineWidth = 3;
    ctx.stroke();

    ctx.fillStyle = '#a7f3d0';
    if (toolType === 'clipping') ctx.fillStyle = '#e9d5ff';
    if (toolType === 'agency') ctx.fillStyle = '#bae6fd';
    ctx.font = 'bold 20px sans-serif';
    ctx.fillText('AUDIT SUMMARY • 100% OFFLINE WINDOWS EXECUTION', 100, 340);

    ctx.fillStyle = '#ffffff';
    ctx.font = 'bold 58px sans-serif';
    ctx.fillText(mainMetric, 100, 415);

    ctx.fillStyle = '#facc15';
    ctx.font = 'bold 22px sans-serif';
    ctx.fillText(subMetric, 100, 465);

    // Strict Watermark requirement:
    // "CALCULATED FREE AT GETAPEXLOCAL.COM • ZERO-SUBSCRIPTION OFFLINE TOOLS"
    ctx.fillStyle = '#38bdf8';
    ctx.font = 'bold 18px sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText('CALCULATED FREE AT GETAPEXLOCAL.COM • ZERO-SUBSCRIPTION OFFLINE TOOLS', 600, 560);

    // Download PNG
    var a = document.createElement('a');
    a.download = filename;
    a.href = canvas.toDataURL('image/png');
    a.click();
    showToast('📸 Profit Card downloaded! Ready to flex on Discord/X');
}

// 7. COPY SHAREABLE AUDIT LINK
function copyShareAuditLink(toolType, pfx) {
    pfx = pfx || '';
    var params = new URLSearchParams({ tool: toolType });

    if (toolType === 'pallet') {
        var d = calcPallet(pfx);
        params.set('msrp', d.msrp);
        params.set('recov', d.recov);
        params.set('fee', d.fee);
        params.set('freight', d.freight);
        params.set('bid', d.cost);
        params.set('profit', d.netProfit.toFixed(2));
    } else if (toolType === 'clipping') {
        var c = calcClipping(pfx);
        params.set('views', c.views);
        params.set('rpm', c.rpm);
        params.set('channels', c.channels);
        params.set('saas', c.saas);
        params.set('profit', c.totalMonthly.toFixed(2));
    } else if (toolType === 'agency') {
        var a = calcAgency(pfx);
        params.set('leads', a.leads);
        params.set('saas', a.monthlySaas);
        params.set('hours', a.hours);
        params.set('profit', a.annualSaas);
    }

    var shareUrl = 'https://getapexlocal.com/free?' + params.toString();
    navigator.clipboard.writeText(shareUrl).then(function() {
        showToast('✅ Shareable audit link copied! Ready to paste in Discord or X');
    }).catch(function() {
        showToast('Link: ' + shareUrl);
    });
}

// 8. EMBED MODAL SNIPPET MANAGER
function openEmbedModal(toolType) {
    var embedFile = toolType === 'clipping' ? 'clip-calc' : 'pallet-calc';
    var title = toolType === 'clipping' ? 'Whop Clipping Calculator' : 'Whatnot vs. eBay Pallet Calculator';
    var snippet = '<iframe src="https://getapexlocal.com/embed/' + embedFile + '" width="100%" height="520" frameborder="0" style="border:1px solid #1f2937;border-radius:12px;max-width:640px;"></iframe>';

    var modal = document.getElementById('embed-modal');
    if (!modal) {
        modal = document.createElement('div');
        modal.id = 'embed-modal';
        modal.style.cssText = 'position:fixed;top:0;left:0;width:100%;height:100%;background:rgba(0,0,0,0.8);display:flex;align-items:center;justify-content:center;z-index:999999;padding:16px;';
        document.body.appendChild(modal);
    }

    modal.innerHTML = '<div style="background:#111827;border:1px solid #374151;border-radius:14px;max-width:580px;width:100%;padding:24px;box-shadow:0 20px 40px rgba(0,0,0,0.8);">' +
        '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;">' +
        '<h3 style="color:#f9fafb;margin:0;font-size:18px;">Embed ' + title + ' Free</h3>' +
        '<button onclick="closeEmbedModal()" style="background:none;border:none;color:#9ca3af;font-size:20px;cursor:pointer;">✕</button>' +
        '</div>' +
        '<p style="color:#9ca3af;font-size:13px;margin-bottom:14px;">Copy and paste this clean iframe snippet into your WordPress blog, Notion page, Ghost site, or custom HTML:</p>' +
        '<textarea id="embed-code-text" readonly style="width:100%;height:105px;background:#0b0f19;border:1px solid #374151;border-radius:8px;color:#38bdf8;padding:10px;font-family:monospace;font-size:12px;resize:none;">' + snippet + '</textarea>' +
        '<div style="display:flex;gap:10px;margin-top:16px;">' +
        '<button onclick="copyEmbedSnippet()" style="flex:1;background:#0284c7;color:#fff;border:none;padding:10px 16px;border-radius:8px;font-weight:700;cursor:pointer;font-size:13px;">📋 Copy 1-Click Embed Snippet</button>' +
        '<button onclick="closeEmbedModal()" style="background:#1f2937;color:#d1d5db;border:1px solid #374151;padding:10px 16px;border-radius:8px;font-weight:600;cursor:pointer;font-size:13px;">Close</button>' +
        '</div>' +
        '</div>';
    modal.style.display = 'flex';
}

function closeEmbedModal() {
    var modal = document.getElementById('embed-modal');
    if (modal) modal.style.display = 'none';
}

function copyEmbedSnippet() {
    var ta = document.getElementById('embed-code-text');
    if (ta) {
        ta.select();
        navigator.clipboard.writeText(ta.value).then(function() {
            showToast('✅ Embed code copied to clipboard!');
            setTimeout(closeEmbedModal, 800);
        });
    }
}

// 9. PWA ("INSTALL CALCULATOR APP")
function initPWA() {
    window.addEventListener('beforeinstallprompt', function(e) {
        e.preventDefault();
        deferredPrompt = e;
        var btn = document.getElementById('btn-pwa-install');
        if (btn) btn.style.display = 'inline-flex';
    });

    if ('serviceWorker' in navigator) {
        navigator.serviceWorker.register('/sw.js').catch(function(err) {
            console.log('SW registration error:', err);
        });
    }
}

function installPWA() {
    if (deferredPrompt) {
        deferredPrompt.prompt();
        deferredPrompt.userChoice.then(function(choice) {
            if (choice.outcome === 'accepted') {
                showToast('🚀 GetApexLocal Calculator App installed!');
            }
            deferredPrompt = null;
        });
    } else {
        showToast('📲 To install: tap Share (iOS) or Menu (Chrome) -> "Add to Home Screen"');
    }
}
