/**
 * ============================================================================
 *  GETAPEXLOCAL.COM — MASTER 1-FILE REVENUE, ANALYTICS & CLICK-PROOF CONFIG
 * ============================================================================
 *  60-SECOND OWNER TAKEOVER GUIDE:
 *  To switch every checkout link, affiliate link, contact email, GA4 tag,
 *  or AdSense ID across the entire website in 60 seconds, edit ONLY the
 *  values inside `window.GETAPEXLOCAL_CONFIG` below and re-deploy.
 * ============================================================================
 */

window.GETAPEXLOCAL_CONFIG = {
  // Brand & Support Contact
  brandName: "GetApexLocal.com",
  siteUrl: "https://getapexlocal.com",
  ownerContactEmail: "support@getapexlocal.com",

  // Master Storefront Base URLs (swap these or individual URLs below)
  gumroadBaseUrl: "https://apexlocallabs.gumroad.com",
  payhipBaseUrl: "https://payhip.com/getapexlocal",
  whopBaseUrl: "https://whop.com/apexlocallabs/products/",
  affiliateUrl: "https://apexlocallabs.gumroad.com/affiliates",

  // Analytics & Ad Monetization Toggles
  // Leave adsensePublisherId as "" to keep the site ad-free, or set e.g. "ca-pub-XXXXXXXXXXXXXXXX"
  adsensePublisherId: "",
  // Set to "" to disable Google Analytics 4, or replace with buyer's GA4 Measurement ID
  ga4MeasurementId: "G-WQDDD9FCFY",

  // All 6 Offline Windows Utilities + $179 6-Tool Bundle Checkout Mapping
  products: {
    bundle: {
      name: "GetApexLocal.com 6-Tool Toolkit Bundle",
      price: 179,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/apex-pro-bundle",
      payhipUrl: "https://payhip.com/getapexlocal",
      whopUrl: "https://whop.com/apexlocallabs/products/ultimate-creator-reseller-bundle/"
    },
    cutflow: {
      name: "CutFlow Pro (v1.0)",
      price: 49,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/cutflow-pro",
      payhipUrl: "https://payhip.com/getapexlocal",
      whopUrl: "https://whop.com/apexlocallabs/products/cutflowpro/"
    },
    clipbounty: {
      name: "ClipBounty Studio (v1.0)",
      price: 49,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/clipbounty-studio",
      payhipUrl: "https://payhip.com/getapexlocal",
      whopUrl: "https://whop.com/apexlocallabs/products/clipbounty-studio-offline-9-16-split-screen-clipper-caption-burner/"
    },
    palletprofit: {
      name: "PalletProfit Pro (v1.1.1)",
      price: 39,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/palletprofit-pro",
      payhipUrl: "https://payhip.com/getapexlocal",
      whopUrl: "https://whop.com/apexlocallabs/products/palletprofitpro/"
    },
    showbuilder: {
      name: "ShowBuilder Pro (v1.0)",
      price: 49,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/showbuilder-pro",
      payhipUrl: "https://payhip.com/getapexlocal",
      whopUrl: "https://whop.com/apexlocallabs/products/showbuilderpro/"
    },
    datascrubber: {
      name: "DataScrubber Pro (v1.0)",
      price: 39,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/datascrubber-pro",
      payhipUrl: "https://payhip.com/getapexlocal",
      whopUrl: "https://whop.com/apexlocallabs/products/datascrubberpro/"
    },
    agencypixel: {
      name: "AgencyPixel Hunter Pro (v2.4)",
      price: 59,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro",
      payhipUrl: "https://payhip.com/getapexlocal",
      whopUrl: "https://whop.com/apexlocallabs/products/agencypixelhunter/"
    }
  }
};

/**
 * ============================================================================
 *  RUNTIME ENGINE: ANALYTICS, LINK BINDER & CHECKOUT CLICK-PROOF TRACKER
 *  (No need to edit below this line for standard checkout/owner swaps)
 * ============================================================================
 */
(function () {
  var cfg = window.GETAPEXLOCAL_CONFIG || {};
  var STORAGE_KEY = "getapexlocal_click_proof_v1";

  // 1. Dynamic Google Analytics 4 Loader
  if (cfg.ga4MeasurementId && typeof cfg.ga4MeasurementId === "string" && cfg.ga4MeasurementId.trim()) {
    var gaId = cfg.ga4MeasurementId.trim();
    if (!document.querySelector('script[src*="googletagmanager.com/gtag/js"]')) {
      var gaScript = document.createElement("script");
      gaScript.async = true;
      gaScript.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(gaId);
      document.head.appendChild(gaScript);
    }
    window.dataLayer = window.dataLayer || [];
    if (typeof window.gtag !== "function") {
      window.gtag = function () { window.dataLayer.push(arguments); };
    }
    window.gtag("js", new Date());
    window.gtag("config", gaId, { send_page_view: true });
  }

  // 2. Optional Google AdSense Loader
  if (cfg.adsensePublisherId && typeof cfg.adsensePublisherId === "string" && cfg.adsensePublisherId.trim()) {
    var pubId = cfg.adsensePublisherId.trim();
    if (!document.querySelector('script[src*="pagead2.googlesyndication.com"]')) {
      var adScript = document.createElement("script");
      adScript.async = true;
      adScript.crossOrigin = "anonymous";
      adScript.src = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=" + encodeURIComponent(pubId);
      document.head.appendChild(adScript);
    }
  }

  // 3. Helper: Resolve Checkout URL from Config
  function resolveCheckoutUrl(productKey, platformKey) {
    var platform = (platformKey || "gumroad").toLowerCase();
    var prod = (cfg.products && productKey) ? cfg.products[productKey] : null;

    if (productKey === "affiliate") {
      if (platform === "whop") return cfg.whopBaseUrl || "https://whop.com/apexlocallabs/products/";
      if (platform === "payhip") return cfg.payhipBaseUrl || "https://payhip.com/getapexlocal";
      return cfg.affiliateUrl || (cfg.gumroadBaseUrl + "/affiliates");
    }

    if (prod) {
      if (platform === "gumroad" && prod.gumroadUrl) return prod.gumroadUrl;
      if (platform === "payhip" && prod.payhipUrl) return prod.payhipUrl;
      if (platform === "whop" && prod.whopUrl) return prod.whopUrl;
    }

    if (platform === "payhip") return cfg.payhipBaseUrl;
    if (platform === "whop") return cfg.whopBaseUrl;
    return cfg.gumroadBaseUrl;
  }

  // 4. Helper: Infer product/platform/price from anchor element
  function inferClickMeta(anchor) {
    var href = anchor.getAttribute("href") || anchor.href || "";
    var lower = href.toLowerCase();
    var product = anchor.getAttribute("data-product") || "";
    var platform = anchor.getAttribute("data-platform") || "";

    if (!platform) {
      if (lower.indexOf("gumroad.com") !== -1) platform = "gumroad";
      else if (lower.indexOf("payhip.com") !== -1) platform = "payhip";
      else if (lower.indexOf("whop.com") !== -1) platform = "whop";
    }

    if (!product) {
      if (lower.indexOf("affiliates") !== -1) product = "affiliate";
      else if (lower.indexOf("cutflow") !== -1) product = "cutflow";
      else if (lower.indexOf("clipbounty") !== -1) product = "clipbounty";
      else if (lower.indexOf("palletprofit") !== -1) product = "palletprofit";
      else if (lower.indexOf("showbuilder") !== -1) product = "showbuilder";
      else if (lower.indexOf("datascrubber") !== -1) product = "datascrubber";
      else if (lower.indexOf("agencypixel") !== -1) product = "agencypixel";
      else if (lower.indexOf("bundle") !== -1 || lower.indexOf("toolkit") !== -1) product = "bundle";
      else product = "storefront";
    }

    var price = 0;
    if (cfg.products && cfg.products[product] && typeof cfg.products[product].price === "number") {
      price = cfg.products[product].price;
    } else if (product === "palletprofit" || product === "datascrubber") {
      price = 39;
    } else if (product === "agencypixel") {
      price = 59;
    } else if (product === "bundle") {
      price = 179;
    } else if (product !== "affiliate" && product !== "storefront") {
      price = 49;
    }

    return {
      product: product,
      platform: platform || "gumroad",
      price: price,
      url: anchor.href || href,
      label: (anchor.textContent || anchor.innerText || "").trim().replace(/\s+/g, " ").slice(0, 90)
    };
  }

  // 5. LocalStorage Click-Proof Persistence
  function readStats() {
    var empty = {
      totalClicks: 0,
      estimatedValue: 0,
      byProduct: {},
      byPlatform: { gumroad: 0, payhip: 0, whop: 0 },
      byPage: {},
      recent: []
    };
    try {
      var raw = window.localStorage.getItem(STORAGE_KEY);
      if (!raw) return empty;
      var parsed = JSON.parse(raw);
      return {
        totalClicks: Number(parsed.totalClicks) || 0,
        estimatedValue: Number(parsed.estimatedValue) || 0,
        byProduct: parsed.byProduct || {},
        byPlatform: parsed.byPlatform || { gumroad: 0, payhip: 0, whop: 0 },
        byPage: parsed.byPage || {},
        recent: Array.isArray(parsed.recent) ? parsed.recent : []
      };
    } catch (e) {
      return empty;
    }
  }

  function writeStats(stats) {
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(stats));
    } catch (e) {
      // Fail silently in private browsing modes with disabled storage
    }
  }

  function recordCheckoutClick(meta) {
    var stats = readStats();
    var pagePath = window.location.pathname || "/";
    stats.totalClicks += 1;
    stats.estimatedValue += Number(meta.price) || 0;
    stats.byProduct[meta.product] = (stats.byProduct[meta.product] || 0) + 1;
    stats.byPlatform[meta.platform] = (stats.byPlatform[meta.platform] || 0) + 1;
    stats.byPage[pagePath] = (stats.byPage[pagePath] || 0) + 1;
    stats.recent.unshift({
      ts: new Date().toISOString(),
      product: meta.product,
      platform: meta.platform,
      price: meta.price,
      page: pagePath,
      url: meta.url
    });
    if (stats.recent.length > 250) {
      stats.recent = stats.recent.slice(0, 250);
    }
    writeStats(stats);

    if (typeof window.gtag === "function") {
      try {
        window.gtag("event", "begin_checkout", {
          event_category: "ecommerce",
          event_label: meta.label || (meta.product + " via " + meta.platform),
          product_id: meta.product,
          platform: meta.platform,
          value: meta.price,
          currency: "USD",
          checkout_url: meta.url
        });
      } catch (e) {
        // Ignore gtag transport errors
      }
    }
  }

  // 6. Bind Config Values to DOM Elements
  function applySiteConfig() {
    var links = document.querySelectorAll("a[data-product][data-platform]");
    for (var i = 0; i < links.length; i++) {
      var el = links[i];
      var pKey = el.getAttribute("data-product");
      var plat = el.getAttribute("data-platform");
      var resolved = resolveCheckoutUrl(pKey, plat);
      if (resolved) el.setAttribute("href", resolved);
    }

    var contactEmail = cfg.ownerContactEmail || "support@getapexlocal.com";
    var emailNodes = document.querySelectorAll("[data-contact-email]");
    for (var j = 0; j < emailNodes.length; j++) {
      var node = emailNodes[j];
      node.textContent = contactEmail;
      if (node.tagName === "A") {
        node.setAttribute("href", "mailto:" + contactEmail);
      }
    }
  }

  // 7. Escape helper for safe HTML rendering in stats drawer
  function esc(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  // 8. Owner Click-Proof Stats Admin Drawer (?clickstats=1 or Ctrl+Shift+A)
  function exportStatsCsv() {
    var stats = readStats();
    var lines = ["timestamp_utc,product,platform,price_usd,source_page,checkout_url"];
    for (var i = 0; i < stats.recent.length; i++) {
      var r = stats.recent[i];
      lines.push([
        '"' + String(r.ts || "").replace(/"/g, '""') + '"',
        '"' + String(r.product || "").replace(/"/g, '""') + '"',
        '"' + String(r.platform || "").replace(/"/g, '""') + '"',
        Number(r.price || 0),
        '"' + String(r.page || "").replace(/"/g, '""') + '"',
        '"' + String(r.url || "").replace(/"/g, '""') + '"'
      ].join(","));
    }
    var blob = new Blob([lines.join("\n")], { type: "text/csv;charset=utf-8;" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "getapexlocal-click-proof.csv";
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
  }

  function closeStatsModal() {
    var modal = document.getElementById("getapexlocal-clickstats-modal");
    if (modal) modal.remove();
  }

  function openStatsModal() {
    closeStatsModal();
    var stats = readStats();

    var overlay = document.createElement("div");
    overlay.id = "getapexlocal-clickstats-modal";
    overlay.style.cssText = [
      "position:fixed", "inset:0", "z-index:2147483647",
      "background:rgba(5,4,10,0.88)", "backdrop-filter:blur(8px)",
      "display:flex", "align-items:center", "justify-content:center",
      "padding:16px", "font-family:'Segoe UI',system-ui,sans-serif", "color:#f4f4f8"
    ].join(";");

    var productRows = "";
    var allKeys = ["bundle", "cutflow", "clipbounty", "palletprofit", "showbuilder", "datascrubber", "agencypixel", "affiliate", "storefront"];
    for (var k = 0; k < allKeys.length; k++) {
      var key = allKeys[k];
      var count = stats.byProduct[key] || 0;
      var pInfo = cfg.products && cfg.products[key];
      var pName = pInfo ? pInfo.name : (key === "affiliate" ? "Affiliate Portal" : "Storefront Link");
      var pPrice = pInfo ? ("$" + pInfo.price) : "—";
      productRows += '<tr>' +
        '<td style="padding:8px 10px;border-bottom:1px solid #271e3d;font-weight:700;color:#fff;">' + esc(pName) + '</td>' +
        '<td style="padding:8px 10px;border-bottom:1px solid #271e3d;color:#00f0ff;font-family:monospace;">' + esc(pPrice) + '</td>' +
        '<td style="padding:8px 10px;border-bottom:1px solid #271e3d;text-align:right;font-weight:800;color:#00ff88;">' + count + '</td>' +
        '</tr>';
    }

    var pageRows = "";
    var pageKeys = Object.keys(stats.byPage || {}).sort(function (a, b) {
      return (stats.byPage[b] || 0) - (stats.byPage[a] || 0);
    }).slice(0, 6);
    for (var p = 0; p < pageKeys.length; p++) {
      var pg = pageKeys[p];
      pageRows += '<div style="display:flex;justify-content:space-between;padding:5px 0;border-bottom:1px solid #1e1633;font-size:12px;">' +
        '<span style="color:#cbd5e1;font-family:monospace;">' + esc(pg) + '</span>' +
        '<strong style="color:#00f0ff;">' + (stats.byPage[pg] || 0) + '</strong></div>';
    }
    if (!pageRows) {
      pageRows = '<div style="color:#9590a8;font-size:12px;">No checkout clicks recorded in this browser yet. Click any Buy button to test live tracking.</div>';
    }

    var recentRows = "";
    var recList = stats.recent.slice(0, 10);
    for (var r = 0; r < recList.length; r++) {
      var item = recList[r];
      recentRows += '<tr>' +
        '<td style="padding:6px 8px;border-bottom:1px solid #1e1633;font-family:monospace;font-size:11px;color:#9590a8;">' + esc(String(item.ts || "").replace("T", " ").slice(0, 19)) + '</td>' +
        '<td style="padding:6px 8px;border-bottom:1px solid #1e1633;font-size:12px;color:#fff;font-weight:700;">' + esc(item.product) + '</td>' +
        '<td style="padding:6px 8px;border-bottom:1px solid #1e1633;font-size:12px;color:#00f0ff;text-transform:uppercase;">' + esc(item.platform) + '</td>' +
        '<td style="padding:6px 8px;border-bottom:1px solid #1e1633;font-size:12px;color:#ffb800;">$' + esc(item.price) + '</td>' +
        '<td style="padding:6px 8px;border-bottom:1px solid #1e1633;font-family:monospace;font-size:11px;color:#cbd5e1;">' + esc(item.page) + '</td>' +
        '</tr>';
    }
    if (!recentRows) {
      recentRows = '<tr><td colspan="5" style="padding:12px;text-align:center;color:#9590a8;font-size:12px;">No click events logged yet.</td></tr>';
    }

    overlay.innerHTML =
      '<div style="max-width:860px;width:100%;max-height:90vh;overflow-y:auto;background:#120e1e;border:2px solid #00f0ff;border-radius:14px;padding:24px;box-shadow:0 0 40px rgba(0,240,255,0.28);">' +
        '<div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:18px;padding-bottom:14px;border-bottom:1px solid #271e3d;">' +
          '<div>' +
            '<div style="font-size:11px;font-family:monospace;color:#00f0ff;font-weight:800;letter-spacing:1px;">GETAPEXLOCAL.COM • BUYER DUE-DILIGENCE TELEMETRY</div>' +
            '<h2 style="margin:4px 0 0;font-size:20px;font-weight:900;color:#fff;">Outbound Checkout Click-Proof Tracker</h2>' +
          '</div>' +
          '<button id="gal-close-stats" type="button" style="background:#1e1633;color:#fff;border:1px solid #3c2f5e;padding:7px 14px;border-radius:6px;cursor:pointer;font-weight:800;">✕ Close</button>' +
        '</div>' +

        '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin-bottom:20px;">' +
          '<div style="background:#07050d;border:1px solid #271e3d;border-radius:10px;padding:14px;">' +
            '<div style="font-size:11px;color:#9590a8;text-transform:uppercase;">Total Checkout Clicks</div>' +
            '<div style="font-size:28px;font-weight:900;color:#00ff88;margin-top:4px;">' + stats.totalClicks + '</div>' +
          '</div>' +
          '<div style="background:#07050d;border:1px solid #271e3d;border-radius:10px;padding:14px;">' +
            '<div style="font-size:11px;color:#9590a8;text-transform:uppercase;">Click Intent Pipeline</div>' +
            '<div style="font-size:28px;font-weight:900;color:#ffb800;margin-top:4px;">$' + stats.estimatedValue.toLocaleString() + '</div>' +
          '</div>' +
          '<div style="background:#07050d;border:1px solid #271e3d;border-radius:10px;padding:14px;">' +
            '<div style="font-size:11px;color:#9590a8;text-transform:uppercase;">By Platform</div>' +
            '<div style="font-size:13px;font-weight:800;color:#cbd5e1;margin-top:8px;">Gumroad: <span style="color:#00f0ff;">' + (stats.byPlatform.gumroad || 0) + '</span> &bull; Whop: <span style="color:#ff2a8d;">' + (stats.byPlatform.whop || 0) + '</span> &bull; Payhip: <span style="color:#00ff88;">' + (stats.byPlatform.payhip || 0) + '</span></div>' +
          '</div>' +
        '</div>' +

        '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px;margin-bottom:20px;">' +
          '<div style="background:#07050d;border:1px solid #271e3d;border-radius:10px;padding:14px;">' +
            '<div style="font-size:12px;font-weight:800;color:#00f0ff;margin-bottom:8px;text-transform:uppercase;">Clicks Per Utility / Bundle</div>' +
            '<table style="width:100%;border-collapse:collapse;font-size:13px;">' + productRows + '</table>' +
          '</div>' +
          '<div style="background:#07050d;border:1px solid #271e3d;border-radius:10px;padding:14px;">' +
            '<div style="font-size:12px;font-weight:800;color:#ff2a8d;margin-bottom:8px;text-transform:uppercase;">Top Converting Pages + Config Status</div>' +
            pageRows +
            '<div style="margin-top:14px;padding-top:10px;border-top:1px solid #271e3d;font-size:11px;color:#9590a8;line-height:1.5;">' +
              '<strong>Config File:</strong> <code>/site-config.js</code><br>' +
              '<strong>GA4 ID:</strong> <code>' + esc(cfg.ga4MeasurementId || "disabled") + '</code> | <strong>AdSense:</strong> <code>' + esc(cfg.adsensePublisherId || "off") + '</code><br>' +
              '<strong>Contact:</strong> <code>' + esc(cfg.ownerContactEmail || "support@getapexlocal.com") + '</code>' +
            '</div>' +
          '</div>' +
        '</div>' +

        '<div style="background:#07050d;border:1px solid #271e3d;border-radius:10px;padding:14px;margin-bottom:18px;overflow-x:auto;">' +
          '<div style="font-size:12px;font-weight:800;color:#fff;margin-bottom:8px;text-transform:uppercase;">Recent Outbound Checkout Events (Browser Local Log)</div>' +
          '<table style="width:100%;border-collapse:collapse;">' +
            '<thead><tr style="text-align:left;font-size:11px;color:#9590a8;border-bottom:1px solid #271e3d;"><th style="padding:6px 8px;">UTC Timestamp</th><th style="padding:6px 8px;">Product</th><th style="padding:6px 8px;">Platform</th><th style="padding:6px 8px;">Price</th><th style="padding:6px 8px;">Source Page</th></tr></thead>' +
            '<tbody>' + recentRows + '</tbody>' +
          '</table>' +
        '</div>' +

        '<div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;">' +
          '<div style="font-size:11px;color:#9590a8;">Tip: Open anytime with <code>?clickstats=1</code> or <code>Ctrl+Shift+A</code>. Global GA4 <code>begin_checkout</code> fires simultaneously.</div>' +
          '<div style="display:flex;gap:10px;">' +
            '<button id="gal-export-csv" type="button" style="background:linear-gradient(90deg,#ff2a8d,#ff5e00);color:#fff;border:none;padding:9px 16px;border-radius:6px;font-weight:800;cursor:pointer;font-size:12px;">Export Click-Proof CSV</button>' +
            '<button id="gal-reset-stats" type="button" style="background:#1e1633;color:#fca5a5;border:1px solid #7f1d1d;padding:9px 14px;border-radius:6px;font-weight:700;cursor:pointer;font-size:12px;">Reset Local Log</button>' +
          '</div>' +
        '</div>' +
      '</div>';

    document.body.appendChild(overlay);
    document.getElementById("gal-close-stats").addEventListener("click", closeStatsModal);
    document.getElementById("gal-export-csv").addEventListener("click", exportStatsCsv);
    document.getElementById("gal-reset-stats").addEventListener("click", function () {
      try { window.localStorage.removeItem(STORAGE_KEY); } catch (e) {}
      openStatsModal();
    });
    overlay.addEventListener("click", function (e) {
      if (e.target === overlay) closeStatsModal();
    });
  }

  // Expose small API for testing / owner use
  window.GetApexLocalStats = {
    open: openStatsModal,
    close: closeStatsModal,
    getStats: readStats,
    exportCsv: exportStatsCsv,
    resolveUrl: resolveCheckoutUrl
  };

  // 9. Document-level Outbound Checkout Click Listener
  document.addEventListener("click", function (evt) {
    var target = evt.target;
    while (target && target.tagName !== "A") {
      target = target.parentElement;
    }
    if (!target) return;

    var hasData = target.hasAttribute("data-product") && target.hasAttribute("data-platform");
    var href = (target.getAttribute("href") || "").toLowerCase();
    var isCheckoutDomain = (
      href.indexOf("gumroad.com") !== -1 ||
      href.indexOf("payhip.com") !== -1 ||
      href.indexOf("whop.com") !== -1
    );

    if (hasData || isCheckoutDomain) {
      recordCheckoutClick(inferClickMeta(target));
    }
  }, true);

  // 10. Keyboard Shortcut (Ctrl+Shift+A) & Query Param Trigger (?clickstats=1 / #clickstats)
  document.addEventListener("keydown", function (evt) {
    if (evt.ctrlKey && evt.shiftKey && (evt.key === "A" || evt.key === "a")) {
      evt.preventDefault();
      openStatsModal();
    }
  });

  function init() {
    applySiteConfig();
    var search = window.location.search || "";
    var hash = window.location.hash || "";
    if (search.indexOf("clickstats=1") !== -1 || hash === "#clickstats") {
      openStatsModal();
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
