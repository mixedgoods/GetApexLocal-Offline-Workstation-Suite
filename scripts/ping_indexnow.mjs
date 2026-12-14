import fs from 'node:fs';
import path from 'node:path';

const DOCS_DIR = path.resolve(process.cwd(), 'docs');
const HOST = 'getapexlocal.com';
const KEY = '4f8b9c2d1e6a3b7c8d9e0f1a2b3c4d5e';
const KEY_LOCATION = `https://${HOST}/${KEY}.txt`;

const sitemapPath = path.join(DOCS_DIR, 'sitemap.xml');
const xml = fs.readFileSync(sitemapPath, 'utf8');
const urlList = [...xml.matchAll(/<loc>\s*([^<\s]+)\s*<\/loc>/gi)].map((m) => m[1]);

if (urlList.length === 0) {
  console.error('No URLs found in docs/sitemap.xml');
  process.exit(1);
}

console.log(`Found ${urlList.length} URLs in docs/sitemap.xml`);
const batchSize = 500;
for (let i = 0; i < urlList.length; i += batchSize) {
  const chunk = urlList.slice(i, i + batchSize);
  const res = await fetch('https://api.indexnow.org/indexnow', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
    body: JSON.stringify({ host: HOST, key: KEY, keyLocation: KEY_LOCATION, urlList: chunk }),
  });
  const body = await res.text();
  console.log(`IndexNow batch ${i / batchSize + 1} (${chunk.length} URLs) HTTP Status: ${res.status}`, body || '');
  if (![200, 202].includes(res.status)) process.exitCode = 1;
}
