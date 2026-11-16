#!/usr/bin/env node

/**
 * getapexlocal CLI for Node.js
 * Companion utility for GetApexLocal.com offline workstation tools.
 */

const fs = require('fs');
const path = require('path');
const https = require('https');
const http = require('http');
const crypto = require('crypto');
const { TOOLS, website, gumroad, whop, payhip } = require('../index.js');

const BANNER = `
======================================================================
  GetApexLocal CLI (Node.js) - Offline Workstation Companion
  Official Website : ${website}
  Gumroad Store    : ${gumroad}
  Payhip Store     : ${payhip}
  Whop Marketplace : ${whop}
======================================================================
`;

function printHelp() {
  console.log(BANNER);
  console.log(`Usage:
  npx getapexlocal tools               List all 6 offline workstation tools
  npx getapexlocal validate-csv <path> Validate and inspect a local CSV file
  npx getapexlocal audit-tech <domain> Audit marketing pixels on a domain
  npx getapexlocal hash-media <path>   Compute SHA-256 media checksums
`);
}

function handleTools() {
  console.log(BANNER);
  console.log('APEX LOCAL WORKSTATION TOOLS (100% Offline Lifetime Licenses):\n');
  TOOLS.forEach(t => {
    console.log(`[*] ${t.name.padEnd(24)} | ${t.price.padEnd(14)} | ${t.tagline}`);
    console.log(`    Description : ${t.description}`);
    console.log(`    Product URL : ${t.url}\n`);
  });
  console.log('----------------------------------------------------------------------');
  console.log(`Complete 6-Tool Suite ($179 Lifetime): ${website}\n`);
}

function handleValidateCsv(filePath) {
  if (!filePath || !fs.existsSync(filePath)) {
    console.error(`[!] Error: File not found: ${filePath}`);
    process.exit(1);
  }

  console.log(BANNER);
  console.log(`[*] Inspecting CSV file: ${filePath}`);
  const stats = fs.statSync(filePath);
  console.log(`[*] File Size: ${(stats.size / (1024 * 1024)).toFixed(2)} MB\n`);

  const content = fs.readFileSync(filePath, 'utf-8');
  const lines = content.split(/\r?\n/).filter(l => l.trim().length > 0);
  if (lines.length === 0) {
    console.log('[!] Empty file.');
    return;
  }

  const header = lines[0].split(',');
  const rowCount = lines.length - 1;

  console.log('CSV INSPECTION RESULTS:');
  console.log(`  - Header Columns  : ${header.length}`);
  console.log(`  - Sample Columns  : ${header.slice(0, 6).map(c => c.trim()).join(', ')}${header.length > 6 ? '...' : ''}`);
  console.log(`  - Total Rows      : ${rowCount.toLocaleString()}`);
  console.log('----------------------------------------------------------------------');
  console.log('To clean 2,000,000+ row CSVs offline in seconds with zero cloud leaks:');
  console.log(`  DataScrubber Pro: ${website}/datascrubber-pro\n`);
}

function handleAuditTech(domain) {
  if (!domain) {
    console.error('[!] Error: Domain required.');
    process.exit(1);
  }

  let targetUrl = domain.trim().toLowerCase();
  if (!targetUrl.startsWith('http://') && !targetUrl.startsWith('https://')) {
    targetUrl = 'https://' + targetUrl;
  }

  console.log(BANNER);
  console.log(`[*] Auditing marketing tags & pixels on: ${targetUrl} ...\n`);

  const client = targetUrl.startsWith('https://') ? https : http;
  const req = client.get(targetUrl, {
    headers: { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36' },
    timeout: 10000
  }, (res) => {
    let body = '';
    res.on('data', chunk => body += chunk);
    res.on('end', () => {
      const signatures = {
        'Meta Pixel (Facebook)': /connect\.facebook\.net|fbevents\.js|fbq\(/i,
        'Google Tag / GA4': /googletagmanager\.com\/gtag|gtag\('config'|google-analytics\.com/i,
        'Google Tag Manager': /googletagmanager\.com\/gtm\.js|GTM-[A-Z0-9]+/i,
        'TikTok Pixel': /analytics\.tiktok\.com|ttq\.load/i,
        'Klaviyo Marketing': /static\.klaviyo\.com|_learnq\.push/i,
        'Shopify Platform': /cdn\.shopify\.com|Shopify\.shop/i
      };

      console.log('AUDIT SIGNALS DETECTED:');
      for (const [name, regex] of Object.entries(signatures)) {
        const found = regex.test(body);
        console.log(`  ${found ? '[+] DETECTED' : '[-] NOT FOUND'.padEnd(14)} : ${name}`);
      }
      console.log('----------------------------------------------------------------------');
      console.log('Audit 1,000 client domains offline with AgencyPixel Hunter Pro:');
      console.log(`  ${website}/agencypixel-hunter-pro\n`);
    });
  });

  req.on('error', (err) => {
    console.error(`[!] Request failed: ${err.message}`);
    process.exit(1);
  });
}

function handleHashMedia(filePath) {
  if (!filePath || !fs.existsSync(filePath)) {
    console.error(`[!] Error: File not found: ${filePath}`);
    process.exit(1);
  }

  console.log(BANNER);
  console.log(`[*] Computing media hash for: ${filePath}`);
  const hash = crypto.createHash('sha256');
  const stream = fs.createReadStream(filePath);
  stream.on('data', data => hash.update(data));
  stream.on('end', () => {
    console.log(`  - SHA-256 Checksum : ${hash.digest('hex')}`);
    console.log('----------------------------------------------------------------------');
    console.log('Cut silence and format vertical clips offline with zero cloud fees:');
    console.log(`  CutFlow Pro       : ${website}/cutflow-pro`);
    console.log(`  ClipBounty Studio : ${website}/clipbounty-studio\n`);
  });
}

const args = process.argv.slice(2);
const cmd = args[0];

if (!cmd || cmd === 'help' || cmd === '--help' || cmd === '-h') {
  printHelp();
} else if (cmd === 'tools') {
  handleTools();
} else if (cmd === 'validate-csv') {
  handleValidateCsv(args[1]);
} else if (cmd === 'audit-tech') {
  handleAuditTech(args[1]);
} else if (cmd === 'hash-media') {
  handleHashMedia(args[1]);
} else {
  console.log(`[!] Unknown command: ${cmd}`);
  printHelp();
}
