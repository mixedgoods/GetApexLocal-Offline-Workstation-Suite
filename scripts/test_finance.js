"use strict";
const assert = require("assert");
const F = require("../docs/assets/js/marketplace-fees.js");

let passed = 0;
function test(name, fn) {
  fn();
  passed++;
  console.log("  PASS:", name);
}

console.log("=== ApexFinance Financial & Whatnot Fee Unit Tests ===");

// 1. Core ROI & Max Bid Formula at 0%, 50%, 100%, 200%
test("Core formula: 0%, 50%, 100%, 200% target ROI exact round-trip", () => {
  // Gross = $5000 * 35% = $1750; eBay 13.25% = $231.875; 0 orders fixed; Net Proceeds = $1518.125; Freight = $220
  const expectedNetProceeds = 1750 - 1750 * 0.1325; // 1518.125
  const cases = [
    { roi: 0,   expectedMaxBid: expectedNetProceeds / 1.0 - 220 }, // 1298.125 -> 1298.13
    { roi: 50,  expectedMaxBid: expectedNetProceeds / 1.5 - 220 }, // 792.0833 -> 792.08
    { roi: 100, expectedMaxBid: expectedNetProceeds / 2.0 - 220 }, // 539.0625 -> 539.06
    { roi: 200, expectedMaxBid: expectedNetProceeds / 3.0 - 220 }, // 286.0417 -> 286.04
  ];
  for (const c of cases) {
    const res = F.calculatePalletMetrics({
      totalMsrp: 5000,
      recoveryRatePct: 35,
      marketplace: "ebay",
      estimatedOrders: 0,
      freightCost: 220,
      purchaseBid: 500,
      targetRoiPct: c.roi
    });
    assert.strictEqual(res.valid, true);
    assert.strictEqual(res.grossResaleRevenue, 1750);
    assert.strictEqual(res.netProceeds, 1518.13);
    assert.ok(Math.abs(res.maxBid - c.expectedMaxBid) < 0.02, `ROI ${c.roi}%: got ${res.maxBid}, expected ${c.expectedMaxBid}`);
    // Verify plugging maxBid back in yields target ROI within 0.05%
    const verify = F.calculatePalletMetrics({
      totalMsrp: 5000,
      recoveryRatePct: 35,
      marketplace: "ebay",
      estimatedOrders: 0,
      freightCost: 220,
      purchaseBid: res.maxBid,
      targetRoiPct: c.roi
    });
    assert.ok(Math.abs(verify.roiPct - c.roi) < 0.05, `Round-trip ROI ${c.roi}%: got ${verify.roiPct}%`);
  }
});

// 2. ROI uses Total Invested Capital (Bid + Buyer's Premium + Freight + Other Acquisition)
test("ROI = Profit / Total Invested Capital (no double counting)", () => {
  const res = F.calculatePalletMetrics({
    totalMsrp: 5000,
    recoveryRatePct: 35, // 1750
    damageLossPct: 10,   // -175 -> 1575
    unsoldInventoryPct: 10, // -157.50 -> 1417.50
    marketplace: "ebay", // 13.25% of 1417.50 = 187.81875; + 20 * 0.40 = 8.00
    estimatedOrders: 20,
    sellerShippingCost: 50,
    purchaseBid: 400,
    buyersPremiumPct: 10, // 40
    freightCost: 200,
    otherAcquisitionCosts: 60, // total invested = 400 + 40 + 200 + 60 = 700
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
  // Net proceeds = 1417.50 - 187.81875 - 8.00 - 50 = 1171.68125 -> 1171.68
  assert.strictEqual(res.netProceeds, 1171.68);
  assert.strictEqual(res.profit, 471.68);
  // ROI = 471.68125 / 700 = 67.38%
  assert.ok(Math.abs(res.roiPct - 67.38) < 0.05);
  // Plugging maxBid back in with 10% buyer's premium should yield 100% ROI
  const rt = F.calculatePalletMetrics({
    totalMsrp: 5000, recoveryRatePct: 35, damageLossPct: 10, unsoldInventoryPct: 10,
    marketplace: "ebay", estimatedOrders: 20, sellerShippingCost: 50,
    purchaseBid: res.maxBid, buyersPremiumPct: 10, freightCost: 200, otherAcquisitionCosts: 60,
    targetRoiPct: 100
  });
  assert.ok(Math.abs(rt.roiPct - 100) < 0.05, `Buyer premium round-trip ROI: ${rt.roiPct}%`);
});

// 3. Negative-profit situation
test("Negative profit & unachievable target ROI clamped safely to $0 maxBid", () => {
  const res = F.calculatePalletMetrics({
    totalMsrp: 1000,
    recoveryRatePct: 20, // $200 gross
    marketplace: "ebay",
    estimatedOrders: 10,
    freightCost: 300,
    purchaseBid: 100,
    targetRoiPct: 100
  });
  assert.strictEqual(res.valid, true);
  assert.ok(res.profit < 0);
  assert.ok(res.roiPct < 0);
  assert.strictEqual(res.maxBid, 0);
  assert.strictEqual(res.isTargetRoiAchievable, false);
});

// 4. Zero values
test("Zero values handled cleanly without NaN or Infinity", () => {
  const res = F.calculatePalletMetrics({
    totalMsrp: 0,
    recoveryRatePct: 35,
    marketplace: "whatnot",
    estimatedOrders: 0,
    freightCost: 0,
    purchaseBid: 0,
    targetRoiPct: 100
  });
  assert.strictEqual(res.valid, true);
  assert.strictEqual(res.grossResaleRevenue, 0);
  assert.strictEqual(res.netProceeds, 0);
  assert.strictEqual(res.profit, 0);
  assert.strictEqual(res.roiPct, null);
  assert.strictEqual(res.profitMarginPct, null);
  assert.strictEqual(res.maxBid, 0);
});

// 5. Invalid inputs rejected cleanly
test("Invalid negative and out-of-range inputs return validation errors", () => {
  const r1 = F.calculatePalletMetrics({ totalMsrp: -500, freightCost: -10, targetRoiPct: -5 });
  assert.strictEqual(r1.valid, false);
  assert.ok(r1.errors.length >= 3);

  const r2 = F.calculatePalletMetrics({ totalMsrp: "abc", damageLossPct: 150 });
  assert.strictEqual(r2.valid, false);
  assert.ok(r2.errors.length >= 2);
});

// 6. Whatnot US Tiers & Categories + Separate Payment Processing Base
test("Whatnot US category & 4-week volume tiers + separate 2.9%+$0.30 processing base", () => {
  // Standard tier (<$15k) General = 8%
  assert.strictEqual(F.getWhatnotCommissionRate("standard", "standard").commissionRatePct, 8.0);
  // Standard tier Coins & Money = 4%
  assert.strictEqual(F.getWhatnotCommissionRate("coins", "standard").commissionRatePct, 4.0);
  // Tier 3 ($50k-$99,999) Fashion = 5.5%, Sports = 7.25%, Collectibles = 6.0%, Coins = 3.7%
  assert.strictEqual(F.getWhatnotCommissionRate("fashion", "tier3").commissionRatePct, 5.5);
  assert.strictEqual(F.getWhatnotCommissionRate("sports", "tier3").commissionRatePct, 7.25);
  assert.strictEqual(F.getWhatnotCommissionRate("collectibles", "tier3").commissionRatePct, 6.0);
  assert.strictEqual(F.getWhatnotCommissionRate("coins", "tier3").commissionRatePct, 3.7);
  // Tier 6 ($500k+) Coins = 3.5%, Other = 4.0%, Sports = 6.5%
  assert.strictEqual(F.getWhatnotCommissionRate("coins", 600000).commissionRatePct, 3.5);
  assert.strictEqual(F.getWhatnotCommissionRate("standard", 600000).commissionRatePct, 4.0);
  assert.strictEqual(F.getWhatnotCommissionRate("sports", 600000).commissionRatePct, 6.5);

  // Exact single-order calculation: $100 item, $10 buyer shipping, 8% sales tax ($8.80), total buyer payment = $118.80
  // Commission (Standard General 8% on item ONLY) = $8.00
  // Processing (2.9% on $118.80 + $0.30) = $3.4452 + $0.30 = $3.7452 -> $3.75
  const ord = F.calculateWhatnotOrderFees({
    itemPrice: 100,
    quantity: 1,
    categoryId: "standard",
    tierId: "standard",
    buyerShippingPerOrder: 10,
    buyerTaxRatePct: 8,
    cogsPerOrder: 40
  });
  assert.strictEqual(ord.valid, true);
  assert.strictEqual(ord.commissionFee, 8.0);
  assert.strictEqual(ord.paymentProcessingFee, 3.75);
  assert.strictEqual(ord.totalPlatformFees, 11.75);
  assert.strictEqual(ord.netProceeds, 88.25);
  assert.strictEqual(ord.profit, 48.25);
});

// 7. Whatnot $1,500 high-value order cap on eligible categories
test("Whatnot 0% commission above $1,500 applies to Coins/TCG/Sports/Fashion/Collectibles", () => {
  const coin = F.calculateWhatnotOrderFees({
    itemPrice: 2500, quantity: 1, categoryId: "coins", tierId: "standard",
    buyerShippingPerOrder: 0, buyerTaxRatePct: 0, cogsPerOrder: 2000
  });
  assert.strictEqual(coin.highValueCapApplied, true);
  // 4% of $1500 = $60 (NOT 4% of $2500 = $100)
  assert.strictEqual(coin.commissionFee, 60.0);
  // Processing still applies to full $2500: 2.9% * 2500 + 0.30 = 72.80
  assert.strictEqual(coin.paymentProcessingFee, 72.80);

  const gen = F.calculateWhatnotOrderFees({
    itemPrice: 2500, quantity: 1, categoryId: "standard", tierId: "standard",
    buyerShippingPerOrder: 0, buyerTaxRatePct: 0, cogsPerOrder: 2000
  });
  assert.strictEqual(gen.highValueCapApplied, false);
  assert.strictEqual(gen.commissionFee, 200.0);
});

console.log(`\nALL ${passed} FINANCIAL ENGINE UNIT TESTS PASSED!`);
