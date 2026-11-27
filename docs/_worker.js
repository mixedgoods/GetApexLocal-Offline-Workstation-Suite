// Cloudflare Pages Advanced Mode Worker for getapexlocal.com
// Handles canonical/legacy/vanity redirects and applies _headers rules explicitly,
// because Cloudflare Pages does not run _redirects or _headers automatically
// when _worker.js handles the request.

const PERMANENT_REDIRECTS = {
  "/free-tools": "/free",
  "/free-tools/": "/free",
  "/free-tools.html": "/free",
  "/agencypixel-hunter-pro": "/agencypixel-hunter",
  "/agencypixel-hunter-pro/": "/agencypixel-hunter",
  "/agencypixel-hunter-pro.html": "/agencypixel-hunter",
};

const VANITY_REDIRECTS = {
  "/bundle": "https://apexlocallabs.gumroad.com/l/apex-pro-bundle",
  "/cutflow": "https://apexlocallabs.gumroad.com/l/cutflow-pro",
  "/pallet": "https://apexlocallabs.gumroad.com/l/palletprofit-pro",
  "/palletprofit": "https://apexlocallabs.gumroad.com/l/palletprofit-pro",
  "/scrubber": "https://apexlocallabs.gumroad.com/l/datascrubber-pro",
  "/datascrubber": "https://apexlocallabs.gumroad.com/l/datascrubber-pro",
  "/clipbounty": "https://apexlocallabs.gumroad.com/l/clipbounty-studio",
  "/pixel": "https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro",
  "/agencypixel": "https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro",
  "/showbuilder": "https://apexlocallabs.gumroad.com/l/showbuilder-pro",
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
    // Note: www.getapexlocal.com must also be attached as a custom domain on the Pages project.
    if (url.hostname === "www.getapexlocal.com") {
      const target = new URL(url.pathname + url.search, "https://getapexlocal.com");
      return Response.redirect(target.toString(), 301);
    }

    // 2. Permanent canonical & legacy redirects (301)
    // NOTE: /pseo/* is intentionally NOT redirected; all 60 /pseo/<slug>.html URLs are canonical.
    const permTarget = PERMANENT_REDIRECTS[path];
    if (permTarget) {
      const target = new URL(permTarget + url.search, url.origin);
      return Response.redirect(target.toString(), 301);
    }

    // 3. Gumroad vanity checkout shortcuts (302)
    const vanityTarget = VANITY_REDIRECTS[normalizedPath];
    if (vanityTarget) {
      return Response.redirect(vanityTarget, 302);
    }

    // 4. Serve static assets from Cloudflare Pages
    const assetResponse = await env.ASSETS.fetch(request);

    // Clone headers so we can enforce all _headers rules consistently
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

    // Asset caching & explicit content types (only for successful responses)
    if (assetResponse.status >= 200 && assetResponse.status < 300) {
      if (path.startsWith("/assets/media/")) {
        headers.set("Cache-Control", "public, max-age=31536000, immutable");
      } else if (path.startsWith("/assets/js/")) {
        headers.set("Cache-Control", "public, max-age=86400");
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
