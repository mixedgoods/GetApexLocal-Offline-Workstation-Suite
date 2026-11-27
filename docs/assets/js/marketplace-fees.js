/**
 * GetApexLocal.com — Central Marketplace Fee Schedule & Pallet Financial Engine
 * Single source of truth for all calculators across homepage, /free, /tools/*, /embed/*, and product pages.
 *
 * Official Whatnot US Seller Fees reference:
 *   https://help.whatnot.com/hc/en-us/articles/4847069165965-Whatnot-seller-fees
 * Country: United States (USD)
 * Schedule verified: November 2026 (Rolling 4-Week Tiered Commission Model)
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
    effectiveDate: "2026-11-01",
    lastVerified: "2026-11-27",
    whatnotSourceUrl: "https://help.whatnot.com/hc/en-us/articles/4847069165965-Whatnot-seller-fees",
    notes: "Rates reflect US seller fee schedules. Always confirm your active rate card inside Seller Hub before listing or bidding."
  };

  /**
   * Official Whatnot US Rolling 4-Week Sales Volume Tiers & Category Commission Rates (%)
   * Commission applies ONLY to the item's final sale price (GMV), NOT buyer-paid shipping or sales tax.
   * Payment processing (2.9% + $0.30/order) is separate and applies to TOTAL buyer payment (item + buyer shipping + tax).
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
      label: "General / Electronics / Home / Liquidation (Other)",
      highValueCapEligible: false,
      rates: { standard: 8.0, tier1: 7.0, tier2: 6.5, tier3: 5.5, tier4: 4.0, tier5: 4.0, tier6: 4.0 }
    },
    sports: {
      id: "sports",
      label: "Sports Cards & Memorabilia",
      highValueCapEligible: true,
      rates: { standard: 8.0, tier1: 7.75, tier2: 7.5, tier3: 7.25, tier4: 7.0, tier5: 6.75, tier6: 6.5 }
    },
    tcg: {
      id: "tcg",
      label: "Trading Card Games (TCG)",
      highValueCapEligible: true,
      rates: { standard: 8.0, tier1: 7.75, tier2: 7.5, tier3: 7.25, tier4: 7.0, tier5: 6.75, tier6: 6.5 }
    },
    fashion: {
      id: "fashion",
      label: "Fashion, Sneakers, Bags & Jewelry",
      highValueCapEligible: true,
      rates: { standard: 8.0, tier1: 7.0, tier2: 6.5, tier3: 5.5, tier4: 5.0, tier5: 4.5, tier6: 4.5 }
    },
    collectibles: {
      id: "collectibles",
      label: "Comics, Toys & Other Collectibles",
      highValueCapEligible: true,
      rates: { standard: 8.0, tier1: 7.25, tier2: 6.5, tier3: 6.0, tier4: 5.0, tier5: 5.0, tier6: 5.0 }
    },
    coins: {
      id: "coins",
      label: "Coins & Money",
      highValueCapEligible: true,
      rates: { standard: 4.0, tier1: 3.9, tier2: 3.8, tier3: 3.7, tier4: 3.6, tier5: 3.55, tier6: 3.5 }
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
    return Math.round((n + Number.EPSILON) * 100) / 100;
  }

  function getWhatnotTierByVolume(fourWeekVolume) {
    var v = toNum(fourWeekVolume, 0);
    if (!Number.isFinite(v) || v < 0) v = 0;
    for (var i = WHATNOT_US_TIERS.length - 1; i >= 0; i--) {
      if (v >= WHATNOT_US_TIERS[i].minSales) return WHATNOT_US_TIERS[i];
    }
    return WHATNOT_US_TIERS[0];
  }

  function getWhatnotCommissionRate(categoryId, tierIdOrVolume) {
    var cat = WHATNOT_US_CATEGORIES[categoryId] || WHATNOT_US_CATEGORIES.standard;
    var tierId = typeof tierIdOrVolume === "number"
      ? getWhatnotTierByVolume(tierIdOrVolume).id
      : (cat.rates[tierIdOrVolume] !== undefined ? tierIdOrVolume : "standard");
    return {
      categoryId: cat.id,
      categoryLabel: cat.label,
      tierId: tierId,
      commissionRatePct: cat.rates[tierId],
      processingRatePct: WHATNOT_US_PROCESSING.percent,
      processingFixedPerOrder: WHATNOT_US_PROCESSING.fixedPerOrder,
      highValueCapEligible: cat.highValueCapEligible,
      highValueThreshold: WHATNOT_US_PROCESSING.highValueThreshold
    };
  }

  /**
   * Calculate single-order or multi-order Whatnot US seller fees accurately.
   */
  function calculateWhatnotOrderFees(params) {
    var errors = [];
    var itemPrice = toNum(params.itemPrice, 0);
    var quantity = toNum(params.quantity, 1);
    var buyerShippingPerOrder = toNum(params.buyerShippingPerOrder, 0);
    var sellerShippingCostPerOrder = toNum(params.sellerShippingCostPerOrder, 0);
    var buyerTaxRatePct = toNum(params.buyerTaxRatePct, 0);
    var cogsPerOrder = toNum(params.cogsPerOrder, 0);

    if (!Number.isFinite(itemPrice) || itemPrice < 0) errors.push("Item sale price must be 0 or greater.");
    if (!Number.isFinite(quantity) || quantity < 1) errors.push("Order count must be at least 1.");
    if (!Number.isFinite(buyerShippingPerOrder) || buyerShippingPerOrder < 0) errors.push("Buyer-paid shipping must be 0 or greater.");
    if (!Number.isFinite(sellerShippingCostPerOrder) || sellerShippingCostPerOrder < 0) errors.push("Seller-paid shipping cost must be 0 or greater.");
    if (!Number.isFinite(buyerTaxRatePct) || buyerTaxRatePct < 0 || buyerTaxRatePct > 25) errors.push("Sales tax rate must be between 0% and 25%.");
    if (!Number.isFinite(cogsPerOrder) || cogsPerOrder < 0) errors.push("Item cost (COGS) must be 0 or greater.");

    if (errors.length > 0) {
      return { valid: false, errors: errors };
    }

    var rateInfo = getWhatnotCommissionRate(params.categoryId || "standard", params.tierId || "standard");
    var commissionableItemPrice = itemPrice;
    if (rateInfo.highValueCapEligible && itemPrice > rateInfo.highValueThreshold) {
      commissionableItemPrice = rateInfo.highValueThreshold;
    }

    var commissionPerOrder = commissionableItemPrice * (rateInfo.commissionRatePct / 100);
    var taxPerOrder = (itemPrice + buyerShippingPerOrder) * (buyerTaxRatePct / 100);
    var totalBuyerPaymentPerOrder = itemPrice + buyerShippingPerOrder + taxPerOrder;
    var processingPerOrder = itemPrice > 0 || buyerShippingPerOrder > 0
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

    return {
      valid: true,
      errors: [],
      metadata: FEE_METADATA,
      rateInfo: rateInfo,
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
      highValueCapApplied: rateInfo.highValueCapEligible && itemPrice > rateInfo.highValueThreshold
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
      var wn = getWhatnotCommissionRate(p.whatnotCategory || "standard", p.whatnotTier || "standard");
      commissionRatePct = p.commissionRatePct !== undefined && p.commissionRatePct !== "" ? toNum(p.commissionRatePct, wn.commissionRatePct) : wn.commissionRatePct;
      processingRatePct = p.processingRatePct !== undefined && p.processingRatePct !== "" ? toNum(p.processingRatePct, wn.processingRatePct) : wn.processingRatePct;
      processingFixedPerOrder = p.processingFixedPerOrder !== undefined && p.processingFixedPerOrder !== "" ? toNum(p.processingFixedPerOrder, wn.processingFixedPerOrder) : wn.processingFixedPerOrder;
      feeSummary = "Whatnot US (" + wn.categoryLabel + ", " + commissionRatePct + "% commission on item price + " + processingRatePct + "% + $" + processingFixedPerOrder.toFixed(2) + "/order processing)";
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

    if (!Number.isFinite(commissionRatePct) || commissionRatePct < 0 || commissionRatePct > 100) errors.push("Marketplace commission % must be between 0% and 100%.");
    if (!Number.isFinite(processingRatePct) || processingRatePct < 0 || processingRatePct > 100) errors.push("Payment processing % must be between 0% and 100%.");
    if (!Number.isFinite(processingFixedPerOrder) || processingFixedPerOrder < 0) errors.push("Per-order fixed fee must be 0 or greater.");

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
    WHATNOT_US_PROCESSING: WHATNOT_US_PROCESSING,
    MARKETPLACE_PRESETS: MARKETPLACE_PRESETS,
    getWhatnotTierByVolume: getWhatnotTierByVolume,
    getWhatnotCommissionRate: getWhatnotCommissionRate,
    calculateWhatnotOrderFees: calculateWhatnotOrderFees,
    calculatePalletMetrics: calculatePalletMetrics,
    compareMarketplaces: compareMarketplaces,
    formatCurrency: formatCurrency,
    formatSignedCurrency: formatSignedCurrency,
    formatPct: formatPct
  };
});
