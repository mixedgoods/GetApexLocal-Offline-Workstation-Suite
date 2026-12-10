/**
 * GetApexLocal.com — Central Marketplace Fee Schedule & Pallet Financial Engine
 * Single source of truth for all calculators across homepage, /free, /tools/*, /embed/*, and product pages.
 *
 * Official Whatnot US Seller Fees reference (updated Nov 25, 2026):
 *   https://help.whatnot.com/hc/en-us/articles/4847069165965-Whatnot-seller-fees
 * Official Whatnot Reduced Commission on High-Value Orders policy:
 *   https://help.whatnot.com/hc/en-us/articles/27912945518733-Reduced-Commission-on-High-Value-Orders
 * Country: United States (USD)
 * Schedule verified: November 27, 2026 (Rolling 4-Week Tiered Commission Model)
 */
(function (root, factory) {
  if (typeof module === "object" && module.exports) {
    module.exports = factory();
  } else {
    root.ApexFinance = factory();
  }
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  var FEE_METADATA = {
    country: "United States (US)",
    currency: "USD",
    rateCardUpdated: "2026-11-25",
    effectiveDate: "2026-09-21",
    lastVerified: "2026-11-27",
    whatnotSourceUrl: "https://help.whatnot.com/hc/en-us/articles/4847069165965-Whatnot-seller-fees",
    whatnotHighValuePromoUrl: "https://help.whatnot.com/hc/en-us/articles/27912945518733-Reduced-Commission-on-High-Value-Orders",
    highValuePromoNotice:
      "Limited-time Whatnot promotion (subject to change or termination without prior notice): 0% base commission applies only to the portion of a qualifying individual order's item sale price above $1,500 USD. Standard tier commission applies to the first $1,500, and 2.9% + $0.30 payment processing still applies to the entire buyer payment.",
    notes: "Rates reflect official US seller fee schedules. Always confirm your active rate card inside Seller Hub before listing or bidding."
  };

  /**
   * Official Whatnot US Rolling 4-Week Sales Volume Tiers & Category Commission Rates (%)
   * Commission applies ONLY to the item's final sale price (GMV), NOT buyer-paid shipping or sales tax.
   * Payment processing (2.9% + $0.30/order) is separate and applies to TOTAL buyer payment (item + buyer shipping + tax).
   *
   * IMPORTANT: Base commission vertical and high-value promotion eligibility are logically separate.
   * Selecting Sports, Fashion, Collectibles, or Other does NOT automatically grant $1,500 high-value cap eligibility.
   */
  var WHATNOT_US_TIERS = [
    { id: "standard", label: "Standard ($0 – $14,999 / 4 wks)", minSales: 0, maxSales: 14999.99 },
    { id: "tier1", label: "Tier 1 ($15,000 – $34,999 / 4 wks)", minSales: 15000, maxSales: 34999.99 },
    { id: "tier2", label: "Tier 2 ($35,000 – $49,999 / 4 wks)", minSales: 35000, maxSales: 49999.99 },
    { id: "tier3", label: "Tier 3 ($50,000 – $99,999 / 4 wks)", minSales: 50000, maxSales: 99999.99 },
    { id: "tier4", label: "Tier 4 ($100,000 – $249,999 / 4 wks)", minSales: 100000, maxSales: 249999.99 },
    { id: "tier5", label: "Tier 5 ($250,000 – $499,999 / 4 wks)", minSales: 250000, maxSales: 499999.99 },
    { id: "tier6", label: "Tier 6 ($500,000+ / 4 wks)", minSales: 500000, maxSales: Infinity }
  ];

  var WHATNOT_US_CATEGORIES = {
    standard: {
      id: "standard",
      label: "Other (General / Electronics / Home / Liquidation)",
      rates: { standard: 8.0, tier1: 7.0, tier2: 6.5, tier3: 5.5, tier4: 4.0, tier5: 4.0, tier6: 4.0 }
    },
    sports: {
      id: "sports",
      label: "Sports",
      rates: { standard: 8.0, tier1: 7.75, tier2: 7.5, tier3: 7.25, tier4: 7.0, tier5: 6.75, tier6: 6.5 }
    },
    tcg: {
      id: "tcg",
      label: "TCG (Trading Card Games)",
      rates: { standard: 8.0, tier1: 7.75, tier2: 7.5, tier3: 7.25, tier4: 7.0, tier5: 6.75, tier6: 6.5 }
    },
    fashion: {
      id: "fashion",
      label: "Fashion",
      rates: { standard: 8.0, tier1: 7.0, tier2: 6.5, tier3: 5.5, tier4: 5.0, tier5: 4.5, tier6: 4.5 }
    },
    collectibles: {
      id: "collectibles",
      label: "Other Collectibles",
      rates: { standard: 8.0, tier1: 7.25, tier2: 6.5, tier3: 6.0, tier4: 5.0, tier5: 5.0, tier6: 5.0 }
    },
    coins: {
      id: "coins",
      label: "Coins (Coins & Money)",
      rates: { standard: 4.0, tier1: 3.9, tier2: 3.8, tier3: 3.7, tier4: 3.6, tier5: 3.55, tier6: 3.5 }
    }
  };

  /**
   * Official Whatnot High-Value Order Promotion Eligibility Catalog (Article 27912945518733).
   * 0% base commission applies ONLY to the portion of an individual order above $1,500 USD
   * when properly listed in one of the explicitly included categories/subcategories below.
   * Sports breaks, Surprise Products, and other non-qualifying categories/formats are EXCLUDED.
   *
   * Note on baseCommissionCategory:
   *   Where a subcategory maps directly to an official US commission vertical, suggestedBaseCategory
   *   is noted for convenience. Where Whatnot's vertical mapping can vary or is not 1:1 (e.g.,
   *   Entertainment Cards, Jewelry & Watches), suggestedBaseCategory is null and the user selects
   *   their exact base commission category separately.
   */
  var WHATNOT_HIGH_VALUE_PROMO_CATEGORIES = {
    none: {
      id: "none",
      label: "None / Standard Listing (Not Eligible for $1,500 Cap)",
      group: "not_eligible",
      eligible: false,
      suggestedBaseCategory: null,
      note: "Full category commission applies to the entire item sale price."
    },
    comics_anime: {
      id: "comics_anime",
      label: "Comics & Anime (Eligible)",
      group: "eligible_category",
      eligible: true,
      suggestedBaseCategory: "collectibles",
      note: "Qualifying individual orders pay standard commission on the first $1,500 and 0% above $1,500 (Surprise Products excluded)."
    },
    toys_hobbies: {
      id: "toys_hobbies",
      label: "Toys & Hobbies (Eligible)",
      group: "eligible_category",
      eligible: true,
      suggestedBaseCategory: "collectibles",
      note: "Qualifying individual orders pay standard commission on the first $1,500 and 0% above $1,500 (Surprise Products excluded)."
    },
    coins_money: {
      id: "coins_money",
      label: "Coins & Money (Eligible)",
      group: "eligible_category",
      eligible: true,
      suggestedBaseCategory: "coins",
      note: "Qualifying individual orders pay Coins commission on the first $1,500 and 0% above $1,500 (Surprise Products excluded)."
    },
    trading_card_games: {
      id: "trading_card_games",
      label: "Trading Card Games (Eligible)",
      group: "eligible_category",
      eligible: true,
      suggestedBaseCategory: "tcg",
      note: "Qualifying individual orders pay TCG commission on the first $1,500 and 0% above $1,500 (Surprise Products excluded)."
    },
    entertainment_cards: {
      id: "entertainment_cards",
      label: "Entertainment Cards (Eligible — select base commission vertical separately)",
      group: "eligible_category",
      eligible: true,
      suggestedBaseCategory: null,
      note: "Eligible for 0% commission above $1,500; confirm your base commission vertical above (e.g., Other Collectibles or TCG)."
    },
    football_singles: {
      id: "football_singles",
      label: "Sports Singles — Football Singles (Eligible)",
      group: "eligible_sports_singles",
      eligible: true,
      suggestedBaseCategory: "sports",
      note: "Eligible Sports Singles subcategory. Must be listed under Football Singles (breaks & Surprise Products excluded)."
    },
    basketball_singles: {
      id: "basketball_singles",
      label: "Sports Singles — Basketball Singles (Eligible)",
      group: "eligible_sports_singles",
      eligible: true,
      suggestedBaseCategory: "sports",
      note: "Eligible Sports Singles subcategory. Must be listed under Basketball Singles (breaks & Surprise Products excluded)."
    },
    baseball_singles: {
      id: "baseball_singles",
      label: "Sports Singles — Baseball Singles (Eligible)",
      group: "eligible_sports_singles",
      eligible: true,
      suggestedBaseCategory: "sports",
      note: "Eligible Sports Singles subcategory. Must be listed under Baseball Singles (breaks & Surprise Products excluded)."
    },
    soccer_singles: {
      id: "soccer_singles",
      label: "Sports Singles — Soccer Singles (Eligible)",
      group: "eligible_sports_singles",
      eligible: true,
      suggestedBaseCategory: "sports",
      note: "Eligible Sports Singles subcategory. Must be listed under Soccer Singles (breaks & Surprise Products excluded)."
    },
    hockey_singles: {
      id: "hockey_singles",
      label: "Sports Singles — Hockey Singles (Eligible)",
      group: "eligible_sports_singles",
      eligible: true,
      suggestedBaseCategory: "sports",
      note: "Eligible Sports Singles subcategory. Must be listed under Hockey Singles (breaks & Surprise Products excluded)."
    },
    ufc_singles: {
      id: "ufc_singles",
      label: "Sports Singles — UFC Singles (Eligible)",
      group: "eligible_sports_singles",
      eligible: true,
      suggestedBaseCategory: "sports",
      note: "Eligible Sports Singles subcategory. Must be listed under UFC Singles (breaks & Surprise Products excluded)."
    },
    wrestling_singles: {
      id: "wrestling_singles",
      label: "Sports Singles — Wrestling Singles (Eligible)",
      group: "eligible_sports_singles",
      eligible: true,
      suggestedBaseCategory: "sports",
      note: "Eligible Sports Singles subcategory. Must be listed under Wrestling Singles (breaks & Surprise Products excluded)."
    },
    bags_accessories: {
      id: "bags_accessories",
      label: "Bags & Accessories (Eligible — added June 4, 2026)",
      group: "eligible_category",
      eligible: true,
      suggestedBaseCategory: "fashion",
      note: "Extended to Bags & Accessories starting June 4, 2026. General apparel/sneakers outside Bags & Accessories are not eligible."
    },
    jewelry_watches: {
      id: "jewelry_watches",
      label: "Jewelry & Watches (Eligible — select base commission vertical separately)",
      group: "eligible_category",
      eligible: true,
      suggestedBaseCategory: null,
      note: "Extended to Jewelry & Watches starting June 4, 2026. Select your exact base commission vertical above."
    },
    sports_breaks: {
      id: "sports_breaks",
      label: "Excluded: Sports Breaks (Not Eligible)",
      group: "excluded",
      eligible: false,
      suggestedBaseCategory: "sports",
      note: "Sports breaks are explicitly excluded from the $1,500 high-value reduced commission promotion."
    },
    surprise_products: {
      id: "surprise_products",
      label: "Excluded: Surprise Products (Not Eligible)",
      group: "excluded",
      eligible: false,
      suggestedBaseCategory: null,
      note: "Surprise Products are explicitly excluded from the $1,500 high-value reduced commission promotion."
    },
    nonqualifying_sports: {
      id: "nonqualifying_sports",
      label: "Excluded: Other Sports Formats / Non-Singles (Not Eligible)",
      group: "excluded",
      eligible: false,
      suggestedBaseCategory: "sports",
      note: "In Sports Cards, only the 7 named Singles subcategories qualify. All other sports formats pay full commission."
    },
    nonqualifying_other: {
      id: "nonqualifying_other",
      label: "Excluded: Other Non-Qualifying Category / Apparel / Electronics (Not Eligible)",
      group: "excluded",
      eligible: false,
      suggestedBaseCategory: null,
      note: "Categories not listed in Whatnot's high-value promotion pay full standard commission on the entire item price."
    }
  };

  var WHATNOT_US_PROCESSING = {
    percent: 2.9,
    fixedPerOrder: 0.30,
    highValueThreshold: 1500
  };

  var MARKETPLACE_PRESETS = {
    ebay: {
      id: "ebay",
      label: "eBay US Standard (13.25% + $0.40/order on total buyer payment)",
      commissionRatePct: 13.25,
      processingRatePct: 0, // Included in eBay Managed Payments FVF
      processingFixedPerOrder: 0.40,
      commissionIncludesShippingAndTax: true,
      note: "eBay US most categories: 13.25% Final Value Fee (up to $7,500/item) + $0.40 per order ($0.30 for orders <= $10), calculated on total buyer payment including shipping & tax."
    },
    whatnot: {
      id: "whatnot",
      label: "Whatnot US (Tiered Category Commission + 2.9% + $0.30 processing)",
      commissionRatePct: 8.0,
      processingRatePct: 2.9,
      processingFixedPerOrder: 0.30,
      commissionIncludesShippingAndTax: false,
      note: "Whatnot US: Category & rolling 4-week volume commission on item sale price only, plus separate 2.9% + $0.30 payment processing on total buyer payment (item + buyer shipping + tax)."
    },
    poshmark: {
      id: "poshmark",
      label: "Poshmark US (20% on $15+ sales, or $2.95 flat under $15)",
      commissionRatePct: 20.0,
      processingRatePct: 0,
      processingFixedPerOrder: 0,
      flatFeeUnder15: 2.95,
      commissionIncludesShippingAndTax: false,
      note: "Poshmark US charges $2.95 flat for orders under $15 and 20% for orders $15 and above (payment processing included)."
    },
    mercari: {
      id: "mercari",
      label: "Mercari US (10% flat seller fee)",
      commissionRatePct: 10.0,
      processingRatePct: 0,
      processingFixedPerOrder: 0,
      commissionIncludesShippingAndTax: false,
      note: "Mercari US standard 10% flat selling fee on item price."
    },
    custom: {
      id: "custom",
      label: "Custom Marketplace / Direct Sale",
      commissionRatePct: 10.0,
      processingRatePct: 2.9,
      processingFixedPerOrder: 0.30,
      commissionIncludesShippingAndTax: false,
      note: "Custom fee assumptions entered by the user."
    }
  };

  function toNum(val, fallback) {
    if (val === "" || val === null || val === undefined) return fallback;
    var n = Number(val);
    return Number.isFinite(n) ? n : NaN;
  }

  function round2(n) {
    return Math.round((n + (n >= 0 ? Number.EPSILON : -Number.EPSILON)) * 100) / 100;
  }

  function getWhatnotTierByVolume(fourWeekVolume) {
    var v = toNum(fourWeekVolume, 0);
    if (!Number.isFinite(v) || v < 0) v = 0;
    for (var i = WHATNOT_US_TIERS.length - 1; i >= 0; i--) {
      if (v >= WHATNOT_US_TIERS[i].minSales) return WHATNOT_US_TIERS[i];
    }
    return WHATNOT_US_TIERS[0];
  }

  function getWhatnotHighValuePromoInfo(promoCategoryId, options) {
    var key = promoCategoryId === undefined || promoCategoryId === null || promoCategoryId === ""
      ? "none"
      : String(promoCategoryId);
    var entry = WHATNOT_HIGH_VALUE_PROMO_CATEGORIES[key];
    if (!entry) {
      return null;
    }
    var opts = options || {};
    var eligible = !!entry.eligible;
    var exclusionReason = entry.eligible ? null : entry.note;

    if (opts.isSportsBreak) {
      eligible = false;
      exclusionReason = "Sports breaks are explicitly excluded from the $1,500 high-value reduced commission promotion.";
    } else if (opts.isSurpriseProduct) {
      eligible = false;
      exclusionReason = "Surprise Products are explicitly excluded from the $1,500 high-value reduced commission promotion.";
    }

    return {
      id: entry.id,
      label: entry.label,
      group: entry.group,
      eligible: eligible,
      suggestedBaseCategory: entry.suggestedBaseCategory,
      note: entry.note,
      exclusionReason: exclusionReason,
      threshold: WHATNOT_US_PROCESSING.highValueThreshold
    };
  }

  function getWhatnotCommissionRate(categoryId, tierIdOrVolume, promoCategoryId, promoOptions) {
    if (!categoryId || !WHATNOT_US_CATEGORIES[categoryId]) {
      return null;
    }
    var cat = WHATNOT_US_CATEGORIES[categoryId];
    var tierId;
    if (typeof tierIdOrVolume === "number") {
      if (!Number.isFinite(tierIdOrVolume) || tierIdOrVolume < 0) return null;
      tierId = getWhatnotTierByVolume(tierIdOrVolume).id;
    } else {
      var tKey = tierIdOrVolume || "standard";
      if (cat.rates[tKey] === undefined) return null;
      tierId = tKey;
    }

    var promoInfo = getWhatnotHighValuePromoInfo(promoCategoryId, promoOptions);
    if (!promoInfo) return null;

    return {
      categoryId: cat.id,
      categoryLabel: cat.label,
      tierId: tierId,
      commissionRatePct: cat.rates[tierId],
      processingRatePct: WHATNOT_US_PROCESSING.percent,
      processingFixedPerOrder: WHATNOT_US_PROCESSING.fixedPerOrder,
      highValuePromoId: promoInfo.id,
      highValuePromoLabel: promoInfo.label,
      highValueCapEligible: promoInfo.eligible,
      highValuePromoNote: promoInfo.exclusionReason || promoInfo.note,
      highValueThreshold: WHATNOT_US_PROCESSING.highValueThreshold
    };
  }

  /**
   * Calculate single-order or multi-order Whatnot US seller fees accurately.
   * Base commission vertical (`categoryId`) and high-value promotion eligibility
   * (`highValuePromoCategory`) are validated and evaluated independently.
   */
  function calculateWhatnotOrderFees(params) {
    var p = params || {};
    var errors = [];
    var itemPrice = toNum(p.itemPrice, 0);
    var quantity = toNum(p.quantity, 1);
    var buyerShippingPerOrder = toNum(p.buyerShippingPerOrder, 0);
    var sellerShippingCostPerOrder = toNum(p.sellerShippingCostPerOrder, 0);
    var buyerTaxRatePct = toNum(p.buyerTaxRatePct, 0);
    var cogsPerOrder = toNum(p.cogsPerOrder, 0);

    if (!Number.isFinite(itemPrice) || itemPrice < 0) errors.push("Item sale price must be 0 or greater.");
    if (!Number.isFinite(quantity) || quantity < 1 || Math.floor(quantity) !== quantity) errors.push("Order count must be a whole number of at least 1.");
    if (!Number.isFinite(buyerShippingPerOrder) || buyerShippingPerOrder < 0) errors.push("Buyer-paid shipping must be 0 or greater.");
    if (!Number.isFinite(sellerShippingCostPerOrder) || sellerShippingCostPerOrder < 0) errors.push("Seller-paid shipping cost must be 0 or greater.");
    if (!Number.isFinite(buyerTaxRatePct) || buyerTaxRatePct < 0 || buyerTaxRatePct > 25) errors.push("Sales tax rate must be between 0% and 25%.");
    if (!Number.isFinite(cogsPerOrder) || cogsPerOrder < 0) errors.push("Item cost (COGS) must be 0 or greater.");

    if (!p.categoryId || !WHATNOT_US_CATEGORIES[p.categoryId]) {
      errors.push("Valid Whatnot US base commission category is required (standard, sports, tcg, fashion, collectibles, or coins).");
    }

    var tierInput = p.tierId !== undefined && p.tierId !== "" ? p.tierId : "standard";
    if (typeof tierInput === "number") {
      if (!Number.isFinite(tierInput) || tierInput < 0) {
        errors.push("Rolling 4-week sales volume must be 0 or greater.");
      }
    } else if (!WHATNOT_US_CATEGORIES.standard.rates.hasOwnProperty(tierInput)) {
      errors.push("Invalid Whatnot US 4-week sales tier.");
    }

    var promoId = p.highValuePromoCategory !== undefined && p.highValuePromoCategory !== ""
      ? p.highValuePromoCategory
      : "none";
    if (!WHATNOT_HIGH_VALUE_PROMO_CATEGORIES[promoId]) {
      errors.push("Invalid Whatnot high-value promotion category or format.");
    }

    if (errors.length > 0) {
      return { valid: false, errors: errors };
    }

    var rateInfo = getWhatnotCommissionRate(p.categoryId, tierInput, promoId, {
      isSportsBreak: !!p.isSportsBreak,
      isSurpriseProduct: !!p.isSurpriseProduct
    });

    var highValueCapApplied = !!(rateInfo.highValueCapEligible && itemPrice > rateInfo.highValueThreshold);
    var commissionableItemPrice = highValueCapApplied ? rateInfo.highValueThreshold : itemPrice;
    var zeroCommissionPortionPerOrder = highValueCapApplied ? (itemPrice - rateInfo.highValueThreshold) : 0;

    // Commission applies ONLY to item sale price (up to $1,500 when promo-eligible); never shipping or tax
    var commissionPerOrder = commissionableItemPrice * (rateInfo.commissionRatePct / 100);
    // Tax applies to item + buyer shipping (standard US marketplace facilitation assumption)
    var taxPerOrder = (itemPrice + buyerShippingPerOrder) * (buyerTaxRatePct / 100);
    // Payment processing applies to TOTAL buyer payment (item + buyer shipping + tax) regardless of promo cap
    var totalBuyerPaymentPerOrder = itemPrice + buyerShippingPerOrder + taxPerOrder;
    var processingPerOrder = (itemPrice > 0 || buyerShippingPerOrder > 0)
      ? (totalBuyerPaymentPerOrder * (rateInfo.processingRatePct / 100) + rateInfo.processingFixedPerOrder)
      : 0;

    var grossRevenue = itemPrice * quantity;
    var totalCommission = commissionPerOrder * quantity;
    var totalProcessing = processingPerOrder * quantity;
    var totalFees = totalCommission + totalProcessing;
    var totalSellerShipping = sellerShippingCostPerOrder * quantity;
    var netProceeds = grossRevenue - totalFees - totalSellerShipping;
    var totalCogs = cogsPerOrder * quantity;
    var profit = netProceeds - totalCogs;
    var roiPct = totalCogs > 0 ? (profit / totalCogs) * 100 : null;
    var profitMarginPct = grossRevenue > 0 ? (profit / grossRevenue) * 100 : null;
    var effectiveFeeRatePct = grossRevenue > 0 ? (totalFees / grossRevenue) * 100 : 0;
    var promoCommissionSavings = zeroCommissionPortionPerOrder * (rateInfo.commissionRatePct / 100) * quantity;

    return {
      valid: true,
      errors: [],
      metadata: FEE_METADATA,
      rateInfo: rateInfo,
      commissionableItemPricePerOrder: round2(commissionableItemPrice),
      zeroCommissionPortionPerOrder: round2(zeroCommissionPortionPerOrder),
      promoCommissionSavings: round2(promoCommissionSavings),
      totalBuyerPaymentPerOrder: round2(totalBuyerPaymentPerOrder),
      grossRevenue: round2(grossRevenue),
      commissionFee: round2(totalCommission),
      paymentProcessingFee: round2(totalProcessing),
      totalPlatformFees: round2(totalFees),
      effectiveFeeRatePct: round2(effectiveFeeRatePct),
      sellerShippingCost: round2(totalSellerShipping),
      netProceeds: round2(netProceeds),
      totalInvestedCapital: round2(totalCogs),
      profit: round2(profit),
      roiPct: roiPct === null ? null : round2(roiPct),
      profitMarginPct: profitMarginPct === null ? null : round2(profitMarginPct),
      highValueCapEligible: rateInfo.highValueCapEligible,
      highValueCapApplied: highValueCapApplied
    };
  }

  /**
   * Consistent Liquidation Pallet & Reseller Financial Model
   *
   * Formulas (no double counting):
   *   Expected Gross Resale = (totalMsrp * recoveryRatePct/100) or explicit grossResaleRevenue
   *   Damage & Loss = Expected Gross Resale * (damageLossPct/100)
   *   Unsold Inventory = (Expected Gross Resale - Damage & Loss) * (unsoldInventoryPct/100)
   *   Realized Gross Revenue = Expected Gross Resale - Damage & Loss - Unsold Inventory
   *   Marketplace Commission = commission on Realized Gross Revenue (or + buyer shipping & tax for eBay)
   *   Payment Processing = (Realized Gross Revenue + buyerPaidShipping + buyerTax) * processingRatePct/100 + orders * processingFixedPerOrder
   *   Net Proceeds = Realized Gross Revenue - Marketplace Commission - Payment Processing - sellerShippingCost
   *   Buyer's Premium = purchaseBid * (buyersPremiumPct/100)
   *   Other Acquisition Costs = freightCost + otherAcquisitionCosts
   *   Total Invested Capital = purchaseBid + Buyer's Premium + Other Acquisition Costs
   *   Profit = Net Proceeds - Total Invested Capital
   *   ROI = Profit / Total Invested Capital
   *   Profit Margin = Profit / Realized Gross Revenue
   *   Maximum Bid (for target ROI r):
   *     When buyersPremiumPct = 0:  MaxBid = Net Proceeds / (1 + r) - Other Acquisition Costs
   *     When buyersPremiumPct = p:  MaxBid = (Net Proceeds / (1 + r) - Other Acquisition Costs) / (1 + p)
   */
  function calculatePalletMetrics(raw) {
    var p = raw || {};
    var errors = [];

    var useDirectGross = p.grossResaleRevenue !== undefined && p.grossResaleRevenue !== null && p.grossResaleRevenue !== "";
    var totalMsrp = toNum(p.totalMsrp, 0);
    var recoveryRatePct = toNum(p.recoveryRatePct, 35);
    var directGross = useDirectGross ? toNum(p.grossResaleRevenue, 0) : null;
    var damageLossPct = toNum(p.damageLossPct, 0);
    var unsoldInventoryPct = toNum(p.unsoldInventoryPct, 0);
    var marketplace = p.marketplace || "ebay";
    var estimatedOrders = toNum(p.estimatedOrders, 0);
    var buyerPaidShipping = toNum(p.buyerPaidShipping, 0);
    var buyerTaxRatePct = toNum(p.buyerTaxRatePct, 0);
    var sellerShippingCost = toNum(p.sellerShippingCost, 0);
    var purchaseBid = toNum(p.purchaseBid, 0);
    var buyersPremiumPct = toNum(p.buyersPremiumPct, 0);
    var freightCost = toNum(p.freightCost, 0);
    var otherAcquisitionCosts = toNum(p.otherAcquisitionCosts, 0);
    var targetRoiPct = toNum(p.targetRoiPct, 100);

    // Validation
    if (useDirectGross) {
      if (!Number.isFinite(directGross) || directGross < 0) errors.push("Gross resale revenue must be 0 or greater.");
    } else {
      if (!Number.isFinite(totalMsrp) || totalMsrp < 0) errors.push("Manifest MSRP must be 0 or greater.");
      if (!Number.isFinite(recoveryRatePct) || recoveryRatePct < 0 || recoveryRatePct > 200) errors.push("Resale recovery % must be between 0% and 200%.");
    }
    if (!Number.isFinite(damageLossPct) || damageLossPct < 0 || damageLossPct > 100) errors.push("Damage/loss allowance must be between 0% and 100%.");
    if (!Number.isFinite(unsoldInventoryPct) || unsoldInventoryPct < 0 || unsoldInventoryPct > 100) errors.push("Unsold inventory % must be between 0% and 100%.");
    if (!Number.isFinite(estimatedOrders) || estimatedOrders < 0) errors.push("Estimated orders must be 0 or greater.");
    if (!Number.isFinite(buyerPaidShipping) || buyerPaidShipping < 0) errors.push("Buyer-paid shipping must be 0 or greater.");
    if (!Number.isFinite(buyerTaxRatePct) || buyerTaxRatePct < 0 || buyerTaxRatePct > 25) errors.push("Buyer tax rate must be between 0% and 25%.");
    if (!Number.isFinite(sellerShippingCost) || sellerShippingCost < 0) errors.push("Seller shipping cost must be 0 or greater.");
    if (!Number.isFinite(purchaseBid) || purchaseBid < 0) errors.push("Purchase bid must be 0 or greater.");
    if (!Number.isFinite(buyersPremiumPct) || buyersPremiumPct < 0 || buyersPremiumPct > 100) errors.push("Buyer's premium % must be between 0% and 100%.");
    if (!Number.isFinite(freightCost) || freightCost < 0) errors.push("Freight cost must be 0 or greater.");
    if (!Number.isFinite(otherAcquisitionCosts) || otherAcquisitionCosts < 0) errors.push("Other acquisition costs must be 0 or greater.");
    if (!Number.isFinite(targetRoiPct) || targetRoiPct < 0 || targetRoiPct > 1000) errors.push("Target ROI % must be between 0% and 1000%.");

    // Resolve fee rates
    var commissionRatePct, processingRatePct, processingFixedPerOrder, commissionIncludesShippingAndTax = false, feeSummary = "";
    if (marketplace === "whatnot") {
      var wn = getWhatnotCommissionRate(p.whatnotCategory || "standard", p.whatnotTier || "standard", "none");
      if (!wn) {
        errors.push("Invalid Whatnot category or tier selection.");
      } else {
        commissionRatePct = p.commissionRatePct !== undefined && p.commissionRatePct !== "" ? toNum(p.commissionRatePct, wn.commissionRatePct) : wn.commissionRatePct;
        processingRatePct = p.processingRatePct !== undefined && p.processingRatePct !== "" ? toNum(p.processingRatePct, wn.processingRatePct) : wn.processingRatePct;
        processingFixedPerOrder = p.processingFixedPerOrder !== undefined && p.processingFixedPerOrder !== "" ? toNum(p.processingFixedPerOrder, wn.processingFixedPerOrder) : wn.processingFixedPerOrder;
        feeSummary = "Whatnot US (" + wn.categoryLabel + ", " + commissionRatePct + "% commission on item price + " + processingRatePct + "% + $" + processingFixedPerOrder.toFixed(2) + "/order processing)";
      }
    } else if (MARKETPLACE_PRESETS[marketplace] && marketplace !== "custom") {
      var preset = MARKETPLACE_PRESETS[marketplace];
      commissionRatePct = p.commissionRatePct !== undefined && p.commissionRatePct !== "" ? toNum(p.commissionRatePct, preset.commissionRatePct) : preset.commissionRatePct;
      processingRatePct = p.processingRatePct !== undefined && p.processingRatePct !== "" ? toNum(p.processingRatePct, preset.processingRatePct) : preset.processingRatePct;
      processingFixedPerOrder = p.processingFixedPerOrder !== undefined && p.processingFixedPerOrder !== "" ? toNum(p.processingFixedPerOrder, preset.processingFixedPerOrder) : preset.processingFixedPerOrder;
      commissionIncludesShippingAndTax = !!preset.commissionIncludesShippingAndTax;
      feeSummary = preset.label;
    } else {
      commissionRatePct = toNum(p.commissionRatePct, 10);
      processingRatePct = toNum(p.processingRatePct, 2.9);
      processingFixedPerOrder = toNum(p.processingFixedPerOrder, 0.30);
      feeSummary = "Custom (" + commissionRatePct + "% commission + " + processingRatePct + "% + $" + processingFixedPerOrder.toFixed(2) + "/order processing)";
    }

    if (errors.length === 0) {
      if (!Number.isFinite(commissionRatePct) || commissionRatePct < 0 || commissionRatePct > 100) errors.push("Marketplace commission % must be between 0% and 100%.");
      if (!Number.isFinite(processingRatePct) || processingRatePct < 0 || processingRatePct > 100) errors.push("Payment processing % must be between 0% and 100%.");
      if (!Number.isFinite(processingFixedPerOrder) || processingFixedPerOrder < 0) errors.push("Per-order fixed fee must be 0 or greater.");
    }

    if (errors.length > 0) {
      return { valid: false, errors: errors };
    }

    // Revenue & loss cascade
    var grossPotentialResale = useDirectGross ? directGross : (totalMsrp * (recoveryRatePct / 100));
    var damageLossAmount = grossPotentialResale * (damageLossPct / 100);
    var afterDamageResale = grossPotentialResale - damageLossAmount;
    var unsoldInventoryAmount = afterDamageResale * (unsoldInventoryPct / 100);
    var grossResaleRevenue = afterDamageResale - unsoldInventoryAmount;

    // Marketplace & payment fees
    var estimatedBuyerTax = (grossResaleRevenue + buyerPaidShipping) * (buyerTaxRatePct / 100);
    var totalBuyerPayment = grossResaleRevenue + buyerPaidShipping + estimatedBuyerTax;

    var marketplaceCommission;
    if (marketplace === "poshmark" && estimatedOrders > 0 && (grossResaleRevenue / estimatedOrders) < 15 && grossResaleRevenue > 0) {
      marketplaceCommission = estimatedOrders * 2.95;
    } else {
      var commissionBase = commissionIncludesShippingAndTax ? totalBuyerPayment : grossResaleRevenue;
      marketplaceCommission = commissionBase * (commissionRatePct / 100);
    }

    var fixedOrderFees = grossResaleRevenue > 0 ? (estimatedOrders * processingFixedPerOrder) : 0;
    var paymentProcessingFee = grossResaleRevenue > 0
      ? (totalBuyerPayment * (processingRatePct / 100) + fixedOrderFees)
      : 0;
    if (marketplace === "ebay" && grossResaleRevenue > 0) {
      // eBay includes percentage processing in FVF; only per-order fee is separate
      paymentProcessingFee = fixedOrderFees;
    }

    var totalSellingCosts = marketplaceCommission + paymentProcessingFee + sellerShippingCost;
    var netProceeds = grossResaleRevenue - totalSellingCosts;

    // Acquisition & invested capital
    var buyersPremiumAmount = purchaseBid * (buyersPremiumPct / 100);
    var otherAcquisitionTotal = freightCost + otherAcquisitionCosts;
    var totalInvestedCapital = purchaseBid + buyersPremiumAmount + otherAcquisitionTotal;

    // Profit, ROI & Margin
    var profit = netProceeds - totalInvestedCapital;
    var roi = totalInvestedCapital > 0 ? (profit / totalInvestedCapital) : null;
    var roiPct = roi === null ? null : roi * 100;
    var profitMargin = grossResaleRevenue > 0 ? (profit / grossResaleRevenue) : null;
    var profitMarginPct = profitMargin === null ? null : profitMargin * 100;

    // Maximum Purchase Bid for Target ROI r:
    // MaxTotalCapital = NetProceeds / (1 + r)
    // MaxBid * (1 + bp) + OtherAcquisitionTotal = MaxTotalCapital
    // MaxBid = (NetProceeds / (1 + r) - OtherAcquisitionTotal) / (1 + bp)
    var r = targetRoiPct / 100;
    var bp = buyersPremiumPct / 100;
    var maxTotalCapitalForTargetRoi = netProceeds / (1 + r);
    var rawMaxBid = (maxTotalCapitalForTargetRoi - otherAcquisitionTotal) / (1 + bp);
    var maxBid = Math.max(0, rawMaxBid);
    var isTargetRoiAchievable = rawMaxBid > 0;

    return {
      valid: true,
      errors: [],
      metadata: FEE_METADATA,
      feeSummary: feeSummary,
      // Revenue cascade
      grossPotentialResale: round2(grossPotentialResale),
      damageLossAmount: round2(damageLossAmount),
      unsoldInventoryAmount: round2(unsoldInventoryAmount),
      grossResaleRevenue: round2(grossResaleRevenue),
      // Selling expenses
      marketplaceCommission: round2(marketplaceCommission),
      paymentProcessingFee: round2(paymentProcessingFee),
      sellerShippingCost: round2(sellerShippingCost),
      totalSellingCosts: round2(totalSellingCosts),
      netProceeds: round2(netProceeds),
      // Acquisition & capital
      purchaseBid: round2(purchaseBid),
      buyersPremiumAmount: round2(buyersPremiumAmount),
      freightCost: round2(freightCost),
      otherAcquisitionCosts: round2(otherAcquisitionCosts),
      otherAcquisitionTotal: round2(otherAcquisitionTotal),
      totalInvestedCapital: round2(totalInvestedCapital),
      // Profitability
      profit: round2(profit),
      roi: roi === null ? null : Math.round(roi * 10000) / 10000,
      roiPct: roiPct === null ? null : round2(roiPct),
      profitMarginPct: profitMarginPct === null ? null : round2(profitMarginPct),
      // Target ROI max bid
      targetRoiPct: round2(targetRoiPct),
      maxTotalCapitalForTargetRoi: round2(Math.max(0, maxTotalCapitalForTargetRoi)),
      rawMaxBid: round2(rawMaxBid),
      maxBid: round2(maxBid),
      isTargetRoiAchievable: isTargetRoiAchievable,
      // Breakdown rates used
      commissionRatePct: commissionRatePct,
      processingRatePct: processingRatePct,
      processingFixedPerOrder: processingFixedPerOrder
    };
  }

  /**
   * Compare all major marketplaces side-by-side for the same sale inputs.
   */
  function compareMarketplaces(params) {
    var channels = [
      { id: "whatnot", name: "Whatnot US (Selected Category & Tier)" },
      { id: "ebay", name: "eBay US Standard (13.25% + $0.40/order)" },
      { id: "poshmark", name: "Poshmark US (20% or $2.95 under $15)" },
      { id: "mercari", name: "Mercari US (10% flat)" }
    ];
    return channels.map(function (ch) {
      var res = calculatePalletMetrics(Object.assign({}, params, { marketplace: ch.id }));
      return Object.assign({ channelId: ch.id, channelName: ch.name }, res);
    });
  }

  function formatCurrency(val) {
    if (val === null || val === undefined || !Number.isFinite(val)) return "—";
    var sign = val < 0 ? "-" : "";
    return sign + "$" + Math.abs(val).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  }

  function formatSignedCurrency(val) {
    if (val === null || val === undefined || !Number.isFinite(val)) return "—";
    var sign = val > 0 ? "+" : (val < 0 ? "-" : "");
    return sign + "$" + Math.abs(val).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  }

  function formatPct(val) {
    if (val === null || val === undefined || !Number.isFinite(val)) return "N/A";
    var rounded = Math.round((val + (val >= 0 ? Number.EPSILON : -Number.EPSILON)) * 10) / 10;
    return rounded.toFixed(1) + "%";
  }

  return {
    FEE_METADATA: FEE_METADATA,
    WHATNOT_US_TIERS: WHATNOT_US_TIERS,
    WHATNOT_US_CATEGORIES: WHATNOT_US_CATEGORIES,
    WHATNOT_HIGH_VALUE_PROMO_CATEGORIES: WHATNOT_HIGH_VALUE_PROMO_CATEGORIES,
    WHATNOT_US_PROCESSING: WHATNOT_US_PROCESSING,
    MARKETPLACE_PRESETS: MARKETPLACE_PRESETS,
    getWhatnotTierByVolume: getWhatnotTierByVolume,
    getWhatnotHighValuePromoInfo: getWhatnotHighValuePromoInfo,
    getWhatnotCommissionRate: getWhatnotCommissionRate,
    calculateWhatnotOrderFees: calculateWhatnotOrderFees,
    calculatePalletMetrics: calculatePalletMetrics,
    compareMarketplaces: compareMarketplaces,
    formatCurrency: formatCurrency,
    formatSignedCurrency: formatSignedCurrency,
    formatPct: formatPct
  };
});

// ============================================================================
// MV3 Extension Popup Controller (Zero external requests, localStorage only)
// ============================================================================
(function (root) {
  "use strict";

  var STORAGE_KEY = "apex_pallet_max_bid_mv3_v1";
  var DEFAULTS = {
    totalMsrp: 5000,
    recoveryRatePct: 35,
    damageLossPct: 10,
    unsoldInventoryPct: 5,
    marketplace: "ebay",
    whatnotCategory: "standard",
    whatnotTier: "standard",
    customComm: 10,
    customProc: 2.9,
    estimatedOrders: 35,
    sellerShippingCost: 0,
    freightCost: 220,
    buyersPremiumPct: 10,
    otherAcquisitionCosts: 0,
    purchaseBid: 400,
    targetRoiPct: 100
  };

  function getEngine() {
    if (typeof module === "object" && module.exports && typeof module.exports.calculatePalletMetrics === "function") {
      return module.exports;
    }
    return root.ApexFinance;
  }

  function initPopup() {
    if (typeof document === "undefined") return;
    var F = getEngine();
    if (!F) return;

    function byId(id) { return document.getElementById(id); }

    var fields = {
      totalMsrp: byId("inp_msrp"),
      recoveryRatePct: byId("inp_recov"),
      damageLossPct: byId("inp_damage"),
      unsoldInventoryPct: byId("inp_unsold"),
      marketplace: byId("inp_channel"),
      whatnotCategory: byId("inp_wn_cat"),
      whatnotTier: byId("inp_wn_tier"),
      customComm: byId("inp_custom_comm"),
      customProc: byId("inp_custom_proc"),
      estimatedOrders: byId("inp_orders"),
      sellerShippingCost: byId("inp_seller_ship"),
      freightCost: byId("inp_freight"),
      buyersPremiumPct: byId("inp_bp"),
      otherAcquisitionCosts: byId("inp_other_acq"),
      purchaseBid: byId("inp_bid"),
      targetRoiPct: byId("inp_target_roi")
    };

    if (!fields.totalMsrp) return;

    // Populate Whatnot selects from verbatim engine tables
    Object.keys(F.WHATNOT_US_CATEGORIES).forEach(function (k) {
      var c = F.WHATNOT_US_CATEGORIES[k];
      var opt = document.createElement("option");
      opt.value = c.id;
      opt.textContent = c.label + " (" + c.rates.standard + "% std)";
      fields.whatnotCategory.appendChild(opt);
    });
    F.WHATNOT_US_TIERS.forEach(function (t) {
      var opt = document.createElement("option");
      opt.value = t.id;
      opt.textContent = t.label;
      fields.whatnotTier.appendChild(opt);
    });

    function applyState(st) {
      Object.keys(DEFAULTS).forEach(function (k) {
        if (fields[k]) {
          fields[k].value = st[k] !== undefined && st[k] !== null ? String(st[k]) : String(DEFAULTS[k]);
        }
      });
    }

    function readState() {
      var st = {};
      Object.keys(DEFAULTS).forEach(function (k) {
        st[k] = fields[k] ? fields[k].value : DEFAULTS[k];
      });
      return st;
    }

    function loadSavedState() {
      try {
        var raw = window.localStorage.getItem(STORAGE_KEY);
        if (raw) {
          var parsed = JSON.parse(raw);
          if (parsed && typeof parsed === "object") {
            return Object.assign({}, DEFAULTS, parsed);
          }
        }
      } catch (e) {
        // Ignore storage errors
      }
      return Object.assign({}, DEFAULTS);
    }

    function saveState(st) {
      try {
        window.localStorage.setItem(STORAGE_KEY, JSON.stringify(st));
      } catch (e) {
        // Ignore storage errors
      }
    }

    function toggleConditionalFields() {
      var ch = fields.marketplace.value;
      byId("wrap_wn_cat").hidden = ch !== "whatnot";
      byId("wrap_wn_tier").hidden = ch !== "whatnot";
      byId("wrap_custom_comm").hidden = ch !== "custom";
      byId("wrap_custom_proc").hidden = ch !== "custom";
    }

    function renderBreakdownRow(label, amountText, rowClass) {
      var tr = document.createElement("tr");
      if (rowClass) tr.className = rowClass;
      var tdL = document.createElement("td");
      tdL.textContent = label;
      var tdR = document.createElement("td");
      tdR.className = "num";
      tdR.textContent = amountText;
      tr.appendChild(tdL);
      tr.appendChild(tdR);
      return tr;
    }

    function compute(persist) {
      toggleConditionalFields();
      var st = readState();
      if (persist) saveState(st);

      var params = {
        totalMsrp: st.totalMsrp,
        recoveryRatePct: st.recoveryRatePct,
        damageLossPct: st.damageLossPct,
        unsoldInventoryPct: st.unsoldInventoryPct,
        marketplace: st.marketplace,
        whatnotCategory: st.whatnotCategory,
        whatnotTier: st.whatnotTier,
        estimatedOrders: st.estimatedOrders,
        sellerShippingCost: st.sellerShippingCost,
        freightCost: st.freightCost,
        buyersPremiumPct: st.buyersPremiumPct,
        otherAcquisitionCosts: st.otherAcquisitionCosts,
        purchaseBid: st.purchaseBid,
        targetRoiPct: st.targetRoiPct
      };
      if (st.marketplace === "custom") {
        params.commissionRatePct = st.customComm;
        params.processingRatePct = st.customProc;
        params.processingFixedPerOrder = 0.30;
      }

      var r = F.calculatePalletMetrics(params);
      var errBox = byId("err_box");
      var outMax = byId("out_maxbid");
      var outMaxNote = byId("out_maxbid_note");
      var outNet = byId("out_net");
      var outFeesNote = byId("out_fees_note");
      var outProfit = byId("out_profit");
      var outCapNote = byId("out_capital_note");
      var outRoi = byId("out_roi");
      var outMargin = byId("out_margin");
      var tb = byId("out_breakdown");

      if (!r.valid) {
        errBox.textContent = "Please check inputs: " + r.errors.join(" ");
        errBox.hidden = false;
        outMax.textContent = "—";
        outNet.textContent = "—";
        outProfit.textContent = "—";
        outRoi.textContent = "—";
        return;
      }

      errBox.hidden = true;
      outMax.textContent = F.formatCurrency(r.maxBid);
      outMax.className = "ext-kpi-val " + (r.isTargetRoiAchievable ? "warn" : "neg");
      outMaxNote.textContent = r.isTargetRoiAchievable
        ? ("For " + r.targetRoiPct + "% target ROI")
        : ("Target " + r.targetRoiPct + "% ROI not achievable");

      outNet.textContent = F.formatCurrency(r.netProceeds);
      outFeesNote.textContent = "Fees + ship: " + F.formatCurrency(r.totalSellingCosts);

      outProfit.textContent = F.formatSignedCurrency(r.profit);
      outProfit.className = "ext-kpi-val " + (r.profit >= 0 ? "pos" : "neg");
      outCapNote.textContent = "Capital: " + F.formatCurrency(r.totalInvestedCapital);

      outRoi.textContent = F.formatPct(r.roiPct);
      outRoi.className = "ext-kpi-val " + (r.roiPct !== null && r.roiPct >= 0 ? "pos" : "neg");
      outMargin.textContent = "Margin: " + F.formatPct(r.profitMarginPct);

      while (tb.firstChild) tb.removeChild(tb.firstChild);
      tb.appendChild(renderBreakdownRow("Gross Potential Resale", F.formatCurrency(r.grossPotentialResale)));
      tb.appendChild(renderBreakdownRow("Less: Damage / Salvage (" + st.damageLossPct + "%)", "−" + F.formatCurrency(r.damageLossAmount)));
      tb.appendChild(renderBreakdownRow("Less: Unsold Allowance (" + st.unsoldInventoryPct + "%)", "−" + F.formatCurrency(r.unsoldInventoryAmount)));
      tb.appendChild(renderBreakdownRow("Realized Gross Resale Revenue", F.formatCurrency(r.grossResaleRevenue), "em"));
      tb.appendChild(renderBreakdownRow("Less: Marketplace Commission (" + r.commissionRatePct + "%)", "−" + F.formatCurrency(r.marketplaceCommission)));
      tb.appendChild(renderBreakdownRow("Less: Processing / Per-Order Fees", "−" + F.formatCurrency(r.paymentProcessingFee)));
      tb.appendChild(renderBreakdownRow("Less: Seller Outbound Shipping", "−" + F.formatCurrency(r.sellerShippingCost)));
      tb.appendChild(renderBreakdownRow("Net Proceeds", F.formatCurrency(r.netProceeds), "em"));
      tb.appendChild(renderBreakdownRow("Planned Bid + Buyer's Prem (" + st.buyersPremiumPct + "%)", F.formatCurrency(r.purchaseBid + r.buyersPremiumAmount)));
      tb.appendChild(renderBreakdownRow("Inbound Freight + Other Acq.", F.formatCurrency(r.otherAcquisitionTotal)));
      tb.appendChild(renderBreakdownRow("Total Invested Capital", F.formatCurrency(r.totalInvestedCapital), "em"));
      tb.appendChild(renderBreakdownRow("Estimated Profit (At Planned Bid)", F.formatSignedCurrency(r.profit), "em"));
      tb.appendChild(renderBreakdownRow("Max Safe Bid (" + r.targetRoiPct + "% Target ROI)", F.formatCurrency(r.maxBid), "em-bid"));
    }

    // Tabs
    var tabInputs = byId("tab_inputs");
    var tabBreakdown = byId("tab_breakdown");
    var panelInputs = byId("panel_inputs");
    var panelBreakdown = byId("panel_breakdown");

    function activateTab(which) {
      var isInputs = which === "inputs";
      tabInputs.classList.toggle("active", isInputs);
      tabInputs.setAttribute("aria-selected", isInputs ? "true" : "false");
      tabBreakdown.classList.toggle("active", !isInputs);
      tabBreakdown.setAttribute("aria-selected", !isInputs ? "true" : "false");
      panelInputs.hidden = !isInputs;
      panelBreakdown.hidden = isInputs;
    }

    tabInputs.addEventListener("click", function () { activateTab("inputs"); });
    tabBreakdown.addEventListener("click", function () { activateTab("breakdown"); });

    // Inputs listeners
    Object.keys(fields).forEach(function (k) {
      if (!fields[k]) return;
      fields[k].addEventListener("input", function () { compute(true); });
      fields[k].addEventListener("change", function () { compute(true); });
    });

    // Reset button
    byId("btn_reset").addEventListener("click", function () {
      applyState(DEFAULTS);
      saveState(DEFAULTS);
      compute(false);
    });

    applyState(loadSavedState());
    compute(false);
  }

  if (typeof document !== "undefined") {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", initPopup);
    } else {
      initPopup();
    }
  }

  if (typeof module === "object" && module.exports) {
    module.exports.DEFAULTS = DEFAULTS;
  }
})(typeof self !== "undefined" ? self : this);
