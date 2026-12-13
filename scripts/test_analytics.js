"use strict";
const assert = require("assert");
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const SITE_CONFIG_PATH = path.resolve(__dirname, "..", "docs", "site-config.js");
const SITE_CONFIG_SRC = fs.readFileSync(SITE_CONFIG_PATH, "utf8");

let passed = 0;
function test(name, fn) {
  fn();
  passed++;
  console.log("  PASS:", name);
}

/**
 * Create a lightweight browser-like sandbox that runs the real docs/site-config.js
 * and captures script injections, dataLayer/gtag calls, and DOM click behavior.
 */
function createSandbox(options) {
  const opts = options || {};
  const pathname = opts.pathname || "/cutflow-pro";
  const headChildren = [];
  const docListeners = {};
  const anchors = opts.anchors || [
    {
      tagName: "A",
      attrs: {
        "data-product": "cutflow",
        href: "https://apexlocallabs.gumroad.com/l/cutflow-pro",
        target: "_blank",
        rel: "noopener"
      },
      href: "https://apexlocallabs.gumroad.com/l/cutflow-pro",
      textContent: "Buy CutFlow Pro — $49 Once →"
    }
  ];

  // Normalize mock anchors with DOM methods
  const normalizedAnchors = anchors.map((a) => {
    const node = {
      tagName: "A",
      attrs: Object.assign({}, a.attrs),
      href: a.href || (a.attrs && a.attrs.href) || "",
      textContent: a.textContent || "",
      getAttribute(k) {
        return Object.prototype.hasOwnProperty.call(this.attrs, k) ? this.attrs[k] : null;
      },
      setAttribute(k, v) {
        this.attrs[k] = String(v);
        if (k === "href") this.href = String(v);
      },
      closest(sel) {
        return sel === "a" ? this : null;
      }
    };
    return node;
  });

  if (opts.preExistingGtagScript) {
    headChildren.push({
      tagName: "SCRIPT",
      src: "https://www.googletagmanager.com/gtag/js?id=G-WQDDD9FCFY"
    });
  }

  const document = {
    readyState: opts.readyState || "complete",
    head: {
      appendChild(el) {
        headChildren.push(el);
        return el;
      }
    },
    body: {
      style: {},
      appendChild() {}
    },
    createElement(tag) {
      return {
        tagName: String(tag).toUpperCase(),
        async: false,
        src: "",
        style: {},
        attrs: {},
        setAttribute(k, v) { this.attrs[k] = String(v); },
        addEventListener() {}
      };
    },
    querySelector(sel) {
      if (sel.indexOf("googletagmanager.com/gtag/js") !== -1) {
        return headChildren.find((c) => c.src && c.src.indexOf("googletagmanager.com/gtag/js") !== -1) || null;
      }
      return null;
    },
    querySelectorAll(sel) {
      if (sel === "a[data-product]") {
        return normalizedAnchors.filter((a) => a.getAttribute("data-product") !== null);
      }
      if (sel === "a[data-extension]") {
        return normalizedAnchors.filter((a) => a.getAttribute("data-extension") !== null);
      }
      return [];
    },
    getElementById() {
      return null;
    },
    addEventListener(type, fn) {
      docListeners[type] = docListeners[type] || [];
      docListeners[type].push(fn);
    }
  };

  const windowObj = {
    location: { pathname: pathname, search: "", hash: "" },
    document: document,
    dataLayer: Array.isArray(opts.initialDataLayer) ? opts.initialDataLayer.slice() : []
  };

  if (opts.gaDisable) {
    windowObj["ga-disable-G-WQDDD9FCFY"] = true;
  }
  if (typeof opts.customGtag === "function") {
    windowObj.gtag = opts.customGtag;
  }

  windowObj.window = windowObj;
  windowObj.self = windowObj;

  const context = vm.createContext(windowObj);
  vm.runInContext(SITE_CONFIG_SRC, context, { filename: "docs/site-config.js" });

  function getEvents() {
    return (windowObj.dataLayer || [])
      .map((entry) => Array.from(entry))
      .filter((arr) => arr[0] === "event")
      .map((arr) => ({ name: arr[1], params: JSON.parse(JSON.stringify(arr[2] || {})) }));
  }

  function clickAnchor(anchorIndex) {
    const anchor = normalizedAnchors[anchorIndex || 0];
    let defaultPrevented = false;
    const ev = {
      target: anchor,
      defaultPrevented: false,
      preventDefault() {
        defaultPrevented = true;
        this.defaultPrevented = true;
      }
    };
    const listeners = docListeners.click || [];
    for (const fn of listeners) {
      fn(ev);
    }
    return { anchor, defaultPrevented };
  }

  function triggerDOMContentLoaded() {
    const listeners = docListeners.DOMContentLoaded || [];
    for (const fn of listeners) {
      fn();
    }
  }

  function rerunScript() {
    vm.runInContext(SITE_CONFIG_SRC, context, { filename: "docs/site-config.js" });
  }

  return {
    window: windowObj,
    document,
    headChildren,
    anchors: normalizedAnchors,
    getEvents,
    clickAnchor,
    triggerDOMContentLoaded,
    rerunScript
  };
}

console.log("=== GetApexLocal First-Party GA4 Ecommerce Analytics Test Suite ===");

test("1. view_item fires on /cutflow-pro with exact GA4 ecommerce parameters", () => {
  const sb = createSandbox({ pathname: "/cutflow-pro" });
  const viewItems = sb.getEvents().filter((e) => e.name === "view_item");
  assert.strictEqual(viewItems.length, 1, "Expected exactly 1 view_item event");
  const p = viewItems[0].params;
  assert.strictEqual(p.currency, "USD");
  assert.strictEqual(p.value, 49);
  assert.ok(Array.isArray(p.items) && p.items.length === 1, "Expected 1 item in items array");
  assert.deepStrictEqual(p.items[0], {
    item_id: "txxkel",
    item_name: "CutFlow Pro",
    price: 49,
    quantity: 1
  });
});

test("2. view_item fires once per genuine page view (no duplicates on re-init or DOMContentLoaded)", () => {
  const sb = createSandbox({ pathname: "/cutflow-pro.html", readyState: "loading" });
  assert.strictEqual(sb.getEvents().filter((e) => e.name === "view_item").length, 0);
  sb.triggerDOMContentLoaded();
  sb.triggerDOMContentLoaded();
  sb.rerunScript();
  const viewItems = sb.getEvents().filter((e) => e.name === "view_item");
  assert.strictEqual(viewItems.length, 1, "Expected exactly 1 view_item even after duplicate triggers");

  // A fresh page load (new window) legitimately fires a fresh view_item
  const sbFresh = createSandbox({ pathname: "/cutflow-pro" });
  assert.strictEqual(sbFresh.getEvents().filter((e) => e.name === "view_item").length, 1);
});

test("3. view_item does NOT fire on non-product pages such as homepage /", () => {
  const sb = createSandbox({ pathname: "/" });
  const viewItems = sb.getEvents().filter((e) => e.name === "view_item");
  assert.strictEqual(viewItems.length, 0);
});

test("4. begin_checkout fires once on CutFlow Pro CTA click with exact item payload", () => {
  const sb = createSandbox({ pathname: "/cutflow-pro" });
  const result = sb.clickAnchor(0);
  assert.strictEqual(result.defaultPrevented, false, "CTA navigation must not be prevented");
  assert.strictEqual(result.anchor.href, "https://apexlocallabs.gumroad.com/l/cutflow-pro?wanted=true");

  const checkouts = sb.getEvents().filter((e) => e.name === "begin_checkout");
  assert.strictEqual(checkouts.length, 1, "Expected exactly 1 begin_checkout event");
  const p = checkouts[0].params;
  assert.strictEqual(p.currency, "USD");
  assert.strictEqual(p.value, 49);
  assert.deepStrictEqual(p.items, [
    {
      item_id: "txxkel",
      item_name: "CutFlow Pro",
      price: 49,
      quantity: 1
    }
  ]);
});

test("5. begin_checkout is NOT duplicated when script re-executes", () => {
  const sb = createSandbox({ pathname: "/cutflow-pro" });
  sb.rerunScript();
  sb.clickAnchor(0);
  const checkouts = sb.getEvents().filter((e) => e.name === "begin_checkout");
  assert.strictEqual(checkouts.length, 1, "Expected 1 begin_checkout without duplicate click listeners");
});

test("6. Bundle CTA emits begin_checkout with bundle item; affiliate link does NOT emit begin_checkout", () => {
  const sb = createSandbox({
    pathname: "/cutflow-pro",
    anchors: [
      {
        attrs: { "data-product": "bundle", href: "https://apexlocallabs.gumroad.com/l/apex-pro-bundle" },
        textContent: "Or Get All 6 Tools ($179)"
      },
      {
        attrs: { "data-product": "affiliate", href: "https://apexlocallabs.gumroad.com/affiliates" },
        textContent: "Affiliates"
      }
    ]
  });
  sb.clickAnchor(0);
  sb.clickAnchor(1);

  const checkouts = sb.getEvents().filter((e) => e.name === "begin_checkout");
  assert.strictEqual(checkouts.length, 1);
  assert.strictEqual(checkouts[0].params.value, 179);
  assert.strictEqual(checkouts[0].params.currency, "USD");
  assert.strictEqual(checkouts[0].params.items[0].item_id, "nvaeer");
  assert.strictEqual(checkouts[0].params.items[0].quantity, 1);

  const affiliates = sb.getEvents().filter((e) => e.name === "affiliate_referral_click");
  assert.strictEqual(affiliates.length, 1);
});

test("7. Navigation works cleanly when analytics/gtag throws an error", () => {
  const sb = createSandbox({
    pathname: "/cutflow-pro",
    customGtag() {
      throw new Error("Simulated blocked analytics transport");
    }
  });
  let threw = false;
  let clickResult = null;
  try {
    clickResult = sb.clickAnchor(0);
  } catch (e) {
    threw = true;
  }
  assert.strictEqual(threw, false, "Analytics failure must never throw during CTA click");
  assert.strictEqual(clickResult.defaultPrevented, false);
  assert.strictEqual(clickResult.anchor.href, "https://apexlocallabs.gumroad.com/l/cutflow-pro?wanted=true");
});

test("8. Denied analytics consent (ga-disable flag & Consent Mode denied) is strictly respected", () => {
  // Case A: Google standard ga-disable flag
  const sbDisabled = createSandbox({ pathname: "/cutflow-pro", gaDisable: true });
  sbDisabled.clickAnchor(0);
  assert.strictEqual(sbDisabled.headChildren.length, 0, "No gtag.js script should load when ga-disable is true");
  assert.strictEqual(sbDisabled.getEvents().length, 0, "No events should fire when ga-disable is true");

  // Case B: GA4 Consent Mode analytics_storage: denied
  const sbDenied = createSandbox({
    pathname: "/cutflow-pro",
    initialDataLayer: [["consent", "default", { analytics_storage: "denied" }]]
  });
  sbDenied.clickAnchor(0);
  assert.strictEqual(sbDenied.headChildren.length, 0, "No gtag.js script should load when consent is denied");
  assert.strictEqual(sbDenied.getEvents().length, 0, "No events should fire when analytics_storage is denied");
});

test("9. Single Google tag loader — zero duplicate gtag.js scripts", () => {
  const sb = createSandbox({ pathname: "/cutflow-pro" });
  sb.rerunScript();
  const gtagScripts = sb.headChildren.filter((s) => s.src && s.src.indexOf("googletagmanager.com/gtag/js") !== -1);
  assert.strictEqual(gtagScripts.length, 1);
  assert.strictEqual(gtagScripts[0].src, "https://www.googletagmanager.com/gtag/js?id=G-WQDDD9FCFY");

  // If a gtag.js tag already exists in <head>, do not inject a second one
  const sbPre = createSandbox({ pathname: "/cutflow-pro", preExistingGtagScript: true });
  const preScripts = sbPre.headChildren.filter((s) => s.src && s.src.indexOf("googletagmanager.com/gtag/js") !== -1);
  assert.strictEqual(preScripts.length, 1);
});

test("10. No add_to_cart event is ever fabricated by first-party site", () => {
  const sb = createSandbox({ pathname: "/cutflow-pro" });
  sb.clickAnchor(0);
  const addToCarts = sb.getEvents().filter((e) => e.name === "add_to_cart");
  assert.strictEqual(addToCarts.length, 0, "First-party site must never fabricate add_to_cart");
});

test("11. No purchase event ever fires without a legitimate Gumroad purchase", () => {
  const sb = createSandbox({ pathname: "/cutflow-pro" });
  sb.clickAnchor(0);
  const purchases = sb.getEvents().filter((e) => e.name === "purchase");
  assert.strictEqual(purchases.length, 0, "First-party site must never fabricate purchase");
});

test("12. GA4 initialization configures G-WQDDD9FCFY with send_page_view: true and anonymize_ip: true once", () => {
  const sb = createSandbox({ pathname: "/cutflow-pro" });
  sb.rerunScript();
  assert.strictEqual(sb.window.__apexGa4Initialized, true);
  assert.strictEqual(sb.window.__apexTrackingBound, true);
  const configs = (sb.window.dataLayer || [])
    .map((entry) => Array.from(entry))
    .filter((arr) => arr[0] === "config");
  assert.strictEqual(configs.length, 1, "Expected exactly 1 gtag config call");
  assert.strictEqual(configs[0][1], "G-WQDDD9FCFY");
  assert.strictEqual(configs[0][2].send_page_view, true);
  assert.strictEqual(configs[0][2].anonymize_ip, true);
});

test("13. Ecommerce value, price, and quantity are strict numeric types on view_item and begin_checkout", () => {
  const sb = createSandbox({ pathname: "/cutflow-pro" });
  sb.clickAnchor(0);
  const viewItem = sb.getEvents().find((e) => e.name === "view_item");
  const checkout = sb.getEvents().find((e) => e.name === "begin_checkout");
  assert.ok(viewItem && checkout, "Expected both view_item and begin_checkout");
  for (const ev of [viewItem, checkout]) {
    assert.strictEqual(typeof ev.params.value, "number");
    assert.strictEqual(typeof ev.params.items[0].price, "number");
    assert.strictEqual(typeof ev.params.items[0].quantity, "number");
    assert.strictEqual(ev.params.value, 49);
    assert.strictEqual(ev.params.items[0].price, 49);
    assert.strictEqual(ev.params.items[0].quantity, 1);
  }
});

test("14. Consent Mode update to analytics_storage: denied halts subsequent events without blocking navigation", () => {
  const sb = createSandbox({ pathname: "/cutflow-pro" });
  assert.strictEqual(sb.getEvents().filter((e) => e.name === "view_item").length, 1);
  sb.window.dataLayer.push(["consent", "update", { analytics_storage: "denied" }]);
  const clickResult = sb.clickAnchor(0);
  assert.strictEqual(clickResult.defaultPrevented, false, "Navigation must still succeed when consent is revoked");
  assert.strictEqual(sb.getEvents().filter((e) => e.name === "begin_checkout").length, 0, "No begin_checkout after consent revoked");
});

test("15. Strict CutFlow Pro vs Bundle separation preserves legacy click events without cross-contamination", () => {
  const sb = createSandbox({
    pathname: "/cutflow-pro",
    anchors: [
      {
        attrs: { "data-product": "cutflow", href: "https://apexlocallabs.gumroad.com/l/cutflow-pro" },
        textContent: "Buy CutFlow Pro — $49 Once →"
      },
      {
        attrs: { "data-product": "bundle", href: "https://apexlocallabs.gumroad.com/l/apex-pro-bundle" },
        textContent: "Or Get All 6 Tools ($179)"
      }
    ]
  });

  sb.clickAnchor(0);
  const afterCutflow = sb.getEvents();
  assert.strictEqual(afterCutflow.filter((e) => e.name === "purchase_button_click").length, 1);
  assert.strictEqual(afterCutflow.filter((e) => e.name === "bundle_button_click").length, 0);

  sb.clickAnchor(1);
  const afterBundle = sb.getEvents();
  const checkouts = afterBundle.filter((e) => e.name === "begin_checkout");
  assert.strictEqual(checkouts.length, 2);
  assert.strictEqual(checkouts[0].params.value, 49);
  assert.strictEqual(checkouts[0].params.items[0].item_id, "txxkel");
  assert.strictEqual(checkouts[1].params.value, 179);
  assert.strictEqual(checkouts[1].params.items[0].item_id, "nvaeer");
  assert.strictEqual(checkouts[1].params.items[0].item_name, "Complete 6-Product Windows Toolkit");
  assert.strictEqual(afterBundle.filter((e) => e.name === "bundle_button_click").length, 1);
  assert.strictEqual(afterBundle.filter((e) => e.name === "purchase_button_click").length, 1);
});

test("16. All six products emit distinct view_item and begin_checkout payloads with verified Gumroad IDs", () => {
  const expectedProducts = [
    { key: "cutflow", path: "/cutflow-pro", gumroadId: "txxkel", name: "CutFlow Pro", price: 49, url: "https://apexlocallabs.gumroad.com/l/cutflow-pro" },
    { key: "clipbounty", path: "/clipbounty-studio", gumroadId: "mvotk", name: "ClipBounty Studio", price: 49, url: "https://apexlocallabs.gumroad.com/l/clipbounty-studio" },
    { key: "palletprofit", path: "/palletprofit-pro", gumroadId: "qmmcoba", name: "PalletProfit Pro", price: 39, url: "https://apexlocallabs.gumroad.com/l/palletprofit-pro" },
    { key: "showbuilder", path: "/showbuilder-pro", gumroadId: "qlony", name: "ShowBuilder Pro", price: 49, url: "https://apexlocallabs.gumroad.com/l/showbuilder-pro" },
    { key: "datascrubber", path: "/datascrubber-pro", gumroadId: "usbok", name: "DataScrubber Pro", price: 39, url: "https://apexlocallabs.gumroad.com/l/datascrubber-pro" },
    { key: "agencypixel", path: "/agencypixel-hunter", gumroadId: "lukbvy", name: "AgencyPixel Hunter Pro", price: 59, url: "https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro" }
  ];

  for (const prod of expectedProducts) {
    const sb = createSandbox({
      pathname: prod.path,
      anchors: [
        {
          attrs: { "data-product": prod.key, href: prod.url },
          textContent: `Buy ${prod.name}`
        }
      ]
    });
    const viewItems = sb.getEvents().filter((e) => e.name === "view_item");
    assert.strictEqual(viewItems.length, 1, `Expected 1 view_item for ${prod.key}`);
    assert.deepStrictEqual(viewItems[0].params, {
      currency: "USD",
      value: prod.price,
      items: [{ item_id: prod.gumroadId, item_name: prod.name, price: prod.price, quantity: 1 }]
    });

    sb.clickAnchor(0);
    const checkouts = sb.getEvents().filter((e) => e.name === "begin_checkout");
    assert.strictEqual(checkouts.length, 1, `Expected 1 begin_checkout for ${prod.key}`);
    assert.deepStrictEqual(checkouts[0].params, {
      currency: "USD",
      value: prod.price,
      items: [{ item_id: prod.gumroadId, item_name: prod.name, price: prod.price, quantity: 1 }]
    });
  }
});

test("17. buildEcommercePayload safely returns null for unknown or incomplete product keys", () => {
  const sb = createSandbox({ pathname: "/" });
  assert.strictEqual(sb.window.ApexAnalytics.buildEcommercePayload("nonexistent"), null);
  assert.strictEqual(sb.window.ApexAnalytics.buildEcommercePayload(""), null);
  assert.strictEqual(sb.window.ApexAnalytics.buildEcommercePayload(null), null);
});

test("18. Chrome Web Store extension links sync href and emit chrome_extension_click without begin_checkout or purchase", () => {
  const expectedUrl = "https://chromewebstore.google.com/detail/pallet-max-bid-calculator/cjcmaccbglfahanbilpjijinimemhcfb";
  const sb = createSandbox({
    pathname: "/tools/pallet-bid-calculator/",
    anchors: [
      {
        attrs: { "data-extension": "pallet-max-bid", href: "https://chromewebstore.google.com/" },
        textContent: "Add to Chrome — Free →"
      }
    ]
  });
  assert.strictEqual(sb.anchors[0].getAttribute("href"), expectedUrl);
  const res = sb.clickAnchor(0);
  assert.strictEqual(res.defaultPrevented, false);
  const events = sb.getEvents();
  const extClicks = events.filter((e) => e.name === "chrome_extension_click");
  assert.strictEqual(extClicks.length, 1);
  assert.strictEqual(extClicks[0].params.extension_id, "cjcmaccbglfahanbilpjijinimemhcfb");
  assert.strictEqual(extClicks[0].params.destination_url, expectedUrl);
  assert.strictEqual(events.filter((e) => e.name === "begin_checkout").length, 0);
  assert.strictEqual(events.filter((e) => e.name === "purchase").length, 0);
});

console.log(`\nALL ${passed} ANALYTICS REGRESSION TESTS PASSED.`);
