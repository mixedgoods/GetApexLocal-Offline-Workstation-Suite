/**
 * GetApexLocal.com — Shared Calculator Helper Compatibility Layer
 * Delegates all pallet calculations to window.ApexFinance (marketplace-fees.js)
 * so legacy embedded widgets never diverge from the single financial model.
 */
(function () {
  "use strict";

  window.calcPallet = function (pfx) {
    pfx = pfx || "";
    var F = window.ApexFinance;
    if (!F) return null;
    var g = function (id, fb) {
      var n = document.getElementById(pfx + id) || document.getElementById(id);
      return n ? n.value : fb;
    };
    var res = F.calculatePalletMetrics({
      totalMsrp: g("pallet_msrp", g("msrp", 5000)),
      recoveryRatePct: g("pallet_recov", g("recovery", 35)),
      damageLossPct: g("pallet_damage", 0),
      unsoldInventoryPct: g("pallet_unsold", 0),
      marketplace: g("pallet_channel", "ebay"),
      commissionRatePct: g("pallet_fee", g("fee", "")),
      freightCost: g("pallet_freight", g("freight", 220)),
      purchaseBid: g("pallet_cost", g("bid", 500)),
      buyersPremiumPct: g("pallet_bp", 0),
      targetRoiPct: g("pallet_target_roi", 100)
    });
    if (!res.valid) return res;

    var set = function (id, txt) {
      var n = document.getElementById(pfx + id) || document.getElementById(id);
      if (n) n.textContent = txt;
    };
    set("pallet_out_gross", F.formatCurrency(res.grossResaleRevenue));
    set("pallet_out_netpayout", F.formatCurrency(res.netProceeds));
    set("pallet_out_profit", F.formatSignedCurrency(res.profit));
    set("pallet_out_roi", "ROI: " + F.formatPct(res.roiPct));
    set("pallet_out_maxbid", "Estimated maximum bid (" + res.targetRoiPct + "% ROI): " + F.formatCurrency(res.maxBid));
    return res;
  };
})();
