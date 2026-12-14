import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const DOCS = path.join(ROOT, 'docs');

function resolveDoc(urlPath) {
  if (urlPath === '/') return path.join(DOCS, 'index.html');
  const trimmed = urlPath.replace(/^\/+/, '').replace(/\/+$/, '');
  const dirIdx = path.join(DOCS, trimmed, 'index.html');
  if (fs.existsSync(dirIdx)) return dirIdx;
  const htmlFile = path.join(DOCS, `${trimmed}.html`);
  if (fs.existsSync(htmlFile)) return htmlFile;
  return null;
}

test('All GetApexLocal sitemap URLs resolve cleanly with unique titles, self-canonicals, JSON-LD, and zero duplicate clones', () => {
  const sm = fs.readFileSync(path.join(DOCS, 'sitemap.xml'), 'utf8');
  const locs = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].trim());
  assert.equal(locs.length, 70, `Expected 70 deduplicated sitemap URLs, got ${locs.length}`);

  const titles = new Set();
  const descriptions = new Set();
  const canonicals = new Set();

  for (const loc of locs) {
    assert.ok(loc.startsWith('https://getapexlocal.com/'), `Unexpected origin in sitemap: ${loc}`);
    assert.equal(/\.html$/i.test(loc), false, `Sitemap URL must not end in .html: ${loc}`);
    const parsedUrl = new URL(loc);
    const filePath = resolveDoc(parsedUrl.pathname);
    assert.ok(filePath && fs.existsSync(filePath), `Missing file for sitemap URL ${loc}`);

    const html = fs.readFileSync(filePath, 'utf8');
    const robots = html.match(/<meta[^>]+name=["']robots["'][^>]+content=["']([^"']+)["']/i)?.[1] || '';
    assert.equal(/\bnoindex\b/i.test(robots), false, `Sitemap page must not be noindex: ${loc}`);

    const h1Count = (html.match(/<h1\b/gi) || []).length;
    assert.equal(h1Count, 1, `${loc} must have exactly 1 <h1>, found ${h1Count}`);

    const title = html.match(/<title>([^<]+)<\/title>/i)?.[1]?.trim() || '';
    const desc = html.match(/<meta[^>]+name=["']description["'][^>]+content=["']([^"']+)["']/i)?.[1]?.trim() || '';
    const canon =
      html.match(/<link[^>]+rel=["']canonical["'][^>]+href=["']([^"']+)["']/i)?.[1]?.trim() ||
      html.match(/<link[^>]+href=["']([^"']+)["'][^>]+rel=["']canonical["']/i)?.[1]?.trim() ||
      '';

    assert.ok(title.length > 10 && !titles.has(title), `Missing/duplicate title on ${loc}: ${title}`);
    assert.ok(desc.length > 35 && !descriptions.has(desc), `Missing/duplicate description on ${loc}`);
    assert.equal(canon, loc, `Canonical mismatch on ${loc}: got ${canon}`);
    assert.equal(canonicals.has(canon), false, `Duplicate canonical claimed: ${canon}`);
    titles.add(title);
    descriptions.add(desc);
    canonicals.add(canon);

    assert.match(html, /class="skip-link"/i, `${loc} missing skip-link`);
    assert.match(html, /id="main-content"/i, `${loc} missing #main-content`);
    assert.equal(/href=["']\s*["']/i.test(html), false, `${loc} contains empty href=""`);

    for (const img of [...html.matchAll(/<img\b[^>]*>/gi)].map((m) => m[0])) {
      assert.match(img, /\bwidth=["']\d+["']/i, `${loc} img missing integer width`);
      assert.match(img, /\bheight=["']\d+["']/i, `${loc} img missing integer height`);
    }

    const ldBlocks = [...html.matchAll(/<script[^>]*type=["']application\/ld\+json["'][^>]*>([\s\S]*?)<\/script>/gi)];
    assert.ok(ldBlocks.length >= 1, `${loc} missing JSON-LD`);
    for (const blk of ldBlocks) {
      const parsed = JSON.parse(blk[1]);
      assert.ok(parsed['@context'] && (parsed['@type'] || Array.isArray(parsed['@graph'])), `${loc} invalid JSON-LD`);
    }
  }
});

test('AI crawler files, embed noindex, and JS syntax checks pass', () => {
  const robots = fs.readFileSync(path.join(DOCS, 'robots.txt'), 'utf8');
  for (const bot of ['Googlebot', 'OAI-SearchBot', 'GPTBot', 'ChatGPT-User', 'PerplexityBot', 'ClaudeBot', 'Google-Extended']) {
    assert.ok(robots.includes(`User-agent: ${bot}`), `robots.txt missing ${bot}`);
  }
  for (const reqFile of ['llms.txt', 'llms-full.txt', 'feed.xml', 'rss.xml', 'sw.js', 'site-config.js', '4f8b9c2d1e6a3b7c8d9e0f1a2b3c4d5e.txt']) {
    const fp = path.join(DOCS, reqFile);
    assert.ok(fs.existsSync(fp) && fs.statSync(fp).size > 20, `Missing or empty docs/${reqFile}`);
  }
  for (const emb of ['embed/clip-calc.html', 'embed/pallet-calc.html']) {
    const html = fs.readFileSync(path.join(DOCS, emb), 'utf8');
    assert.match(html, /noindex/i, `${emb} must be noindex`);
  }
  for (const jsFile of ['sw.js', 'site-config.js', '_worker.js']) {
    execFileSync(process.execPath, ['--check', path.join(DOCS, jsFile)], { stdio: 'pipe' });
  }
});
