/**
 * ============================================================================
 *  GETAPEXLOCAL.COM — SINGLE SOURCE OF TRUTH: PRICING, CHECKOUTS & ANALYTICS
 * ============================================================================
 *  All prices verified against live Gumroad checkout pages (Nov 27, 2026):
 *    CutFlow Pro ($49) + ClipBounty Studio ($49) + PalletProfit Pro ($39) +
 *    ShowBuilder Pro ($49) + DataScrubber Pro ($39) + AgencyPixel Hunter ($59)
 *    = $284 individual total | Complete 6-Tool Toolkit = $179 (Save $105)
 *
 *  To run the $149 Complete Toolkit experiment:
 *    1. Update https://apexlocallabs.gumroad.com/l/apex-pro-bundle?wanted=true to $149
 *    2. Change products.bundle.price below from 179 to 149
 *    3. Run `python scripts/sync_pricing.py` to update all static HTML & JSON-LD
 * ============================================================================
 */
window.GETAPEXLOCAL_CONFIG = {
  brandName: "GetApexLocal",
  domainName: "GetApexLocal.com",
  siteUrl: "https://getapexlocal.com",
  ownerContactEmail: "support@getapexlocal.com",

  gumroadBaseUrl: "https://apexlocallabs.gumroad.com",
  affiliateUrl: "https://apexlocallabs.gumroad.com/affiliates",

  // Analytics (single-loader GA4 — no duplicate tags)
  ga4MeasurementId: "G-WQDDD9FCFY",
  adsensePublisherId: "",

  // Unified Refund & License Policy
  refundPolicyDays: 30,
  refundPolicyShort: "30-day technical compatibility refund policy",

  // Pricing totals (single source of truth)
  individualTotal: 284,

  extensions: {
    "pallet-max-bid": {
      id: "cjcmaccbglfahanbilpjijinimemhcfb",
      name: "Pallet Max-Bid Calculator",
      storeTitle: "Pallet Max-Bid Calculator by Apex Local Labs",
      version: "1.0.0",
      chromeWebStoreUrl: "https://chromewebstore.google.com/detail/pallet-max-bid-calculator/cjcmaccbglfahanbilpjijinimemhcfb"
    }
  },

  products: {
    bundle: {
      id: "bundle",
      gumroadId: "nvaeer",
      name: "Complete 6-Product Windows Toolkit",
      shortName: "All-6 Toolkit",
      version: "2026 Suite",
      price: 179,
      savings: 105,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/apex-pro-bundle?wanted=true",
      pageUrl: "/#toolkit",
      audience: "all"
    },
    cutflow: {
      id: "cutflow",
      gumroadId: "txxkel",
      name: "CutFlow Pro",
      version: "v1.0",
      price: 49,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/cutflow-pro?wanted=true",
      pageUrl: "/cutflow-pro",
      audience: "video",
      networkMode: "100% Offline"
    },
    clipbounty: {
      id: "clipbounty",
      gumroadId: "mvotk",
      name: "ClipBounty Studio",
      version: "v1.0",
      price: 49,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/clipbounty-studio?wanted=true",
      pageUrl: "/clipbounty-studio",
      audience: "video",
      networkMode: "Offline Core (Optional BYO AI API)"
    },
    palletprofit: {
      id: "palletprofit",
      gumroadId: "qmmcoba",
      name: "PalletProfit Pro",
      version: "v1.1.1",
      price: 39,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/palletprofit-pro?wanted=true",
      pageUrl: "/palletprofit-pro",
      audience: "reselling",
      networkMode: "Offline Core (Optional Sheet URL Fetch)"
    },
    showbuilder: {
      id: "showbuilder",
      gumroadId: "qlony",
      name: "ShowBuilder Pro",
      version: "v1.0",
      price: 49,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/showbuilder-pro?wanted=true",
      pageUrl: "/showbuilder-pro",
      audience: "reselling",
      networkMode: "Offline Core (Local UPC/ASIN Catalog)"
    },
    datascrubber: {
      id: "datascrubber",
      gumroadId: "usbok",
      name: "DataScrubber Pro",
      version: "v1.0",
      price: 39,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/datascrubber-pro?wanted=true",
      pageUrl: "/datascrubber-pro",
      audience: "data-agency",
      networkMode: "100% Offline"
    },
    agencypixel: {
      id: "agencypixel",
      gumroadId: "lukbvy",
      name: "AgencyPixel Hunter Pro",
      version: "v2.4.0",
      price: 59,
      gumroadUrl: "https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro?wanted=true",
      pageUrl: "/agencypixel-hunter",
      audience: "data-agency",
      networkMode: "Local App — Internet Required to Scan URLs"
    }
  }
};

(function () {
  "use strict";
  var cfg = window.GETAPEXLOCAL_CONFIG || {};

  function getGaMeasurementId() {
    return typeof cfg.ga4MeasurementId === "string" ? cfg.ga4MeasurementId.trim() : "";
  }

  // Respect standard Google opt-out flag and GA4 Consent Mode denied state
  function isAnalyticsAllowed() {
    var gaId = getGaMeasurementId();
    if (!gaId) return false;
    if (window["ga-disable-" + gaId] === true) return false;
    var dl = window.dataLayer;
    if (Array.isArray(dl)) {
      var analyticsStorage = null;
      for (var i = 0; i < dl.length; i++) {
        var entry = dl[i];
        if (!entry || entry[0] !== "consent") continue;
        var mode = entry[1];
        var params = entry[2];
        if ((mode === "default" || mode === "update") && params && typeof params.analytics_storage === "string") {
          analyticsStorage = params.analytics_storage.toLowerCase();
        }
      }
      if (analyticsStorage === "denied") return false;
    }
    return true;
  }

  // Build GA4 recommended ecommerce payload for a configured product
  function buildEcommercePayload(productKey) {
    var prod = cfg.products && productKey ? cfg.products[productKey] : null;
    if (!prod || typeof prod.price !== "number") return null;
    return {
      currency: "USD",
      value: prod.price,
      items: [
        {
          item_id: prod.gumroadId || prod.id,
          item_name: prod.name,
          price: prod.price,
          quantity: 1
        }
      ]
    };
  }

  // 1. Single-load GA4 (prevents duplicate page_view firing)
  function initGA4() {
    if (window.__apexGa4Initialized) return;
    var gaId = getGaMeasurementId();
    if (!gaId || !isAnalyticsAllowed()) return;
    window.__apexGa4Initialized = true;

    window.dataLayer = window.dataLayer || [];
    if (typeof window.gtag !== "function") {
      window.gtag = function () { window.dataLayer.push(arguments); };
    }
    if (!document.querySelector('script[src*="googletagmanager.com/gtag/js"]')) {
      var s = document.createElement("script");
      s.async = true;
      s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(gaId);
      document.head.appendChild(s);
    }
    try {
      window.gtag("js", new Date());
      window.gtag("config", gaId, { send_page_view: true, anonymize_ip: true });
    } catch (e) {
      // Never let analytics initialization errors break page functionality
    }
  }

  function sendEvent(eventName, params) {
    if (!isAnalyticsAllowed()) return;
    if (typeof window.gtag !== "function") return;
    try {
      window.gtag("event", eventName, params || {});
    } catch (e) {
      // Never interfere with UI, calculators, or checkout navigation
    }
  }

  // Debounced tool-usage tracking
  var toolFired = {};
  function trackToolUse(toolName, extra) {
    if (!toolName || toolFired[toolName]) return;
    toolFired[toolName] = true;
    sendEvent("free_tool_use", Object.assign({
      event_category: "engagement",
      tool_name: toolName,
      page_path: window.location.pathname
    }, extra || {}));
  }

  function trackDemoPlay(productId, demoType) {
    sendEvent("product_demo_play", {
      event_category: "engagement",
      product_id: productId || "suite",
      demo_type: demoType || "video",
      page_path: window.location.pathname
    });
  }

  function trackSupportRequest(channel, topic) {
    sendEvent("support_request_submit", {
      event_category: "support",
      support_channel: channel || "email",
      support_topic: topic || "general",
      page_path: window.location.pathname
    });
  }

  window.ApexAnalytics = {
    trackToolUse: trackToolUse,
    trackDemoPlay: trackDemoPlay,
    trackSupportRequest: trackSupportRequest,
    sendEvent: sendEvent,
    buildEcommercePayload: buildEcommercePayload,
    isAnalyticsAllowed: isAnalyticsAllowed
  };

  function inferProductMeta(anchor) {
    var href = anchor.getAttribute("href") || anchor.href || "";
    var lower = href.toLowerCase();
    var key = anchor.getAttribute("data-product") || "";
    if (!key) {
      if (lower.indexOf("affiliates") !== -1) key = "affiliate";
      else if (lower.indexOf("cutflow") !== -1) key = "cutflow";
      else if (lower.indexOf("clipbounty") !== -1) key = "clipbounty";
      else if (lower.indexOf("palletprofit") !== -1) key = "palletprofit";
      else if (lower.indexOf("showbuilder") !== -1) key = "showbuilder";
      else if (lower.indexOf("datascrubber") !== -1) key = "datascrubber";
      else if (lower.indexOf("agencypixel") !== -1) key = "agencypixel";
      else if (lower.indexOf("bundle") !== -1) key = "bundle";
      else key = "storefront";
    }
    var prod = cfg.products && cfg.products[key];
    return {
      productKey: key,
      name: prod ? prod.name : key,
      price: prod ? prod.price : 0,
      url: anchor.href || href,
      label: (anchor.textContent || "").trim().replace(/\s+/g, " ").slice(0, 90)
    };
  }

  function bindConfigAndTracking() {
    if (window.__apexTrackingBound) return;
    window.__apexTrackingBound = true;

    // Sync data-product checkout links from single source of truth
    var productLinks = document.querySelectorAll("a[data-product]");
    for (var i = 0; i < productLinks.length; i++) {
      var el = productLinks[i];
      var pKey = el.getAttribute("data-product");
      if (pKey === "affiliate" && cfg.affiliateUrl) {
        el.setAttribute("href", cfg.affiliateUrl);
      } else if (cfg.products && cfg.products[pKey] && cfg.products[pKey].gumroadUrl) {
        el.setAttribute("href", cfg.products[pKey].gumroadUrl);
      }
    }

    // Sync Chrome Web Store extension links from single source of truth
    var extLinks = document.querySelectorAll("a[data-extension]");
    for (var eIdx = 0; eIdx < extLinks.length; eIdx++) {
      var extEl = extLinks[eIdx];
      var extKey = extEl.getAttribute("data-extension");
      if (cfg.extensions && cfg.extensions[extKey] && cfg.extensions[extKey].chromeWebStoreUrl) {
        extEl.setAttribute("href", cfg.extensions[extKey].chromeWebStoreUrl);
      }
    }

    // Sync contact email nodes
    var email = cfg.ownerContactEmail || "support@getapexlocal.com";
    var emailNodes = document.querySelectorAll("[data-contact-email]");
    for (var j = 0; j < emailNodes.length; j++) {
      emailNodes[j].textContent = email;
      if (emailNodes[j].tagName === "A") {
        emailNodes[j].setAttribute("href", "mailto:" + email);
      }
    }

    // Auto-fire GA4 recommended view_item (and legacy view_product_page) once per product page view
    var path = (window.location.pathname || "/").replace(/\.html$/, "").replace(/\/$/, "");
    var pathMap = {
      "/cutflow-pro": "cutflow",
      "/clipbounty-studio": "clipbounty",
      "/palletprofit-pro": "palletprofit",
      "/showbuilder-pro": "showbuilder",
      "/datascrubber-pro": "datascrubber",
      "/agencypixel-hunter": "agencypixel"
    };
    window.__apexViewItemFired = window.__apexViewItemFired || {};
    var matchedProductKey = pathMap[path];
    if (matchedProductKey && cfg.products && cfg.products[matchedProductKey] && !window.__apexViewItemFired[path]) {
      window.__apexViewItemFired[path] = true;
      var vp = cfg.products[matchedProductKey];
      var viewItemPayload = buildEcommercePayload(matchedProductKey);
      if (viewItemPayload) {
        sendEvent("view_item", viewItemPayload);
      }
      sendEvent("view_product_page", {
        event_category: "product",
        product_id: vp.id,
        product_name: vp.name,
        price: vp.price,
        currency: "USD"
      });
    }

    // Track demo video plays once per video
    var videos = document.querySelectorAll("video");
    for (var v = 0; v < videos.length; v++) {
      (function (vid) {
        var played = false;
        vid.addEventListener("play", function () {
          if (played) return;
          played = true;
          trackDemoPlay(vid.getAttribute("data-product") || pathMap[path] || "suite", "video");
        });
      })(videos[v]);
    }

    // Delegated click listener for outbound checkout, affiliate, and support actions
    // NOTE: Checkout button clicks emit begin_checkout (and outbound intent events),
    // NEVER fabricated add_to_cart or completed purchase events.
    document.addEventListener("click", function (ev) {
      var a = ev.target && ev.target.closest ? ev.target.closest("a") : null;
      if (!a) return;
      var href = a.getAttribute("href") || "";
      if (href.indexOf("mailto:") === 0) {
        trackSupportRequest("mailto", a.getAttribute("data-support-topic") || "direct_email");
        return;
      }
      var extAttr = a.getAttribute("data-extension");
      if (extAttr || href.indexOf("chromewebstore.google.com") !== -1) {
        var extMeta = cfg.extensions && extAttr ? cfg.extensions[extAttr] : null;
        sendEvent("chrome_extension_click", {
          event_category: "engagement",
          extension_key: extAttr || "pallet-max-bid",
          extension_id: extMeta ? extMeta.id : "cjcmaccbglfahanbilpjijinimemhcfb",
          extension_name: extMeta ? extMeta.name : "Pallet Max-Bid Calculator",
          link_label: (a.textContent || "").trim().replace(/\s+/g, " ").slice(0, 90),
          destination_url: a.href || href,
          source_page: window.location.pathname
        });
        return;
      }
      if (href.indexOf("gumroad.com") === -1) return;
      var meta = inferProductMeta(a);
      if (meta.productKey === "affiliate") {
        sendEvent("affiliate_referral_click", {
          event_category: "partner",
          link_label: meta.label,
          destination_url: meta.url,
          source_page: window.location.pathname
        });
      } else if (meta.productKey === "bundle") {
        var bundlePayload = buildEcommercePayload("bundle");
        if (bundlePayload) {
          sendEvent("begin_checkout", bundlePayload);
        }
        sendEvent("bundle_button_click", {
          event_category: "checkout_intent",
          product_id: "bundle",
          listed_price: meta.price,
          currency: "USD",
          link_label: meta.label,
          destination_url: meta.url,
          source_page: window.location.pathname
        });
      } else {
        var checkoutPayload = buildEcommercePayload(meta.productKey);
        if (checkoutPayload) {
          sendEvent("begin_checkout", checkoutPayload);
        }
        sendEvent("purchase_button_click", {
          event_category: "checkout_intent",
          product_id: meta.productKey,
          product_name: meta.name,
          listed_price: meta.price,
          currency: "USD",
          link_label: meta.label,
          destination_url: meta.url,
          source_page: window.location.pathname
        });
      }
    });
  }

  // Global accessible mobile navigation toggle
  window.toggleMobileNav = function (btn) {
    var header = btn.closest ? btn.closest("header") : btn.parentElement;
    var nav = header ? header.querySelector(".u-nav-links, .nav-links") : null;
    if (!nav) return;
    var isOpen = nav.classList.toggle("open");
    btn.setAttribute("aria-expanded", isOpen ? "true" : "false");
  };

  // Global accessible UI Screenshot Lightbox
  var lightboxReturnFocusEl = null;

  function getLightboxFocusable(modal) {
    if (!modal) return [];
    var nodes = modal.querySelectorAll('button:not([disabled]), a[href], [tabindex]:not([tabindex="-1"])');
    var visible = [];
    for (var i = 0; i < nodes.length; i++) {
      var el = nodes[i];
      if (el.style && el.style.display === "none") continue;
      if (el.offsetParent !== null || el.getClientRects().length > 0) {
        visible.push(el);
      }
    }
    return visible;
  }

  window.openUiLightbox = function (src, title, subtitle, caption, buyUrl, buyLabel) {
    if (document.activeElement && document.activeElement !== document.body) {
      lightboxReturnFocusEl = document.activeElement;
    }
    var modal = document.getElementById("apex-ui-lightbox");
    if (!modal) {
      modal = document.createElement("div");
      modal.id = "apex-ui-lightbox";
      modal.className = "u-lightbox";
      modal.setAttribute("role", "dialog");
      modal.setAttribute("aria-modal", "true");
      modal.setAttribute("aria-labelledby", "apex-lb-title");
      modal.setAttribute("aria-describedby", "apex-lb-cap");
      modal.setAttribute("aria-hidden", "true");
      modal.setAttribute("tabindex", "-1");
      modal.innerHTML =
        '<div class="u-lightbox-dialog">' +
          '<div class="u-lightbox-head">' +
            '<div><strong id="apex-lb-title"></strong> <span id="apex-lb-sub" class="u-badge-subtle"></span></div>' +
            '<button type="button" class="u-lightbox-close" aria-label="Close screenshot preview" onclick="closeUiLightbox()">&times;</button>' +
          '</div>' +
          '<div class="u-lightbox-body"><img id="apex-lb-img" src="" alt=""></div>' +
          '<div class="u-lightbox-foot">' +
            '<p id="apex-lb-cap"></p>' +
            '<a id="apex-lb-buy" class="u-btn u-btn-primary u-btn-sm" href="#toolkit" target="_blank" rel="noopener">View on Gumroad</a>' +
          '</div>' +
        '</div>';
      modal.addEventListener("click", function (e) {
        if (e.target === modal) window.closeUiLightbox();
      });
      document.body.appendChild(modal);
    }
    var img = document.getElementById("apex-lb-img");
    img.src = src;
    img.alt = (title || "GetApexLocal") + " desktop interface screenshot";
    document.getElementById("apex-lb-title").textContent = title || "Software Interface";
    document.getElementById("apex-lb-sub").textContent = subtitle || "";
    document.getElementById("apex-lb-cap").textContent = caption || "";
    var buyBtn = document.getElementById("apex-lb-buy");
    if (buyUrl) {
      buyBtn.href = buyUrl;
      buyBtn.textContent = buyLabel || "View on Gumroad";
      buyBtn.style.display = "inline-flex";
    } else {
      buyBtn.removeAttribute("href");
      buyBtn.style.display = "none";
    }
    modal.classList.add("open");
    modal.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
    var closeBtn = modal.querySelector(".u-lightbox-close");
    if (closeBtn && typeof closeBtn.focus === "function") {
      closeBtn.focus();
    } else if (typeof modal.focus === "function") {
      modal.focus();
    }
    trackDemoPlay((title || "").toLowerCase().split(" ")[0], "screenshot_lightbox");
  };

  window.closeUiLightbox = function () {
    var modal = document.getElementById("apex-ui-lightbox");
    var wasOpen = Boolean(modal && modal.classList.contains("open"));
    if (modal) {
      modal.classList.remove("open");
      modal.setAttribute("aria-hidden", "true");
    }
    document.body.style.overflow = "";
    if (wasOpen && lightboxReturnFocusEl && typeof lightboxReturnFocusEl.focus === "function") {
      try {
        lightboxReturnFocusEl.focus();
      } catch (e) {
        // Ignore if trigger node was detached
      }
    }
    lightboxReturnFocusEl = null;
  };

  document.addEventListener("keydown", function (e) {
    var modal = document.getElementById("apex-ui-lightbox");
    var isLightboxOpen = Boolean(modal && modal.classList.contains("open"));
    if (e.key === "Tab" && isLightboxOpen) {
      var focusable = getLightboxFocusable(modal);
      if (focusable.length === 0) {
        e.preventDefault();
        modal.focus();
        return;
      }
      var first = focusable[0];
      var last = focusable[focusable.length - 1];
      if (e.shiftKey) {
        if (document.activeElement === first || !modal.contains(document.activeElement)) {
          e.preventDefault();
          last.focus();
        }
      } else {
        if (document.activeElement === last || !modal.contains(document.activeElement)) {
          e.preventDefault();
          first.focus();
        }
      }
      return;
    }
    if (e.key === "Escape") {
      window.closeUiLightbox();
      var openNavs = document.querySelectorAll(".u-nav-links.open, .nav-links.open");
      for (var i = 0; i < openNavs.length; i++) {
        openNavs[i].classList.remove("open");
      }
      var btns = document.querySelectorAll('[aria-expanded="true"]');
      for (var j = 0; j < btns.length; j++) {
        btns[j].setAttribute("aria-expanded", "false");
      }
    }
  });

  initGA4();
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bindConfigAndTracking);
  } else {
    bindConfigAndTracking();
  }
  if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost" || location.hostname === "127.0.0.1")) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("/sw.js").catch(function () {});
    });
  }
})();
