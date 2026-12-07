// Cloudflare Pages Advanced Mode Worker for getapexlocal.com
// Handles canonical www -> apex 301, legacy/duplicate route 301s (including /pseo/* -> /compare/*),
// Gumroad vanity shortcuts (302), and explicit security/caching headers.

const PERMANENT_REDIRECTS = {
  "/free-tools": "/free",
  "/free-tools/": "/free",
  "/free-tools.html": "/free",
  "/agencypixel-hunter-pro": "/agencypixel-hunter",
  "/agencypixel-hunter-pro/": "/agencypixel-hunter",
  "/agencypixel-hunter-pro.html": "/agencypixel-hunter",
  "/docs": "/support",
  "/docs/": "/support",
  "/changelog": "/updates",
  "/changelog/": "/updates",
};

const VANITY_REDIRECTS = {
  "/bundle": "https://apexlocallabs.gumroad.com/l/apex-pro-bundle?wanted=true",
  "/cutflow": "https://apexlocallabs.gumroad.com/l/cutflow-pro?wanted=true",
  "/pallet": "https://apexlocallabs.gumroad.com/l/palletprofit-pro?wanted=true",
  "/palletprofit": "https://apexlocallabs.gumroad.com/l/palletprofit-pro?wanted=true",
  "/scrubber": "https://apexlocallabs.gumroad.com/l/datascrubber-pro?wanted=true",
  "/datascrubber": "https://apexlocallabs.gumroad.com/l/datascrubber-pro?wanted=true",
  "/clipbounty": "https://apexlocallabs.gumroad.com/l/clipbounty-studio?wanted=true",
  "/pixel": "https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro?wanted=true",
  "/agencypixel": "https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro?wanted=true",
  "/showbuilder": "https://apexlocallabs.gumroad.com/l/showbuilder-pro?wanted=true",
};

const TEXT_PLAIN_PATHS = new Set([
  "/ads.txt",
  "/robots.txt",
  "/llms.txt",
  "/llms-full.txt",
]);

const INDEXNOW_PATHS = new Set([
  "/4f8b9c2d1e6a3b7c8d9e0f1a2b3c4d5e.txt",
  "/apexlocal2026indexnow.txt",
]);

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const path = url.pathname;
    const normalizedPath = path.length > 1 && path.endsWith("/") ? path.slice(0, -1) : path;

    // 1. Canonical www -> apex 301 redirect (preserves path and query string)
    if (url.hostname === "www.getapexlocal.com") {
      const target = new URL(url.pathname + url.search, "https://getapexlocal.com");
      return Response.redirect(target.toString(), 301);
    }

    // 2. Consolidate legacy /pseo/<slug>(.html)? -> canonical /compare/<slug> (single-hop 301)
    if (path.startsWith("/pseo/")) {
      const slug = path.slice("/pseo/".length).replace(/\.html$/i, "").replace(/\/$/, "");
      const dest = slug ? `/compare/${slug}` : "/compare/";
      const target = new URL(dest + url.search, url.origin);
      return Response.redirect(target.toString(), 301);
    }

    // 3. Permanent canonical & legacy redirects (301)
    const permTarget = PERMANENT_REDIRECTS[path];
    if (permTarget) {
      const target = new URL(permTarget + url.search, url.origin);
      return Response.redirect(target.toString(), 301);
    }

    // 4. Gumroad vanity checkout shortcuts (302)
    const vanityTarget = VANITY_REDIRECTS[normalizedPath];
    if (vanityTarget) {
      return Response.redirect(vanityTarget, 302);
    }

    // 5. Serve static assets from Cloudflare Pages
    const assetResponse = await env.ASSETS.fetch(request);
    const headers = new Headers(assetResponse.headers);

    // Global security headers
    headers.set("X-Content-Type-Options", "nosniff");
    headers.set("Referrer-Policy", "strict-origin-when-cross-origin");
    headers.set("Permissions-Policy", "camera=(), microphone=(), geolocation=()");

    // Embeddable calculators vs standard frame policy
    if (path.startsWith("/embed/")) {
      headers.set("X-Frame-Options", "ALLOWALL");
      headers.set("Content-Security-Policy", "frame-ancestors *");
      headers.set("Access-Control-Allow-Origin", "*");
    } else {
      headers.set("X-Frame-Options", "SAMEORIGIN");
    }

    if (assetResponse.status >= 200 && assetResponse.status < 300) {
      if (path.startsWith("/assets/media/")) {
        headers.set("Cache-Control", "public, max-age=31536000, immutable");
      } else if (path.startsWith("/assets/js/") || path.startsWith("/assets/unified.css")) {
        headers.set("Cache-Control", "public, max-age=3600");
      } else if (path === "/site-config.js") {
        headers.set("Content-Type", "application/javascript; charset=utf-8");
        headers.set("Cache-Control", "public, max-age=300");
      } else if (TEXT_PLAIN_PATHS.has(path)) {
        headers.set("Content-Type", "text/plain; charset=utf-8");
      } else if (INDEXNOW_PATHS.has(path)) {
        headers.set("Content-Type", "text/plain; charset=utf-8");
        headers.set("Access-Control-Allow-Origin", "*");
      } else if (path === "/sitemap.xml" || (path.startsWith("/pad/") && path.endsWith(".xml"))) {
        headers.set("Content-Type", "application/xml; charset=utf-8");
        headers.set("Access-Control-Allow-Origin", "*");
      } else if (path === "/rss.xml") {
        headers.set("Content-Type", "application/rss+xml; charset=utf-8");
        headers.set("Access-Control-Allow-Origin", "*");
      } else if (path === "/manifest.json" || path === "/manifest.webmanifest") {
        headers.set("Content-Type", "application/manifest+json; charset=utf-8");
        headers.set("Access-Control-Allow-Origin", "*");
      } else if (path === "/sw.js") {
        headers.set("Content-Type", "application/javascript; charset=utf-8");
        headers.set("Service-Worker-Allowed", "/");
      }
    }

    return new Response(assetResponse.body, {
      status: assetResponse.status,
      statusText: assetResponse.statusText,
      headers,
    });
  },
};
