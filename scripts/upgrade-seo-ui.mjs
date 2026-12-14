import fs from 'node:fs';
import path from 'node:path';

const DOCS_DIR = path.resolve(process.cwd(), 'docs');

function walkHtml(dir) {
  const out = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) out.push(...walkHtml(full));
    else if (entry.name.endsWith('.html')) out.push(full);
  }
  return out;
}

function getTagContent(html, tag) {
  const m = html.match(new RegExp(`<${tag}[^>]*>([\\s\\S]*?)<\\/${tag}>`, 'i'));
  return m ? m[1].replace(/\s+/g, ' ').trim() : '';
}

function getMetaDesc(html) {
  const m =
    html.match(/<meta[^>]*name=["']description["'][^>]*content=["']([^"']*)["']/i) ||
    html.match(/<meta[^>]*content=["']([^"']*)["'][^>]*name=["']description["']/i);
  return m ? m[1].trim() : '';
}

function getCanonical(html) {
  const m =
    html.match(/<link[^>]*rel=["']canonical["'][^>]*href=["']([^"']*)["']/i) ||
    html.match(/<link[^>]*href=["']([^"']*)["'][^>]*rel=["']canonical["']/i);
  return m ? m[1].trim() : '';
}

function escAttr(s) {
  return s
    .replace(/&/g, '&amp;')
    .replace(/"/g, '&quot;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

function buildJsonLd(rel, title, desc, canon) {
  const url = canon || `https://getapexlocal.com/${rel.replace(/index\.html$/, '').replace(/\.html$/, '')}`;
  const publisher = {
    '@type': 'Organization',
    '@id': 'https://getapexlocal.com/#organization',
    name: 'GetApexLocal',
    url: 'https://getapexlocal.com/',
  };

  if (rel === 'tools/pallet-bid-calculator/index.html') {
    return {
      '@context': 'https://schema.org',
      '@graph': [
        publisher,
        {
          '@type': 'WebApplication',
          name: 'Liquidation Pallet Max-Bid & Freight ROI Calculator',
          url,
          description: desc || title,
          applicationCategory: 'BusinessApplication',
          operatingSystem: 'Any',
          browserRequirements: 'Requires JavaScript',
          offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' },
          publisher: { '@id': 'https://getapexlocal.com/#organization' },
        },
        {
          '@type': 'BreadcrumbList',
          itemListElement: [
            { '@type': 'ListItem', position: 1, name: 'Home', item: 'https://getapexlocal.com/' },
            { '@type': 'ListItem', position: 2, name: 'Free Tools', item: 'https://getapexlocal.com/free' },
            { '@type': 'ListItem', position: 3, name: 'Pallet Max-Bid Calculator', item: url },
          ],
        },
        {
          '@type': 'FAQPage',
          mainEntity: [
            {
              '@type': 'Question',
              name: 'How is Maximum Safe Pallet Bid calculated for a target ROI?',
              acceptedAnswer: {
                '@type': 'Answer',
                text: 'Maximum Bid equals (Net Proceeds divided by (1 + Target ROI) minus Inbound Freight and Other Acquisition Costs), divided by (1 + Buyer\'s Premium %). Net Proceeds subtracts marketplace commission, payment processing, and seller shipping from realized resale revenue.',
              },
            },
            {
              '@type': 'Question',
              name: 'Does the Pallet Max-Bid Calculator match the free Chrome extension?',
              acceptedAnswer: {
                '@type': 'Answer',
                text: 'Yes. Both this browser calculator and the offline Manifest V3 Pallet Max-Bid Calculator Chrome extension use the exact same unified GetApexLocal US financial model.',
              },
            },
          ],
        },
      ],
    };
  }

  if (rel === 'tools/whatnot-fee-calculator/index.html') {
    return {
      '@context': 'https://schema.org',
      '@graph': [
        publisher,
        {
          '@type': 'WebApplication',
          name: 'Whatnot US Rolling 4-Week Tiered Seller Fee & Profit Calculator',
          url,
          description: desc || title,
          applicationCategory: 'FinanceApplication',
          operatingSystem: 'Any',
          browserRequirements: 'Requires JavaScript',
          offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' },
          publisher: { '@id': 'https://getapexlocal.com/#organization' },
        },
        {
          '@type': 'BreadcrumbList',
          itemListElement: [
            { '@type': 'ListItem', position: 1, name: 'Home', item: 'https://getapexlocal.com/' },
            { '@type': 'ListItem', position: 2, name: 'Free Tools', item: 'https://getapexlocal.com/free' },
            { '@type': 'ListItem', position: 3, name: 'Whatnot US Fee Calculator', item: url },
          ],
        },
        {
          '@type': 'FAQPage',
          mainEntity: [
            {
              '@type': 'Question',
              name: 'How much does Whatnot charge on a $100 sale in the US?',
              acceptedAnswer: {
                '@type': 'Answer',
                text: 'On the Standard US tier (8.00% commission on the $100 item price = $8.00) plus 2.9% + $0.30 payment processing on the total buyer payment, total fees are $11.20 if shipping/tax are $0, or $11.75 when the buyer also pays $10 shipping and $8.80 sales tax.',
              },
            },
            {
              '@type': 'Question',
              name: 'Does Whatnot apply its 2.9% + $0.30 processing fee to buyer shipping and tax?',
              acceptedAnswer: {
                '@type': 'Answer',
                text: 'Yes. Whatnot commission applies only to the item sale price, while 2.9% + $0.30 payment processing applies separately to the full buyer payment including item price, buyer-paid shipping, and sales tax.',
              },
            },
          ],
        },
      ],
    };
  }

  if (rel === 'embed/clip-calc.html' || rel === 'embed/pallet-calc.html') {
    return {
      '@context': 'https://schema.org',
      '@type': 'WebApplication',
      name: title,
      url,
      description: desc || title,
      applicationCategory: 'UtilityApplication',
      operatingSystem: 'Any',
      offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' },
      publisher,
    };
  }

  const pageTypeMap = {
    'about.html': 'AboutPage',
    'contact.html': 'ContactPage',
    'compare/index.html': 'CollectionPage',
  };
  const labelMap = {
    'about.html': 'About',
    'contact.html': 'Contact',
    'partners.html': 'Affiliate Partners',
    'privacy-policy.html': 'Privacy Policy',
    'support.html': 'Support & Docs',
    'terms.html': 'Terms & Refund Policy',
    'updates.html': 'Updates & Changelog',
    'compare/index.html': 'Software Comparisons',
  };
  return {
    '@context': 'https://schema.org',
    '@graph': [
      publisher,
      {
        '@type': pageTypeMap[rel] || 'WebPage',
        name: title,
        url,
        description: desc || title,
        isPartOf: { '@type': 'WebSite', name: 'GetApexLocal.com', url: 'https://getapexlocal.com/' },
      },
      {
        '@type': 'BreadcrumbList',
        itemListElement: [
          { '@type': 'ListItem', position: 1, name: 'Home', item: 'https://getapexlocal.com/' },
          { '@type': 'ListItem', position: 2, name: labelMap[rel] || title, item: url },
        ],
      },
    ],
  };
}

const files = walkHtml(DOCS_DIR);
let touched = 0;

for (const fp of files) {
  const rel = path.relative(DOCS_DIR, fp).replace(/\\/g, '/');
  if (rel === 'googlec63f7e8032408675.html') continue;

  let html = fs.readFileSync(fp, 'utf8');
  const orig = html;

  // 1. Cache-bust unified.css
  html = html.replace(/assets\/unified\.css(\?v=[0-9a-zA-Z_-]+)?/g, 'assets/unified.css?v=20261213a');

  // 2. Ensure alternate feed + llms-full links in head (for non-404 pages)
  if (rel !== '404.html') {
    const headAdditions = [];
    if (!/href=["'][^"']*\/rss\.xml["']/i.test(html)) {
      headAdditions.push('<link rel="alternate" type="application/rss+xml" title="GetApexLocal RSS Feed" href="https://getapexlocal.com/rss.xml">');
    }
    if (!/href=["'][^"']*\/feed\.xml["']/i.test(html)) {
      headAdditions.push('<link rel="alternate" type="application/rss+xml" title="GetApexLocal Feed" href="https://getapexlocal.com/feed.xml">');
    }
    if (!/href=["']\/llms\.txt["']/i.test(html)) {
      headAdditions.push('<link rel="alternate" type="text/plain" href="/llms.txt" title="AI &amp; LLM Context">');
    }
    if (!/href=["']\/llms-full\.txt["']/i.test(html)) {
      headAdditions.push('<link rel="alternate" type="text/plain" href="/llms-full.txt" title="Complete AI &amp; LLM Reference">');
    }

    // Add missing twitter tags if needed
    const title = getTagContent(html, 'title');
    const desc = getMetaDesc(html);
    if (!/name=["']twitter:card["']/i.test(html)) {
      headAdditions.push('<meta name="twitter:card" content="summary_large_image">');
    }
    if (!/name=["']twitter:title["']/i.test(html) && title) {
      headAdditions.push(`<meta name="twitter:title" content="${escAttr(title)}">`);
    }
    if (!/name=["']twitter:description["']/i.test(html) && desc) {
      headAdditions.push(`<meta name="twitter:description" content="${escAttr(desc)}">`);
    }
    if (!/name=["']twitter:image["']/i.test(html)) {
      headAdditions.push('<meta name="twitter:image" content="https://getapexlocal.com/og-banner.svg">');
    }

    // Add missing JSON-LD for targeted pages
    const needsLd = [
      'about.html',
      'contact.html',
      'partners.html',
      'privacy-policy.html',
      'support.html',
      'terms.html',
      'updates.html',
      'compare/index.html',
      'embed/clip-calc.html',
      'embed/pallet-calc.html',
      'tools/pallet-bid-calculator/index.html',
      'tools/whatnot-fee-calculator/index.html',
    ];
    if (needsLd.includes(rel) && !/type=["']application\/ld\+json["']/i.test(html)) {
      const ldObj = buildJsonLd(rel, title, desc, getCanonical(html));
      headAdditions.push(`<script type="application/ld+json">\n${JSON.stringify(ldObj, null, 2)}\n</script>`);
    }

    // Standalone pages without unified.css need .skip-link styles + tabular-nums utility
    if (!/unified\.css/i.test(html) && !/\.skip-link\s*\{/i.test(html) && !rel.startsWith('embed/')) {
      headAdditions.push(
        '<style>.skip-link{position:absolute;left:-9999px;top:0;background:#38bdf8;color:#041322;font-weight:700;padding:10px 16px;z-index:9999;border-radius:4px;}.skip-link:focus{left:12px;top:12px;}td,th,.font-mono{font-variant-numeric:tabular-nums;}</style>'
      );
    }

    if (headAdditions.length > 0 && /<\/head>/i.test(html)) {
      html = html.replace(/<\/head>/i, `  ${headAdditions.join('\n  ')}\n</head>`);
    }
  }

  // 3. Ensure .skip-link and #main-content landmark on non-embed, non-404 pages
  if (!rel.startsWith('embed/') && rel !== '404.html') {
    const hasMainContentId = /\bid=["']main-content["']/i.test(html);
    if (!hasMainContentId) {
      if (/<main\b([^>]*)>/i.test(html)) {
        html = html.replace(/<main\b([^>]*)>/i, (full, attrs) => {
          if (/\bid=/i.test(attrs)) return `<main${attrs}>`; // preserve custom id if any
          return `<main id="main-content" tabindex="-1"${attrs}>`;
        });
      }
    } else {
      html = html.replace(/<main\s+id=["']main-content["'](?!\s+tabindex)/i, '<main id="main-content" tabindex="-1"');
    }

    if (!/class=["'][^"']*skip-link/i.test(html) && /\bid=["']main-content["']/i.test(html)) {
      html = html.replace(/<body([^>]*)>/i, '<body$1>\n  <a class="skip-link" href="#main-content">Skip to main content</a>');
    }
  }

  // 4. Fix Fazier badge dimensions on compare/index.html
  if (rel === 'compare/index.html') {
    html = html.replace(
      /(<img\b[^>]*alt=["']Featured on Fazier["'][^>]*\bwidth=["']120["'])(\s*\/?>)/i,
      '$1 height="28"$2'
    );
  }

  if (html !== orig) {
    fs.writeFileSync(fp, html, 'utf8');
    touched++;
  }
}

console.log(`Processed ${files.length} HTML files, updated ${touched} files.`);
