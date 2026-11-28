# Comparison Page Legacy Whop CTA Migration Audit

- **Audited At:** `2026-11-28T12:37:03.581456-06:00`
- **Whop Storefront Probe (`https://apex-local-labs.whop.site`):** `HTTP 200` (still reachable, but legacy platform; Gumroad is the active storefront)

## Exact Inventory Counts
- **Files Inspected (`docs/compare/*.html`):** `65`
- **Pages Containing Legacy Whop Links:** `60`
- **Pages Without Whop Links:** `5` (hub `index.html` + 4 non-Whop pages)
- **Total CTAs (Whop + Gumroad):** `505`
- **Legacy Whop References (`https://apex-local-labs.whop.site`):** `300` (5 per page across 60 pages)
- **Confirmed `OWN_PRODUCT_CTA`:** `300` (100% unambiguous)
- **Current `CURRENT_GUMROAD_CTA`:** `205`
- **Confirmed `COMPETITOR_REFERENCE` (Must Remain External):** `225`
- **Ambiguous Links (`UNKNOWN_PURPOSE`):** `0`
- **Safe Corrections Made in This Run:** `0`
- **Owner Decisions Remaining:** `300` links across `60` pages

## Policy Guardrail
Prior authoritative EXECUTION_REPORT.md explicitly requires separate owner approval before mass-rewriting the 60 generated comparison pages. All 60 pages and all legacy Whop links have been inventoried, classified, and mapped to exact verified Gumroad destinations, and left unmodified pending owner approval.

## Summary by Target Product
| Target Product | Proposed Gumroad URL | Affected Pages | Legacy Whop Links | Confidence |
|---|---|---:|---:|---|
| AgencyPixel Hunter Pro | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | `11` | `55` | HIGH |
| ClipBounty Studio | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | `13` | `65` | HIGH |
| CutFlow Pro | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | `11` | `55` | HIGH |
| DataScrubber Pro | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | `12` | `60` | HIGH |
| PalletProfit Pro | `https://apexlocallabs.gumroad.com/l/palletprofit-pro` | `6` | `30` | HIGH |
| ShowBuilder Pro | `https://apexlocallabs.gumroad.com/l/showbuilder-pro` | `7` | `35` | HIGH |

## Complete 60-Page Migration Plan (Pending Owner Approval)
| File | Whop Links | Gumroad Links | Competitor/Other Ext Links | Target Product | Proposed Gumroad URL | Decision Status |
|---|---:|---:|---:|---|---|---|
| `docs/compare/agencypixel-vs-builtwith.html` | `5` | `3` | `4` | AgencyPixel Hunter Pro (`lukbvy`) | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | PENDING OWNER APPROVAL |
| `docs/compare/agencypixel-vs-hunter.html` | `5` | `3` | `4` | AgencyPixel Hunter Pro (`lukbvy`) | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | PENDING OWNER APPROVAL |
| `docs/compare/agencypixel-vs-similartech.html` | `5` | `3` | `4` | AgencyPixel Hunter Pro (`lukbvy`) | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | PENDING OWNER APPROVAL |
| `docs/compare/agencypixel-vs-wappalyzer.html` | `5` | `3` | `4` | AgencyPixel Hunter Pro (`lukbvy`) | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | PENDING OWNER APPROVAL |
| `docs/compare/b-stock-auction-max-bid-modeler.html` | `5` | `3` | `3` | PalletProfit Pro (`qmmcoba`) | `https://apexlocallabs.gumroad.com/l/palletprofit-pro` | PENDING OWNER APPROVAL |
| `docs/compare/b2b-pixel-detector-for-cold-outreach.html` | `5` | `3` | `3` | AgencyPixel Hunter Pro (`lukbvy`) | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | PENDING OWNER APPROVAL |
| `docs/compare/builtwith-offline-alternative.html` | `5` | `3` | `4` | AgencyPixel Hunter Pro (`lukbvy`) | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | PENDING OWNER APPROVAL |
| `docs/compare/bulk-email-deduplication-for-instantly.html` | `5` | `3` | `3` | DataScrubber Pro (`usbok`) | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | PENDING OWNER APPROVAL |
| `docs/compare/bulk-email-deduplication-for-smartlead.html` | `5` | `3` | `3` | DataScrubber Pro (`usbok`) | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | PENDING OWNER APPROVAL |
| `docs/compare/bulk-phone-number-e164-normalizer.html` | `5` | `3` | `3` | DataScrubber Pro (`usbok`) | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | PENDING OWNER APPROVAL |
| `docs/compare/bulq-manifest-salvage-evaluator.html` | `5` | `3` | `3` | PalletProfit Pro (`qmmcoba`) | `https://apexlocallabs.gumroad.com/l/palletprofit-pro` | PENDING OWNER APPROVAL |
| `docs/compare/capcut-pro-offline-alternative.html` | `5` | `3` | `4` | ClipBounty Studio (`mvotk`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | PENDING OWNER APPROVAL |
| `docs/compare/clay-offline-alternative.html` | `5` | `3` | `4` | DataScrubber Pro (`usbok`) | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | PENDING OWNER APPROVAL |
| `docs/compare/clipbounty-vs-capcut.html` | `5` | `3` | `4` | ClipBounty Studio (`mvotk`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | PENDING OWNER APPROVAL |
| `docs/compare/clipbounty-vs-klap.html` | `5` | `3` | `4` | ClipBounty Studio (`mvotk`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | PENDING OWNER APPROVAL |
| `docs/compare/clipbounty-vs-opus-clip.html` | `5` | `3` | `4` | ClipBounty Studio (`mvotk`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | PENDING OWNER APPROVAL |
| `docs/compare/clipbounty-vs-vidyo-ai.html` | `5` | `3` | `4` | ClipBounty Studio (`mvotk`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | PENDING OWNER APPROVAL |
| `docs/compare/crosslist-offline-alternative.html` | `5` | `3` | `4` | ShowBuilder Pro (`qlony`) | `https://apexlocallabs.gumroad.com/l/showbuilder-pro` | PENDING OWNER APPROVAL |
| `docs/compare/csv-lead-cleaning-for-gohighlevel.html` | `5` | `3` | `3` | DataScrubber Pro (`usbok`) | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | PENDING OWNER APPROVAL |
| `docs/compare/cutflow-pro-vs-capcut-pro.html` | `5` | `3` | `4` | CutFlow Pro (`txxkel`) | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | PENDING OWNER APPROVAL |
| `docs/compare/cutflow-pro-vs-descript.html` | `5` | `3` | `4` | CutFlow Pro (`txxkel`) | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | PENDING OWNER APPROVAL |
| `docs/compare/cutflow-pro-vs-recut.html` | `5` | `3` | `4` | CutFlow Pro (`txxkel`) | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | PENDING OWNER APPROVAL |
| `docs/compare/cutflow-pro-vs-timebolt.html` | `5` | `3` | `4` | CutFlow Pro (`txxkel`) | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | PENDING OWNER APPROVAL |
| `docs/compare/datascrubber-vs-clay.html` | `5` | `3` | `4` | DataScrubber Pro (`usbok`) | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | PENDING OWNER APPROVAL |
| `docs/compare/datascrubber-vs-neverbounce.html` | `5` | `3` | `4` | DataScrubber Pro (`usbok`) | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | PENDING OWNER APPROVAL |
| `docs/compare/datascrubber-vs-openrefine.html` | `5` | `3` | `4` | DataScrubber Pro (`usbok`) | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | PENDING OWNER APPROVAL |
| `docs/compare/datascrubber-vs-zerobounce.html` | `5` | `3` | `4` | DataScrubber Pro (`usbok`) | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | PENDING OWNER APPROVAL |
| `docs/compare/davinci-resolve-silence-cut-xml-generator.html` | `5` | `3` | `3` | CutFlow Pro (`txxkel`) | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | PENDING OWNER APPROVAL |
| `docs/compare/descript-offline-alternative.html` | `5` | `3` | `4` | CutFlow Pro (`txxkel`) | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | PENDING OWNER APPROVAL |
| `docs/compare/ebay-batch-csv-upload-for-liquidators.html` | `5` | `3` | `3` | ShowBuilder Pro (`qlony`) | `https://apexlocallabs.gumroad.com/l/showbuilder-pro` | PENDING OWNER APPROVAL |
| `docs/compare/facebook-pixel-scanner-for-lead-gen.html` | `5` | `3` | `3` | AgencyPixel Hunter Pro (`lukbvy`) | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | PENDING OWNER APPROVAL |
| `docs/compare/hunter-io-offline-alternative.html` | `5` | `3` | `4` | AgencyPixel Hunter Pro (`lukbvy`) | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | PENDING OWNER APPROVAL |
| `docs/compare/klap-offline-alternative.html` | `5` | `3` | `4` | ClipBounty Studio (`mvotk`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | PENDING OWNER APPROVAL |
| `docs/compare/liquidation-pallet-bidding-calculator.html` | `5` | `3` | `3` | PalletProfit Pro (`qmmcoba`) | `https://apexlocallabs.gumroad.com/l/palletprofit-pro` | PENDING OWNER APPROVAL |
| `docs/compare/list-perfectly-offline-alternative.html` | `5` | `3` | `4` | ShowBuilder Pro (`qlony`) | `https://apexlocallabs.gumroad.com/l/showbuilder-pro` | PENDING OWNER APPROVAL |
| `docs/compare/munch-offline-alternative.html` | `5` | `3` | `4` | ClipBounty Studio (`mvotk`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | PENDING OWNER APPROVAL |
| `docs/compare/neverbounce-offline-alternative.html` | `5` | `3` | `4` | DataScrubber Pro (`usbok`) | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | PENDING OWNER APPROVAL |
| `docs/compare/offline-jump-cut-editor-for-course-creators.html` | `5` | `3` | `3` | CutFlow Pro (`txxkel`) | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | PENDING OWNER APPROVAL |
| `docs/compare/offline-silence-remover-for-podcasters.html` | `5` | `3` | `3` | CutFlow Pro (`txxkel`) | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | PENDING OWNER APPROVAL |
| `docs/compare/openrefine-offline-alternative.html` | `5` | `3` | `4` | DataScrubber Pro (`usbok`) | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | PENDING OWNER APPROVAL |
| `docs/compare/opus-clip-offline-alternative.html` | `5` | `3` | `4` | ClipBounty Studio (`mvotk`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | PENDING OWNER APPROVAL |
| `docs/compare/palletprofit-vs-bstock-calculator.html` | `5` | `3` | `3` | PalletProfit Pro (`qmmcoba`) | `https://apexlocallabs.gumroad.com/l/palletprofit-pro` | PENDING OWNER APPROVAL |
| `docs/compare/palletprofit-vs-excel-manifest-calc.html` | `5` | `3` | `3` | PalletProfit Pro (`qmmcoba`) | `https://apexlocallabs.gumroad.com/l/palletprofit-pro` | PENDING OWNER APPROVAL |
| `docs/compare/premiere-pro-jump-cut-xml-export.html` | `5` | `3` | `3` | CutFlow Pro (`txxkel`) | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | PENDING OWNER APPROVAL |
| `docs/compare/recut-offline-alternative.html` | `5` | `3` | `4` | CutFlow Pro (`txxkel`) | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | PENDING OWNER APPROVAL |
| `docs/compare/salvage-manifest-profit-margin-calculator.html` | `5` | `3` | `3` | PalletProfit Pro (`qmmcoba`) | `https://apexlocallabs.gumroad.com/l/palletprofit-pro` | PENDING OWNER APPROVAL |
| `docs/compare/shopify-store-detector-for-ecom-agencies.html` | `5` | `3` | `3` | AgencyPixel Hunter Pro (`lukbvy`) | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | PENDING OWNER APPROVAL |
| `docs/compare/showbuilder-pro-vs-list-perfectly.html` | `5` | `3` | `4` | ShowBuilder Pro (`qlony`) | `https://apexlocallabs.gumroad.com/l/showbuilder-pro` | PENDING OWNER APPROVAL |
| `docs/compare/showbuilder-pro-vs-vendoo.html` | `5` | `3` | `4` | ShowBuilder Pro (`qlony`) | `https://apexlocallabs.gumroad.com/l/showbuilder-pro` | PENDING OWNER APPROVAL |
| `docs/compare/similartech-offline-alternative.html` | `5` | `3` | `4` | AgencyPixel Hunter Pro (`lukbvy`) | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | PENDING OWNER APPROVAL |
| `docs/compare/split-screen-shorts-for-streamers.html` | `5` | `3` | `3` | ClipBounty Studio (`mvotk`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | PENDING OWNER APPROVAL |
| `docs/compare/tiktok-reaction-split-screen-generator.html` | `5` | `3` | `3` | ClipBounty Studio (`mvotk`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | PENDING OWNER APPROVAL |
| `docs/compare/timebolt-offline-alternative.html` | `5` | `3` | `4` | CutFlow Pro (`txxkel`) | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | PENDING OWNER APPROVAL |
| `docs/compare/twitch-clip-to-vertical-short-converter.html` | `5` | `3` | `3` | ClipBounty Studio (`mvotk`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | PENDING OWNER APPROVAL |
| `docs/compare/vendoo-offline-alternative.html` | `5` | `3` | `4` | ShowBuilder Pro (`qlony`) | `https://apexlocallabs.gumroad.com/l/showbuilder-pro` | PENDING OWNER APPROVAL |
| `docs/compare/vidyo-ai-offline-alternative.html` | `5` | `3` | `4` | ClipBounty Studio (`mvotk`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | PENDING OWNER APPROVAL |
| `docs/compare/vizard-offline-alternative.html` | `5` | `3` | `4` | ClipBounty Studio (`mvotk`) | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | PENDING OWNER APPROVAL |
| `docs/compare/wappalyzer-offline-alternative.html` | `5` | `3` | `4` | AgencyPixel Hunter Pro (`lukbvy`) | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | PENDING OWNER APPROVAL |
| `docs/compare/whatnot-bulk-csv-inventory-builder.html` | `5` | `3` | `3` | ShowBuilder Pro (`qlony`) | `https://apexlocallabs.gumroad.com/l/showbuilder-pro` | PENDING OWNER APPROVAL |
| `docs/compare/zerobounce-offline-alternative.html` | `5` | `3` | `4` | DataScrubber Pro (`usbok`) | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | PENDING OWNER APPROVAL |
