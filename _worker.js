export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    // 1. Canonical www -> apex 301 redirect (preserves path and query string)
    if (url.hostname === "www.getapexlocal.com") {
      const target = new URL(url.pathname + url.search, "https://getapexlocal.com");
      return Response.redirect(target.toString(), 301);
    }

    // 2. Legacy Pages redirects (handled in Worker because _redirects does not run before _worker.js)
    const path = url.pathname;
    if (
      path === "/agencypixel-hunter-pro" ||
      path === "/agencypixel-hunter-pro/" ||
      path === "/agencypixel-hunter-pro.html"
    ) {
      const target = new URL("/agencypixel-hunter" + url.search, url.origin);
      return Response.redirect(target.toString(), 301);
    }

    if (path === "/free-tools.html" || path === "/free-tools") {
      const target = new URL("/free" + url.search, url.origin);
      return Response.redirect(target.toString(), 301);
    }

    // 3. Pass all unmatched requests through to static Pages assets
    return env.ASSETS.fetch(request);
  },
};
