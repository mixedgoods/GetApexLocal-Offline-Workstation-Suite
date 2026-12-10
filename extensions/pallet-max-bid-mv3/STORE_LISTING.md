# Store Listing Copy — Pallet Max-Bid Calculator by Apex Local Labs

Ready-to-paste submission package for **Chrome Web Store** and **Microsoft Edge Add-ons** (Manifest V3, Version `1.0.0`, zero permissions).

---

## Core Listing Metadata

- **Extension Name:** `Pallet Max-Bid Calculator by Apex Local Labs`
- **Version:** `1.0.0`
- **Category:** `Shopping` (or `Productivity` on Microsoft Edge Add-ons)
- **Language:** `English (United States)`
- **Homepage / Support URL:** `https://getapexlocal.com/tools/pallet-bid-calculator/`
- **Privacy Policy URL:** `https://getapexlocal.com/privacy-policy`
- **Support Email:** `support@getapexlocal.com`
- **Upload ZIP Package:** `extensions/pallet-max-bid-mv3/pallet-max-bid-mv3-v1.0.0.zip`

---

## Short Description (Under 132 Characters)

**126 characters:**
> Offline liquidation pallet max-bid, freight, buyer's premium, marketplace fee, and ROI calculator for eBay and Whatnot sellers.

---

## Detailed Description (Chrome Web Store & Microsoft Edge Add-ons)

Calculate your maximum safe liquidation auction bid directly from your browser toolbar before the timer runs out.

**Pallet Max-Bid Calculator by Apex Local Labs** is a lightweight, offline Manifest V3 popup calculator built for liquidation resellers bidding on B-Stock, BULQ, Amazon return, and wholesale pallets. It uses the same unified financial engine as GetApexLocal.com so you can model realistic resale recovery without double-counting costs.

### What It Calculates
- **Revenue & Loss Cascade:** Enter Manifest MSRP, expected resale recovery percentage, damage/salvage loss percentage, and unsold inventory allowance to find realistic gross resale revenue.
- **US Marketplace Fee Presets:** Switch between **eBay US Standard** (13.25% + $0.40/order), **Whatnot US** (all 6 commission categories across all 7 rolling 4-week sales volume tiers plus 2.9% + $0.30/order payment processing), **Poshmark US** (20% or $2.95 under $15), **Mercari US** (10% flat), or **Custom** fee rates.
- **Full Landed Capital & Max Bid Ceiling:** Accounts for auction buyer's premium, inbound freight, other acquisition/prep costs, seller-paid outbound shipping, and your target ROI percentage to compute:
  - Estimated Maximum Safe Bid
  - Net Proceeds (after selling fees and outbound shipping)
  - Estimated Profit at your planned bid
  - ROI and Profit Margin
  - Full line-item calculation breakdown

### Built for Speed & Privacy
- **100% Local Calculation:** Works completely offline with no sign-up, no accounts, and no external API calls.
- **Zero Permissions:** Requests `"permissions": []` and `"host_permissions": []`. Does not read tabs, browsing history, or web page contents.
- **Local Input Persistence:** Saves your last entered calculator numbers locally in browser storage on your device, with a one-click Reset button.

### Need Full CSV Manifest Scrubbing on Windows?
When you want to clean multi-hundred-row supplier CSV manifests and classify damaged or salvage rows automatically on your PC, check out **PalletProfit Pro** ($39 one-time Windows license) at `https://getapexlocal.com/palletprofit-pro`.

---

## Privacy Practices & Store Declarations

### Single Purpose Description
> Calculate maximum safe auction bids, net proceeds, profit, and ROI for liquidation pallets offline inside the extension popup.

### Permission Justification
> No permissions or host permissions are requested (`"permissions": []`, `"host_permissions": []`). The extension does not access tabs, web pages, cookies, or network endpoints.

### Privacy Declaration (Chrome Web Store & Microsoft Edge Add-ons)
> This extension does not collect or transmit user data; calculator inputs are stored locally in browser storage on the user's device.

- **Data Collected:** None (`No` to all data categories).
- **Remote Code:** None (`No` — all HTML, CSS, and JavaScript are packaged locally inside the extension).
- **Third-Party Sharing / Sale:** None.

---

## Store Visual Assets Included
- `icons/icon16.png` (16×16)
- `icons/icon32.png` (32×32)
- `icons/icon48.png` (48×48)
- `icons/icon128.png` (128×128)
- `store-assets/screenshot-1-calculator.png` (1280×800 PNG — live working extension UI: calculator inputs & KPIs)
- `store-assets/screenshot-2-breakdown.png` (1280×800 PNG — live working extension UI: full line-item breakdown)
