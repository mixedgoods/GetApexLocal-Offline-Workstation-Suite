"use strict";
const assert = require("assert");
const F = require("../docs/assets/js/marketplace-fees.js");

let passed = 0;
function test(name, fn) {
  fn();
  passed++;
  console.log("  PASS:", name);
}

console.log("=== ApexFinance Financial & Whatnot US Fee Comprehensive Regression Suite ===");

// ============================================================================
// PART 1: CORE PALLET FINANCIAL MODEL (PRESERVED & REGRESSION-PROTECTED)
// ============================================================================

test("1. Core pallet formula: 0%, 50%, 100%, 200% target ROI exact round-trip", () => {
  const expectedNetProceeds = 1750 - 1750 * 0.1325; // 1518.125
  const cases = [
    { roi: 0,   expectedMaxBid: expectedNetProceeds / 1.0 - 220 }, // 1298.13
    { roi: 50,  expectedMaxBid: expectedNetProceeds / 1.5 - 220 }, // 792.08
    { roi: 100, expectedMaxBid: expectedNetProceeds / 2.0 - 220 }, // 539.06
    { roi: 200, expectedMaxBid: expectedNetProceeds / 3.0 - 220 }, // 286.04
  ];
  for (const c of cases) {
    const res = F.calculatePalletMetrics({
      totalMsrp: 5000, recoveryRatePct: 35, marketplace: "ebay",
      estimatedOrders: 0, freightCost: 220, purchaseBid: 500, targetRoiPct: c.roi
    });
    assert.strictEqual(res.valid, true);
    assert.strictEqual(res.grossResaleRevenue, 1750);
    assert.strictEqual(res.netProceeds, 1518.13);
    assert.ok(Math.abs(res.maxBid - c.expectedMaxBid) < 0.02, `ROI ${c.roi}%: got ${res.maxBid}, expected ${c.expectedMaxBid}`);
    const verify = F.calculatePalletMetrics({
      totalMsrp: 5000, recoveryRatePct: 35, marketplace: "ebay",
      estimatedOrders: 0, freightCost: 220, purchaseBid: res.maxBid, targetRoiPct: c.roi
    });
    assert.ok(Math.abs(verify.roiPct - c.roi) < 0.05, `Round-trip ROI ${c.roi}%: got ${verify.roiPct}%`);
  }
});

test("2. ROI = Profit / Total Invested Capital (no double counting)", () => {
  const res = F.calculatePalletMetrics({
    totalMsrp: 5000, recoveryRatePct: 35, damageLossPct: 10, unsoldInventoryPct: 10,
    marketplace: "ebay", estimatedOrders: 20, sellerShippingCost: 50,
    purchaseBid: 400, buyersPremiumPct: 10, freightCost: 200, otherAcquisitionCosts: 60,
    targetRoiPct: 100
  });
  assert.strictEqual(res.valid, true);
  assert.strictEqual(res.grossPotentialResale, 1750);
  assert.strictEqual(res.damageLossAmount, 175);
  assert.strictEqual(res.unsoldInventoryAmount, 157.5);
  assert.strictEqual(res.grossResaleRevenue, 1417.5);
  assert.strictEqual(res.buyersPremiumAmount, 40);
  assert.strictEqual(res.otherAcquisitionTotal, 260);
  assert.strictEqual(res.totalInvestedCapital, 700);
  assert.strictEqual(res.netProceeds, 1171.68);
  assert.strictEqual(res.profit, 471.68);
  assert.ok(Math.abs(res.roiPct - 67.38) < 0.05);
  const rt = F.calculatePalletMetrics({
    totalMsrp: 5000, recoveryRatePct: 35, damageLossPct: 10, unsoldInventoryPct: 10,
    marketplace: "ebay", estimatedOrders: 20, sellerShippingCost: 50,
    purchaseBid: res.maxBid, buyersPremiumPct: 10, freightCost: 200, otherAcquisitionCosts: 60,
    targetRoiPct: 100
  });
  assert.ok(Math.abs(rt.roiPct - 100) < 0.05);
});

test("3. Negative profit & unachievable target ROI clamped safely to $0 maxBid", () => {
  const res = F.calculatePalletMetrics({
    totalMsrp: 1000, recoveryRatePct: 20, marketplace: "ebay",
    estimatedOrders: 10, freightCost: 300, purchaseBid: 100, targetRoiPct: 100
  });
  assert.strictEqual(res.valid, true);
  assert.ok(res.profit < 0);
  assert.ok(res.roiPct < 0);
  assert.strictEqual(res.maxBid, 0);
  assert.strictEqual(res.isTargetRoiAchievable, false);
});

test("4. Pallet zero values handled cleanly without NaN or Infinity", () => {
  const res = F.calculatePalletMetrics({
    totalMsrp: 0, recoveryRatePct: 35, marketplace: "whatnot",
    estimatedOrders: 0, freightCost: 0, purchaseBid: 0, targetRoiPct: 100
  });
  assert.strictEqual(res.valid, true);
  assert.strictEqual(res.grossResaleRevenue, 0);
  assert.strictEqual(res.netProceeds, 0);
  assert.strictEqual(res.profit, 0);
  assert.strictEqual(res.roiPct, null);
  assert.strictEqual(res.profitMarginPct, null);
  assert.strictEqual(res.maxBid, 0);
});

test("5. Pallet invalid negative & out-of-range inputs return validation errors", () => {
  const r1 = F.calculatePalletMetrics({ totalMsrp: -500, freightCost: -10, targetRoiPct: -5 });
  assert.strictEqual(r1.valid, false);
  assert.ok(r1.errors.length >= 3);

  const r2 = F.calculatePalletMetrics({ totalMsrp: "abc", damageLossPct: 150 });
  assert.strictEqual(r2.valid, false);
  assert.ok(r2.errors.length >= 2);
});

// ============================================================================
// PART 2: ALL 7 WHATNOT US COMMISSION TIERS x ALL 6 CATEGORIES (42 FIXTURES)
// Official Whatnot US Rate Card (Updated Nov 25, 2026)
// ============================================================================

test("6. All 7 Whatnot US 4-week rolling tiers x all 6 commission verticals match official rate card", () => {
  const expectedMatrix = {
    standard:     { sports: 8.0,  tcg: 8.0,  fashion: 8.0, collectibles: 8.0,  coins: 4.0,  standard: 8.0 },
    tier1:        { sports: 7.75, tcg: 7.75, fashion: 7.0, collectibles: 7.25, coins: 3.9,  standard: 7.0 },
    tier2:        { sports: 7.5,  tcg: 7.5,  fashion: 6.5, collectibles: 6.5,  coins: 3.8,  standard: 6.5 },
    tier3:        { sports: 7.25, tcg: 7.25, fashion: 5.5, collectibles: 6.0,  coins: 3.7,  standard: 5.5 },
    tier4:        { sports: 7.0,  tcg: 7.0,  fashion: 5.0, collectibles: 5.0,  coins: 3.6,  standard: 4.0 },
    tier5:        { sports: 6.75, tcg: 6.75, fashion: 4.5, collectibles: 5.0,  coins: 3.55, standard: 4.0 },
    tier6:        { sports: 6.5,  tcg: 6.5,  fashion: 4.5, collectibles: 5.0,  coins: 3.5,  standard: 4.0 }
  };

  const tierVolumes = {
    standard: [0, 14999.99],
    tier1:    [15000, 34999.99],
    tier2:    [35000, 49999.99],
    tier3:    [50000, 99999.99],
    tier4:    [100000, 249999.99],
    tier5:    [250000, 499999.99],
    tier6:    [500000, 1250000]
  };

  let checked = 0;
  for (const [tierId, catRates] of Object.entries(expectedMatrix)) {
    for (const vol of tierVolumes[tierId]) {
      assert.strictEqual(F.getWhatnotTierByVolume(vol).id, tierId, `Volume $${vol} -> expected ${tierId}`);
    }
    for (const [catId, expectedPct] of Object.entries(catRates)) {
      const rateById = F.getWhatnotCommissionRate(catId, tierId, "none");
      assert.ok(rateById, `Rate lookup failed for ${catId}/${tierId}`);
      assert.strictEqual(rateById.commissionRatePct, expectedPct, `${catId}/${tierId} expected ${expectedPct}%, got ${rateById.commissionRatePct}%`);
      const rateByVol = F.getWhatnotCommissionRate(catId, tierVolumes[tierId][0], "none");
      assert.strictEqual(rateByVol.commissionRatePct, expectedPct, `${catId}/vol ${tierVolumes[tierId][0]} expected ${expectedPct}%`);
      checked++;
    }
  }
  assert.strictEqual(checked, 42, "All 42 tier x category cells verified");
});

// ============================================================================
// PART 3: PAYMENT PROCESSING BASE (2.9% + $0.30 ON TOTAL BUYER PAYMENT)
// ============================================================================

test("7. Whatnot commission excludes shipping & tax; payment processing (2.9% + $0.30) includes both", () => {
  // $100 item, $10 buyer shipping, 8% sales tax ($8.80), total buyer payment = $118.80
  // Commission (Standard Other 8% on item ONLY) = $8.00
  // Processing (2.9% on $118.80 + $0.30) = $3.4452 + $0.30 = $3.7452 -> $3.75
  const ord = F.calculateWhatnotOrderFees({
    itemPrice: 100, quantity: 1, categoryId: "standard", tierId: "standard",
    highValuePromoCategory: "none",
    buyerShippingPerOrder: 10, buyerTaxRatePct: 8, sellerShippingCostPerOrder: 0, cogsPerOrder: 40
  });
  assert.strictEqual(ord.valid, true);
  assert.strictEqual(ord.totalBuyerPaymentPerOrder, 118.8);
  assert.strictEqual(ord.commissionFee, 8.0);
  assert.strictEqual(ord.paymentProcessingFee, 3.75);
  assert.strictEqual(ord.totalPlatformFees, 11.75);
  assert.strictEqual(ord.netProceeds, 88.25);
  assert.strictEqual(ord.profit, 48.25);

  // Verify fixed $0.30 fee scales cleanly with multi-order quantity (10 orders)
  const multi = F.calculateWhatnotOrderFees({
    itemPrice: 20, quantity: 10, categoryId: "standard", tierId: "standard",
    highValuePromoCategory: "none",
    buyerShippingPerOrder: 5, buyerTaxRatePct: 0, sellerShippingCostPerOrder: 0, cogsPerOrder: 5
  });
  // Per order: comm = 1.60, proc = 25 * 0.029 + 0.30 = 0.725 + 0.30 = 1.025 -> x10 = 10.25
  assert.strictEqual(multi.commissionFee, 16.0);
  assert.strictEqual(multi.paymentProcessingFee, 10.25);
});

// ============================================================================
// PART 4: HIGH-VALUE ($1,500) PROMOTION ELIGIBILITY & EXCLUSIONS
// Official Whatnot Policy (Article 27912945518733)
// ============================================================================

test("8. All 14 eligible high-value promo categories & Sports Singles subcategories apply 0% commission above $1,500", () => {
  const eligibleFixtures = [
    { promo: "comics_anime",       baseCat: "collectibles", tier: "standard", rate: 8.0, expectedComm2500: 120.0 },
    { promo: "toys_hobbies",       baseCat: "collectibles", tier: "standard", rate: 8.0, expectedComm2500: 120.0 },
    { promo: "coins_money",        baseCat: "coins",        tier: "standard", rate: 4.0, expectedComm2500: 60.0  },
    { promo: "trading_card_games", baseCat: "tcg",          tier: "standard", rate: 8.0, expectedComm2500: 120.0 },
    { promo: "entertainment_cards",baseCat: "collectibles", tier: "standard", rate: 8.0, expectedComm2500: 120.0 },
    { promo: "football_singles",   baseCat: "sports",       tier: "standard", rate: 8.0, expectedComm2500: 120.0 },
    { promo: "basketball_singles", baseCat: "sports",       tier: "standard", rate: 8.0, expectedComm2500: 120.0 },
    { promo: "baseball_singles",   baseCat: "sports",       tier: "standard", rate: 8.0, expectedComm2500: 120.0 },
    { promo: "soccer_singles",     baseCat: "sports",       tier: "standard", rate: 8.0, expectedComm2500: 120.0 },
    { promo: "hockey_singles",     baseCat: "sports",       tier: "standard", rate: 8.0, expectedComm2500: 120.0 },
    { promo: "ufc_singles",        baseCat: "sports",       tier: "standard", rate: 8.0, expectedComm2500: 120.0 },
    { promo: "wrestling_singles",  baseCat: "sports",       tier: "standard", rate: 8.0, expectedComm2500: 120.0 },
    { promo: "bags_accessories",   baseCat: "fashion",      tier: "standard", rate: 8.0, expectedComm2500: 120.0 },
    { promo: "jewelry_watches",    baseCat: "fashion",      tier: "standard", rate: 8.0, expectedComm2500: 120.0 }
  ];

  // Expected processing on $2,500 (0 ship, 0 tax): 2500 * 0.029 + 0.30 = $72.80
  for (const fx of eligibleFixtures) {
    const res = F.calculateWhatnotOrderFees({
      itemPrice: 2500, quantity: 1, categoryId: fx.baseCat, tierId: fx.tier,
      highValuePromoCategory: fx.promo,
      buyerShippingPerOrder: 0, buyerTaxRatePct: 0, cogsPerOrder: 1800
    });
    assert.strictEqual(res.valid, true, `${fx.promo} should be valid`);
    assert.strictEqual(res.highValueCapEligible, true, `${fx.promo} must be eligible`);
    assert.strictEqual(res.highValueCapApplied, true, `${fx.promo} cap must apply at $2,500`);
    assert.strictEqual(res.commissionableItemPricePerOrder, 1500);
    assert.strictEqual(res.zeroCommissionPortionPerOrder, 1000);
    assert.strictEqual(res.commissionFee, fx.expectedComm2500, `${fx.promo} expected $${fx.expectedComm2500} comm, got $${res.commissionFee}`);
    // Payment processing MUST still apply to the full $2,500!
    assert.strictEqual(res.paymentProcessingFee, 72.8, `${fx.promo} processing must stay $72.80 on full $2,500`);
  }
});

test("9. Excluded formats (Sports breaks, Surprise Products, non-Singles sports, non-qualifying categories) NEVER get $1,500 cap", () => {
  const excludedFixtures = [
    { label: "Sports Breaks",            baseCat: "sports",       promo: "sports_breaks",       expectedComm: 200.0 },
    { label: "Surprise Products (TCG)",  baseCat: "tcg",          promo: "surprise_products",   expectedComm: 200.0 },
    { label: "Surprise Products (Coins)",baseCat: "coins",        promo: "surprise_products",   expectedComm: 100.0 },
    { label: "Non-Singles Sports",       baseCat: "sports",       promo: "nonqualifying_sports",expectedComm: 200.0 },
    { label: "Non-Qualifying Other",     baseCat: "standard",     promo: "nonqualifying_other", expectedComm: 200.0 },
    { label: "Default Sports (no promo)",baseCat: "sports",       promo: "none",                expectedComm: 200.0 },
    { label: "Default Fashion (no promo)",baseCat:"fashion",      promo: "none",                expectedComm: 200.0 },
    { label: "Default Collectibles (no)",baseCat: "collectibles", promo: "none",                expectedComm: 200.0 },
    { label: "Default Other (no promo)", baseCat: "standard",     promo: "none",                expectedComm: 200.0 }
  ];

  for (const fx of excludedFixtures) {
    const res = F.calculateWhatnotOrderFees({
      itemPrice: 2500, quantity: 1, categoryId: fx.baseCat, tierId: "standard",
      highValuePromoCategory: fx.promo,
      buyerShippingPerOrder: 0, buyerTaxRatePct: 0, cogsPerOrder: 1800
    });
    assert.strictEqual(res.valid, true);
    assert.strictEqual(res.highValueCapEligible, false, `${fx.label} must NOT be eligible`);
    assert.strictEqual(res.highValueCapApplied, false, `${fx.label} must NOT apply cap`);
    assert.strictEqual(res.commissionFee, fx.expectedComm, `${fx.label} must pay full commission $${fx.expectedComm}`);
    assert.strictEqual(res.paymentProcessingFee, 72.8, `${fx.label} payment processing must be $72.80`);
  }

  // Explicit override flags (isSportsBreak / isSurpriseProduct) block cap even if an eligible promo category was passed
  const breakOverride = F.calculateWhatnotOrderFees({
    itemPrice: 2500, quantity: 1, categoryId: "sports", tierId: "standard",
    highValuePromoCategory: "football_singles", isSportsBreak: true
  });
  assert.strictEqual(breakOverride.highValueCapEligible, false);
  assert.strictEqual(breakOverride.highValueCapApplied, false);
  assert.strictEqual(breakOverride.commissionFee, 200.0);

  const surpriseOverride = F.calculateWhatnotOrderFees({
    itemPrice: 2500, quantity: 1, categoryId: "coins", tierId: "standard",
    highValuePromoCategory: "coins_money", isSurpriseProduct: true
  });
  assert.strictEqual(surpriseOverride.highValueCapEligible, false);
  assert.strictEqual(surpriseOverride.highValueCapApplied, false);
  assert.strictEqual(surpriseOverride.commissionFee, 100.0);
});

test("10. Exact threshold boundaries ($1,499.99, $1,500.00, $1,500.01, $2,000.00, $2,500.00) & promo never waives processing", () => {
  // Using Football Singles (Sports Standard 8%) + $25 buyer shipping + 8% tax
  const thresholds = [
    { price: 1499.99, capApplied: false, expectedComm: 120.00 }, // 1499.99 * 0.08 = 119.9992 -> 120.00
    { price: 1500.00, capApplied: false, expectedComm: 120.00 }, // 1500 * 0.08 = 120.00
    { price: 1500.01, capApplied: true,  expectedComm: 120.00 }, // first $1500 * 0.08 = 120.00, $0.01 @ 0%
    { price: 2000.00, capApplied: true,  expectedComm: 120.00 }, // official Whatnot Help Center example: $2,000 -> $120 comm
    { price: 2500.00, capApplied: true,  expectedComm: 120.00 }  // $2,500 -> $120 comm
  ];

  for (const t of thresholds) {
    const elig = F.calculateWhatnotOrderFees({
      itemPrice: t.price, quantity: 1, categoryId: "sports", tierId: "standard",
      highValuePromoCategory: "football_singles",
      buyerShippingPerOrder: 25, buyerTaxRatePct: 8, cogsPerOrder: 1000
    });
    const inelig = F.calculateWhatnotOrderFees({
      itemPrice: t.price, quantity: 1, categoryId: "sports", tierId: "standard",
      highValuePromoCategory: "sports_breaks",
      buyerShippingPerOrder: 25, buyerTaxRatePct: 8, cogsPerOrder: 1000
    });
    assert.strictEqual(elig.valid, true);
    assert.strictEqual(elig.highValueCapApplied, t.capApplied, `Price $${t.price}: capApplied=${t.capApplied}`);
    assert.strictEqual(elig.commissionFee, t.expectedComm, `Price $${t.price}: eligible comm expected $${t.expectedComm}, got $${elig.commissionFee}`);

    // IDENTICAL monetary inputs -> payment processing MUST be 100% identical regardless of promo eligibility!
    assert.strictEqual(elig.paymentProcessingFee, inelig.paymentProcessingFee,
      `Price $${t.price}: promo must NEVER reduce payment processing (${elig.paymentProcessingFee} vs ${inelig.paymentProcessingFee})`);

    if (t.price > 1500) {
      const expectedFullComm = Math.round(t.price * 0.08 * 100) / 100;
      assert.strictEqual(inelig.commissionFee, expectedFullComm);
      assert.ok(elig.commissionFee <= inelig.commissionFee);
    }
  }
});

test("11. Higher volume tier + high-value promo cap (e.g., Tier 3 Sports Singles 7.25% & Tier 6 Coins 3.50%)", () => {
  // Tier 3 Sports Singles (7.25%) at $2,500 -> 7.25% of $1,500 = $108.75
  const t3Sports = F.calculateWhatnotOrderFees({
    itemPrice: 2500, quantity: 1, categoryId: "sports", tierId: "tier3",
    highValuePromoCategory: "basketball_singles"
  });
  assert.strictEqual(t3Sports.highValueCapApplied, true);
  assert.strictEqual(t3Sports.commissionFee, 108.75);
  assert.strictEqual(t3Sports.paymentProcessingFee, 72.80);

  // Tier 6 Coins (3.50%) at $2,500 -> 3.50% of $1,500 = $52.50
  const t6Coins = F.calculateWhatnotOrderFees({
    itemPrice: 2500, quantity: 1, categoryId: "coins", tierId: "tier6",
    highValuePromoCategory: "coins_money"
  });
  assert.strictEqual(t6Coins.highValueCapApplied, true);
  assert.strictEqual(t6Coins.commissionFee, 52.50);
  assert.strictEqual(t6Coins.paymentProcessingFee, 72.80);
});

// ============================================================================
// PART 5: EDGE CASES — ZERO ORDERS, MISSING/INVALID CATEGORIES, NEGATIVE INPUTS, ROUNDING
// ============================================================================

test("12. Zero-value Whatnot order produces $0 commission and $0 processing (no phantom $0.30 fee)", () => {
  const z = F.calculateWhatnotOrderFees({
    itemPrice: 0, quantity: 1, categoryId: "standard", tierId: "standard",
    highValuePromoCategory: "none", buyerShippingPerOrder: 0, buyerTaxRatePct: 0, cogsPerOrder: 0
  });
  assert.strictEqual(z.valid, true);
  assert.strictEqual(z.grossRevenue, 0);
  assert.strictEqual(z.commissionFee, 0);
  assert.strictEqual(z.paymentProcessingFee, 0);
  assert.strictEqual(z.totalPlatformFees, 0);
  assert.strictEqual(z.netProceeds, 0);
  assert.strictEqual(z.roiPct, null);
  assert.strictEqual(z.profitMarginPct, null);
});

test("13. Missing and invalid categories, tiers, and promo IDs are rejected with clear errors", () => {
  const missingCat = F.calculateWhatnotOrderFees({ itemPrice: 100 });
  assert.strictEqual(missingCat.valid, false);
  assert.ok(missingCat.errors.some(e => /category/i.test(e)));

  const badCat = F.calculateWhatnotOrderFees({ itemPrice: 100, categoryId: "invalid_vertical" });
  assert.strictEqual(badCat.valid, false);
  assert.ok(badCat.errors.some(e => /category/i.test(e)));

  const badTier = F.calculateWhatnotOrderFees({ itemPrice: 100, categoryId: "sports", tierId: "tier99" });
  assert.strictEqual(badTier.valid, false);
  assert.ok(badTier.errors.some(e => /tier/i.test(e)));

  const badPromo = F.calculateWhatnotOrderFees({
    itemPrice: 2500, categoryId: "sports", tierId: "standard", highValuePromoCategory: "not_a_real_promo"
  });
  assert.strictEqual(badPromo.valid, false);
  assert.ok(badPromo.errors.some(e => /promotion/i.test(e)));

  assert.strictEqual(F.getWhatnotCommissionRate("bogus", "standard"), null);
  assert.strictEqual(F.getWhatnotCommissionRate("sports", "bogus_tier"), null);
  assert.strictEqual(F.getWhatnotHighValuePromoInfo("bogus_promo"), null);
});

test("14. Negative, fractional-quantity, out-of-range tax, and NaN Whatnot inputs rejected", () => {
  const neg = F.calculateWhatnotOrderFees({
    itemPrice: -50, quantity: 0, categoryId: "standard", tierId: "standard",
    buyerShippingPerOrder: -5, sellerShippingCostPerOrder: -2, buyerTaxRatePct: 30, cogsPerOrder: -10
  });
  assert.strictEqual(neg.valid, false);
  assert.ok(neg.errors.length >= 6);

  const fracQty = F.calculateWhatnotOrderFees({
    itemPrice: 50, quantity: 1.5, categoryId: "standard", tierId: "standard"
  });
  assert.strictEqual(fracQty.valid, false);

  const nanInput = F.calculateWhatnotOrderFees({
    itemPrice: "not-a-number", quantity: 1, categoryId: "standard", tierId: "standard"
  });
  assert.strictEqual(nanInput.valid, false);
});

test("15. Decimal precision and penny rounding verified cleanly", () => {
  // $19.99 item, 1 order, standard 8% = 1.5992 -> 1.60
  // Buyer ship $4.35, 8.25% tax on $24.34 = $2.00805 -> total buyer pay = $26.34805
  // Processing: 26.34805 * 0.029 + 0.30 = 0.76409345 + 0.30 = 1.06409345 -> $1.06
  const d = F.calculateWhatnotOrderFees({
    itemPrice: 19.99, quantity: 1, categoryId: "standard", tierId: "standard",
    highValuePromoCategory: "none", buyerShippingPerOrder: 4.35, buyerTaxRatePct: 8.25, cogsPerOrder: 5.55
  });
  assert.strictEqual(d.valid, true);
  assert.strictEqual(d.commissionFee, 1.60);
  assert.strictEqual(d.paymentProcessingFee, 1.06);
  assert.strictEqual(d.totalPlatformFees, 2.66);
  assert.strictEqual(d.netProceeds, 17.33);
  assert.strictEqual(d.profit, 11.78);
});

test("16. Cross-page pallet / compareMarketplaces parity verified", () => {
  const params = {
    grossResaleRevenue: 1750,
    whatnotCategory: "coins",
    whatnotTier: "tier2",
    estimatedOrders: 10,
    buyerPaidShipping: 50,
    buyerTaxRatePct: 8,
    sellerShippingCost: 0,
    purchaseBid: 500,
    freightCost: 220,
    targetRoiPct: 100
  };
  const comp = F.compareMarketplaces(params);
  assert.strictEqual(comp.length, 4);
  const directWn = F.calculatePalletMetrics(Object.assign({}, params, { marketplace: "whatnot" }));
  const compWn = comp.find(c => c.channelId === "whatnot");
  assert.strictEqual(compWn.marketplaceCommission, directWn.marketplaceCommission);
  assert.strictEqual(compWn.paymentProcessingFee, directWn.paymentProcessingFee);
  assert.strictEqual(compWn.netProceeds, directWn.netProceeds);
  assert.strictEqual(compWn.profit, directWn.profit);
  assert.strictEqual(compWn.maxBid, directWn.maxBid);
});

console.log(`\nALL ${passed} FINANCIAL & WHATNOT FEE REGRESSION TEST GROUPS PASSED!`);
