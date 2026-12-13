/**
 * GetApexLocal.com — Shared Interactive Calculator UI Binder
 * Uses window.ApexFinance (marketplace-fees.js) as the single calculation engine
 * across Homepage, /free, /tools/pallet-bid-calculator/, /embed/pallet-calc,
 * /ebay-whatnot-fee-calculator, and /tools/whatnot-fee-calculator/.
 */
(function () {
  "use strict";

  function el(id) { return document.getElementById(id); }

  function populateWhatnotSelects(catSelect, tierSelect, promoSelect) {
    var F = window.ApexFinance;
    if (!F) return;
    if (catSelect && catSelect.options.length === 0) {
      Object.keys(F.WHATNOT_US_CATEGORIES).forEach(function (k) {
        var c = F.WHATNOT_US_CATEGORIES[k];
        var opt = document.createElement("option");
        opt.value = c.id;
        opt.textContent = c.label + " (" + c.rates.standard + "% std)";
        catSelect.appendChild(opt);
      });
    }
    if (tierSelect && tierSelect.options.length === 0) {
      F.WHATNOT_US_TIERS.forEach(function (t) {
        var opt = document.createElement("option");
        opt.value = t.id;
        opt.textContent = t.label;
        tierSelect.appendChild(opt);
      });
    }
    if (promoSelect && promoSelect.options.length === 0 && F.WHATNOT_HIGH_VALUE_PROMO_CATEGORIES) {
      var groups = [
        { key: "not_eligible", label: "Standard (No High-Value Cap)" },
        { key: "eligible_category", label: "Eligible Categories (0% Above $1,500)" },
        { key: "eligible_sports_singles", label: "Eligible Sports Singles Subcategories Only" },
        { key: "excluded", label: "Explicitly Excluded Formats (Not Eligible)" }
      ];
      groups.forEach(function (g) {
        var og = document.createElement("optgroup");
        og.label = g.label;
        Object.keys(F.WHATNOT_HIGH_VALUE_PROMO_CATEGORIES).forEach(function (pk) {
          var item = F.WHATNOT_HIGH_VALUE_PROMO_CATEGORIES[pk];
          if (item.group === g.key) {
            var opt = document.createElement("option");
            opt.value = item.id;
            opt.textContent = item.label;
            og.appendChild(opt);
          }
        });
        if (og.children.length > 0) promoSelect.appendChild(og);
      });
    }
  }

  /**
   * Mounts the unified Pallet Profit & Maximum Bid Calculator into any container element.
   */
  function mountPalletCalculator(containerId, options) {
    var root = el(containerId);
    var F = window.ApexFinance;
    if (!root || !F) return;
    var opts = options || {};
    var pfx = opts.prefix || "pc_";
    var compact = !!opts.compact;

    root.innerHTML =
      '<div class="u-calc-shell" data-calc="pallet">' +
        '<div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:10px;margin-bottom:18px;">' +
          '<div>' +
            '<span class="u-eyebrow" style="margin-bottom:8px;">Unified Financial Model • US Fee Schedule (' + F.FEE_METADATA.lastVerified + ')</span>' +
            '<h3 style="margin-bottom:4px;">' + (opts.title || 'Liquidation Pallet Max-Bid &amp; ROI Calculator') + '</h3>' +
            '<p class="muted" style="margin:0;font-size:0.9rem;">Consistent model across GetApexLocal.com. Separates gross resale, damage/unsold allowances, marketplace commission, payment processing, freight, and buyer\'s premium with zero double counting.</p>' +
          '</div>' +
        '</div>' +

        '<div class="u-form-grid">' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'msrp">Manifest Retail Value (MSRP $)</label>' +
            '<input id="' + pfx + 'msrp" type="number" min="0" step="50" value="' + (opts.msrp ?? 5000) + '">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'recov">Expected Resale Recovery (% of MSRP)</label>' +
            '<input id="' + pfx + 'recov" type="number" min="0" max="200" step="1" value="' + (opts.recovery ?? 35) + '">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'damage">Damage / Salvage Loss (%)</label>' +
            '<input id="' + pfx + 'damage" type="number" min="0" max="100" step="1" value="' + (opts.damage ?? 10) + '">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'unsold">Unsold Inventory Allowance (%)</label>' +
            '<input id="' + pfx + 'unsold" type="number" min="0" max="100" step="1" value="' + (opts.unsold ?? 5) + '">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'channel">Selling Marketplace (US)</label>' +
            '<select id="' + pfx + 'channel">' +
              '<option value="ebay">eBay US Standard (13.25% + $0.40/order)</option>' +
              '<option value="whatnot">Whatnot US (Tiered Category + 2.9% + $0.30)</option>' +
              '<option value="poshmark">Poshmark US (20% on $15+)</option>' +
              '<option value="mercari">Mercari US (10% flat)</option>' +
              '<option value="custom">Custom Fee Rates</option>' +
            '</select>' +
          '</div>' +
          '<div class="u-field" id="' + pfx + 'wn_cat_wrap" style="display:none;">' +
            '<label for="' + pfx + 'wn_cat">Whatnot US Base Commission Category</label>' +
            '<select id="' + pfx + 'wn_cat"></select>' +
          '</div>' +
          '<div class="u-field" id="' + pfx + 'wn_tier_wrap" style="display:none;">' +
            '<label for="' + pfx + 'wn_tier">Whatnot 4-Week Sales Tier</label>' +
            '<select id="' + pfx + 'wn_tier"></select>' +
          '</div>' +
          '<div class="u-field" id="' + pfx + 'custom_comm_wrap" style="display:none;">' +
            '<label for="' + pfx + 'custom_comm">Custom Commission (%)</label>' +
            '<input id="' + pfx + 'custom_comm" type="number" min="0" max="100" step="0.25" value="10">' +
          '</div>' +
          '<div class="u-field" id="' + pfx + 'custom_proc_wrap" style="display:none;">' +
            '<label for="' + pfx + 'custom_proc">Custom Processing (%)</label>' +
            '<input id="' + pfx + 'custom_proc" type="number" min="0" max="100" step="0.1" value="2.9">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'orders">Estimated Orders Sold (#)</label>' +
            '<input id="' + pfx + 'orders" type="number" min="0" step="1" value="' + (opts.orders ?? 35) + '">' +
            '<span class="u-field-hint">Used for per-order fixed fees ($0.30 Whatnot / $0.40 eBay)</span>' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'seller_ship">Seller-Paid Outbound Shipping ($)</label>' +
            '<input id="' + pfx + 'seller_ship" type="number" min="0" step="5" value="' + (opts.sellerShip ?? 0) + '">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'freight">Inbound Freight &amp; Liftgate ($)</label>' +
            '<input id="' + pfx + 'freight" type="number" min="0" step="10" value="' + (opts.freight ?? 220) + '">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'bp">Auction Buyer\'s Premium (%)</label>' +
            '<input id="' + pfx + 'bp" type="number" min="0" max="100" step="1" value="' + (opts.buyersPremium ?? 10) + '">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'other_acq">Other Acquisition &amp; Prep Costs ($)</label>' +
            '<input id="' + pfx + 'other_acq" type="number" min="0" step="5" value="' + (opts.otherAcq ?? 0) + '">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'bid">Your Planned Purchase Bid ($)</label>' +
            '<input id="' + pfx + 'bid" type="number" min="0" step="10" value="' + (opts.bid ?? 450) + '">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'target_roi">Target ROI (%)</label>' +
            '<input id="' + pfx + 'target_roi" type="number" min="0" max="1000" step="5" value="' + (opts.targetRoi ?? 100) + '">' +
            '<span class="u-field-hint">Try 0% (breakeven), 50%, 100%, or 200%</span>' +
          '</div>' +
        '</div>' +

        '<div id="' + pfx + 'err" class="u-error-box" role="alert"></div>' +

        '<div class="u-kpi-row">' +
          '<div class="u-kpi" style="border-color:rgba(245,158,11,0.45);">' +
            '<div class="u-kpi-label">Estimated Max Purchase Bid</div>' +
            '<div class="u-kpi-val warn" id="' + pfx + 'out_maxbid">$0.00</div>' +
            '<div class="u-kpi-sub" id="' + pfx + 'out_maxbid_note">Estimated maximum bid based on your assumptions</div>' +
          '</div>' +
          '<div class="u-kpi">' +
            '<div class="u-kpi-label">Net Proceeds (After Selling Costs)</div>' +
            '<div class="u-kpi-val" id="' + pfx + 'out_net">$0.00</div>' +
            '<div class="u-kpi-sub" id="' + pfx + 'out_fees_note"></div>' +
          '</div>' +
          '<div class="u-kpi">' +
            '<div class="u-kpi-label">Estimated Profit (At Planned Bid)</div>' +
            '<div class="u-kpi-val pos" id="' + pfx + 'out_profit">$0.00</div>' +
            '<div class="u-kpi-sub" id="' + pfx + 'out_capital_note"></div>' +
          '</div>' +
          '<div class="u-kpi">' +
            '<div class="u-kpi-label">ROI &amp; Profit Margin</div>' +
            '<div class="u-kpi-val" id="' + pfx + 'out_roi">0.0%</div>' +
            '<div class="u-kpi-sub" id="' + pfx + 'out_margin">Margin: 0.0%</div>' +
          '</div>' +
        '</div>' +

        (compact ? '' :
        '<div class="u-table-wrap" style="margin-top:20px;">' +
          '<table class="u-table" aria-label="Pallet calculation line-item breakdown">' +
            '<thead><tr><th>Line Item</th><th>Formula / Assumption</th><th class="num">Amount (USD)</th></tr></thead>' +
            '<tbody id="' + pfx + 'breakdown"></tbody>' +
          '</table>' +
        '</div>') +

        '<p class="muted" style="margin-top:14px;margin-bottom:0;font-size:0.82rem;">' +
          '<strong>Formula:</strong> <code>ROI = Profit / Total Invested Capital</code> &nbsp;|&nbsp; ' +
          '<code>Maximum Bid = (Net Proceeds / (1 + Target ROI) − Other Acquisition Costs) / (1 + Buyer\'s Premium)</code>. ' +
          'US fee assumptions verified ' + F.FEE_METADATA.lastVerified + '. Whatnot source: <a href="' + F.FEE_METADATA.whatnotSourceUrl + '" target="_blank" rel="noopener">Whatnot Seller Fees</a>.' +
        '</p>' +
        '<p class="muted" style="margin-top:8px;margin-bottom:0;font-size:0.82rem;">' +
          '<strong>Chrome Extension:</strong> Run this exact model offline from your browser toolbar — <a data-extension="pallet-max-bid" href="https://chromewebstore.google.com/detail/pallet-max-bid-calculator/cjcmaccbglfahanbilpjijinimemhcfb" target="_blank" rel="noopener">Install Pallet Max-Bid Calculator on Chrome Web Store (Free) &rarr;</a>' +
        '</p>' +
      '</div>';

    var chSel = el(pfx + "channel");
    var wnCat = el(pfx + "wn_cat");
    var wnTier = el(pfx + "wn_tier");
    populateWhatnotSelects(wnCat, wnTier, null);
    if (opts.marketplace) chSel.value = opts.marketplace;

    function toggleChannelFields() {
      var ch = chSel.value;
      el(pfx + "wn_cat_wrap").style.display = ch === "whatnot" ? "flex" : "none";
      el(pfx + "wn_tier_wrap").style.display = ch === "whatnot" ? "flex" : "none";
      el(pfx + "custom_comm_wrap").style.display = ch === "custom" ? "flex" : "none";
      el(pfx + "custom_proc_wrap").style.display = ch === "custom" ? "flex" : "none";
    }

    function compute(fromUser) {
      toggleChannelFields();
      var ch = chSel.value;
      var params = {
        totalMsrp: el(pfx + "msrp").value,
        recoveryRatePct: el(pfx + "recov").value,
        damageLossPct: el(pfx + "damage").value,
        unsoldInventoryPct: el(pfx + "unsold").value,
        marketplace: ch,
        whatnotCategory: wnCat.value,
        whatnotTier: wnTier.value,
        estimatedOrders: el(pfx + "orders").value,
        sellerShippingCost: el(pfx + "seller_ship").value,
        freightCost: el(pfx + "freight").value,
        buyersPremiumPct: el(pfx + "bp").value,
        otherAcquisitionCosts: el(pfx + "other_acq").value,
        purchaseBid: el(pfx + "bid").value,
        targetRoiPct: el(pfx + "target_roi").value
      };
      if (ch === "custom") {
        params.commissionRatePct = el(pfx + "custom_comm").value;
        params.processingRatePct = el(pfx + "custom_proc").value;
        params.processingFixedPerOrder = 0.30;
      }

      var r = F.calculatePalletMetrics(params);
      var errBox = el(pfx + "err");
      if (!r.valid) {
        errBox.textContent = "Please fix input values: " + r.errors.join(" ");
        errBox.classList.add("visible");
        el(pfx + "out_maxbid").textContent = "—";
        el(pfx + "out_net").textContent = "—";
        el(pfx + "out_profit").textContent = "—";
        el(pfx + "out_roi").textContent = "—";
        return;
      }
      errBox.classList.remove("visible");

      el(pfx + "out_maxbid").textContent = F.formatCurrency(r.maxBid);
      el(pfx + "out_maxbid").className = "u-kpi-val " + (r.isTargetRoiAchievable ? "warn" : "neg");
      el(pfx + "out_maxbid_note").textContent = r.isTargetRoiAchievable
        ? ("Estimated maximum bid for " + r.targetRoiPct + "% ROI based on your assumptions")
        : ("Target " + r.targetRoiPct + "% ROI not achievable — Net Proceeds cannot cover acquisition costs");

      el(pfx + "out_net").textContent = F.formatCurrency(r.netProceeds);
      el(pfx + "out_fees_note").textContent = "Selling fees + ship: " + F.formatCurrency(r.totalSellingCosts);

      el(pfx + "out_profit").textContent = F.formatSignedCurrency(r.profit);
      el(pfx + "out_profit").className = "u-kpi-val " + (r.profit >= 0 ? "pos" : "neg");
      el(pfx + "out_capital_note").textContent = "Total invested capital: " + F.formatCurrency(r.totalInvestedCapital);

      el(pfx + "out_roi").textContent = F.formatPct(r.roiPct);
      el(pfx + "out_roi").className = "u-kpi-val " + (r.roiPct !== null && r.roiPct >= 0 ? "pos" : "neg");
      el(pfx + "out_margin").textContent = "Profit margin: " + F.formatPct(r.profitMarginPct);

      var tb = el(pfx + "breakdown");
      if (tb) {
        tb.innerHTML =
          '<tr><td>Gross Potential Resale</td><td>MSRP × Recovery %</td><td class="num">' + F.formatCurrency(r.grossPotentialResale) + '</td></tr>' +
          '<tr><td>Less: Damage &amp; Salvage Allowance</td><td>' + params.damageLossPct + '% of gross potential</td><td class="num">−' + F.formatCurrency(r.damageLossAmount) + '</td></tr>' +
          '<tr><td>Less: Unsold Inventory Allowance</td><td>' + params.unsoldInventoryPct + '% of remaining sellable</td><td class="num">−' + F.formatCurrency(r.unsoldInventoryAmount) + '</td></tr>' +
          '<tr><td><strong>Expected Realized Gross Resale Revenue</strong></td><td>Sellable realized revenue</td><td class="num"><strong>' + F.formatCurrency(r.grossResaleRevenue) + '</strong></td></tr>' +
          '<tr><td>Less: Marketplace Commission</td><td>' + r.feeSummary + '</td><td class="num">−' + F.formatCurrency(r.marketplaceCommission) + '</td></tr>' +
          '<tr><td>Less: Payment Processing &amp; Per-Order Fees</td><td>' + r.processingRatePct + '% + $' + r.processingFixedPerOrder.toFixed(2) + '/order</td><td class="num">−' + F.formatCurrency(r.paymentProcessingFee) + '</td></tr>' +
          '<tr><td>Less: Seller-Paid Outbound Shipping</td><td>Outbound postage / supplies</td><td class="num">−' + F.formatCurrency(r.sellerShippingCost) + '</td></tr>' +
          '<tr><td><strong>Net Proceeds</strong></td><td>Gross Revenue − Selling Costs</td><td class="num"><strong>' + F.formatCurrency(r.netProceeds) + '</strong></td></tr>' +
          '<tr><td>Purchase Bid + Buyer\'s Premium (' + params.buyersPremiumPct + '%)</td><td>' + F.formatCurrency(r.purchaseBid) + ' + ' + F.formatCurrency(r.buyersPremiumAmount) + '</td><td class="num">' + F.formatCurrency(r.purchaseBid + r.buyersPremiumAmount) + '</td></tr>' +
          '<tr><td>Inbound Freight + Other Acquisition Costs</td><td>' + F.formatCurrency(r.freightCost) + ' + ' + F.formatCurrency(r.otherAcquisitionCosts) + '</td><td class="num">' + F.formatCurrency(r.otherAcquisitionTotal) + '</td></tr>' +
          '<tr><td><strong>Total Invested Capital</strong></td><td>Bid + Buyer\'s Premium + Freight + Other</td><td class="num"><strong>' + F.formatCurrency(r.totalInvestedCapital) + '</strong></td></tr>' +
          '<tr><td><strong>Estimated Profit</strong></td><td>Net Proceeds − Total Invested Capital</td><td class="num"><strong>' + F.formatSignedCurrency(r.profit) + '</strong></td></tr>' +
          '<tr><td><strong>Estimated Max Bid (' + r.targetRoiPct + '% Target ROI)</strong></td><td>(Net Proceeds / (1 + r) − Other Acq) / (1 + BP)</td><td class="num"><strong>' + F.formatCurrency(r.maxBid) + '</strong></td></tr>';
      }

      if (fromUser && window.ApexAnalytics) {
        window.ApexAnalytics.trackToolUse("pallet_max_bid_calculator", { marketplace: ch });
      }
    }

    var inputs = root.querySelectorAll("input, select");
    for (var i = 0; i < inputs.length; i++) {
      inputs[i].addEventListener("input", function () { compute(true); });
      inputs[i].addEventListener("change", function () { compute(true); });
    }
    compute(false);
  }

  /**
   * Mounts the unified Whatnot US Tiered Fee & Marketplace Comparison Calculator.
   * Keeps Base Commission Vertical and High-Value ($1,500) Promotion Eligibility logically separate.
   */
  function mountWhatnotFeeCalculator(containerId, options) {
    var root = el(containerId);
    var F = window.ApexFinance;
    if (!root || !F) return;
    var opts = options || {};
    var pfx = opts.prefix || "wn_";

    root.innerHTML =
      '<div class="u-calc-shell" data-calc="whatnot-fees">' +
        '<span class="u-eyebrow" style="margin-bottom:8px;">Official Whatnot US Tiered Schedule • Rate Card Updated ' + F.FEE_METADATA.rateCardUpdated + ' • Verified ' + F.FEE_METADATA.lastVerified + '</span>' +
        '<h3 style="margin-bottom:6px;">' + (opts.title || 'Whatnot US Tiered Seller Fee &amp; Marketplace Comparison Calculator') + '</h3>' +
        '<p class="muted" style="font-size:0.9rem;margin-bottom:18px;">Models Whatnot US base commission verticals, rolling 4-week sales volume tiers, exact eligibility rules for the limited-time $1,500 high-value order promotion (excluding Sports breaks and Surprise Products), and separate 2.9% + $0.30 payment processing on total buyer payment.</p>' +

        '<div class="u-form-grid">' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'price">Item Final Sale Price ($)</label>' +
            '<input id="' + pfx + 'price" type="number" min="0" step="1" value="' + (opts.itemPrice ?? 50) + '">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'qty">Number of Orders (#)</label>' +
            '<input id="' + pfx + 'qty" type="number" min="1" step="1" value="' + (opts.quantity ?? 20) + '">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'cat">Base Commission Vertical (US Rate Card)</label>' +
            '<select id="' + pfx + 'cat"></select>' +
            '<span class="u-field-hint">Sets your base commission % on the first $1,500 (or full item price if not promo-eligible)</span>' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'tier">Rolling 4-Week Sales Volume Tier</label>' +
            '<select id="' + pfx + 'tier"></select>' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'promo">High-Value Order Promo Eligibility ($1,500+ Orders)</label>' +
            '<select id="' + pfx + 'promo"></select>' +
            '<span class="u-field-hint">Selected separately from base vertical. Sports breaks &amp; Surprise Products are excluded.</span>' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'bship">Buyer-Paid Shipping per Order ($)</label>' +
            '<input id="' + pfx + 'bship" type="number" min="0" step="0.50" value="' + (opts.buyerShip ?? 4.95) + '">' +
            '<span class="u-field-hint">Included in Whatnot 2.9% payment processing base (not commission)</span>' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'tax">Estimated Buyer Sales Tax (%)</label>' +
            '<input id="' + pfx + 'tax" type="number" min="0" max="25" step="0.25" value="' + (opts.tax ?? 7.5) + '">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'sship">Seller-Paid Shipping / Supplies per Order ($)</label>' +
            '<input id="' + pfx + 'sship" type="number" min="0" step="0.25" value="' + (opts.sellerShip ?? 0.50) + '">' +
          '</div>' +
          '<div class="u-field">' +
            '<label for="' + pfx + 'cogs">Item Cost (COGS) per Order ($)</label>' +
            '<input id="' + pfx + 'cogs" type="number" min="0" step="1" value="' + (opts.cogs ?? 18) + '">' +
          '</div>' +
        '</div>' +

        '<div id="' + pfx + 'promo_status" class="muted" style="margin-top:12px;padding:10px 14px;border-radius:8px;background:rgba(56,189,248,0.08);border:1px solid rgba(56,189,248,0.22);font-size:0.84rem;"></div>' +
        '<div id="' + pfx + 'err" class="u-error-box" role="alert"></div>' +

        '<div class="u-kpi-row">' +
          '<div class="u-kpi">' +
            '<div class="u-kpi-label">Whatnot Commission Rate</div>' +
            '<div class="u-kpi-val" id="' + pfx + 'out_rate">8.00%</div>' +
            '<div class="u-kpi-sub" id="' + pfx + 'out_comm_amt">$0.00 commission</div>' +
          '</div>' +
          '<div class="u-kpi">' +
            '<div class="u-kpi-label">Payment Processing (2.9% + $0.30)</div>' +
            '<div class="u-kpi-val" id="' + pfx + 'out_proc">$0.00</div>' +
            '<div class="u-kpi-sub" id="' + pfx + 'out_eff">Effective total fee: 0.0%</div>' +
          '</div>' +
          '<div class="u-kpi">' +
            '<div class="u-kpi-label">Net Payout (Before COGS)</div>' +
            '<div class="u-kpi-val" id="' + pfx + 'out_net">$0.00</div>' +
            '<div class="u-kpi-sub" id="' + pfx + 'out_gross">Gross item sales: $0.00</div>' +
          '</div>' +
          '<div class="u-kpi">' +
            '<div class="u-kpi-label">Estimated Net Profit</div>' +
            '<div class="u-kpi-val pos" id="' + pfx + 'out_profit">$0.00</div>' +
            '<div class="u-kpi-sub" id="' + pfx + 'out_roi">ROI: 0.0%</div>' +
          '</div>' +
        '</div>' +

        '<div class="u-table-wrap" style="margin-top:20px;">' +
          '<table class="u-table" aria-label="Marketplace fee comparison table">' +
            '<thead><tr><th>Marketplace (US)</th><th class="num">Commission</th><th class="num">Processing / Fixed</th><th class="num">Net Proceeds</th><th class="num">Net Profit</th><th class="num">ROI</th></tr></thead>' +
            '<tbody id="' + pfx + 'comp"></tbody>' +
          '</table>' +
        '</div>' +
        '<p class="muted" style="margin-top:12px;margin-bottom:0;font-size:0.82rem;">' +
          '<strong>Limited-Time High-Value Promotion Notice:</strong> ' + F.FEE_METADATA.highValuePromoNotice + '<br>' +
          'Country: <strong>' + F.FEE_METADATA.country + '</strong> • Rate Card Updated: <strong>' + F.FEE_METADATA.rateCardUpdated + '</strong> • Verified: <strong>' + F.FEE_METADATA.lastVerified + '</strong> • ' +
          'Official Policies: <a href="' + F.FEE_METADATA.whatnotSourceUrl + '" target="_blank" rel="noopener">Whatnot Seller Fees</a> &nbsp;|&nbsp; ' +
          '<a href="' + F.FEE_METADATA.whatnotHighValuePromoUrl + '" target="_blank" rel="noopener">Reduced Commission on High-Value Orders</a>.' +
        '</p>' +
      '</div>';

    var catSel = el(pfx + "cat");
    var tierSel = el(pfx + "tier");
    var promoSel = el(pfx + "promo");
    populateWhatnotSelects(catSel, tierSel, promoSel);

    function compute(fromUser) {
      var p = {
        itemPrice: el(pfx + "price").value,
        quantity: el(pfx + "qty").value,
        categoryId: catSel.value,
        tierId: tierSel.value,
        highValuePromoCategory: promoSel ? promoSel.value : "none",
        buyerShippingPerOrder: el(pfx + "bship").value,
        buyerTaxRatePct: el(pfx + "tax").value,
        sellerShippingCostPerOrder: el(pfx + "sship").value,
        cogsPerOrder: el(pfx + "cogs").value
      };
      var r = F.calculateWhatnotOrderFees(p);
      var errBox = el(pfx + "err");
      var promoBox = el(pfx + "promo_status");
      if (!r.valid) {
        errBox.textContent = "Please fix input values: " + r.errors.join(" ");
        errBox.classList.add("visible");
        return;
      }
      errBox.classList.remove("visible");

      if (promoBox) {
        if (r.highValueCapApplied) {
          promoBox.style.borderColor = "rgba(16,185,129,0.45)";
          promoBox.style.background = "rgba(16,185,129,0.10)";
          promoBox.innerHTML =
            '<strong>High-Value Promo Applied (Limited-Time):</strong> ' +
            r.rateInfo.commissionRatePct.toFixed(2) + '% commission applies to the first <strong>$1,500.00</strong>; ' +
            '<strong>0% commission</strong> applies to the remaining <strong>' + F.formatCurrency(r.zeroCommissionPortionPerOrder) + '/order</strong> ' +
            '(saving ' + F.formatCurrency(r.promoCommissionSavings) + ' in commission). ' +
            '2.9% + $0.30 payment processing still applies to the full buyer payment (' + F.formatCurrency(r.totalBuyerPaymentPerOrder) + '/order).';
        } else if (r.highValueCapEligible) {
          promoBox.style.borderColor = "rgba(56,189,248,0.28)";
          promoBox.style.background = "rgba(56,189,248,0.08)";
          promoBox.innerHTML =
            '<strong>Eligible Promo Category Selected:</strong> ' + r.rateInfo.highValuePromoLabel +
            ' — If an individual order exceeds <strong>$1,500.00</strong>, the portion above $1,500 pays 0% commission (limited-time Whatnot promotion). ' +
            r.rateInfo.highValuePromoNote;
        } else {
          promoBox.style.borderColor = "rgba(245,158,11,0.32)";
          promoBox.style.background = "rgba(245,158,11,0.07)";
          promoBox.innerHTML =
            '<strong>Standard Commission (No $1,500 Cap):</strong> ' + r.rateInfo.highValuePromoNote +
            ' Full ' + r.rateInfo.commissionRatePct.toFixed(2) + '% base commission applies to the entire item sale price.';
        }
      }

      el(pfx + "out_rate").textContent = r.rateInfo.commissionRatePct.toFixed(2) + "%" + (r.highValueCapApplied ? " ($1.5k cap)" : "");
      el(pfx + "out_comm_amt").textContent = F.formatCurrency(r.commissionFee) + " commission on item price" + (r.highValueCapApplied ? " (capped at $1,500/order)" : "");
      el(pfx + "out_proc").textContent = F.formatCurrency(r.paymentProcessingFee);
      el(pfx + "out_eff").textContent = "Effective total fee: " + r.effectiveFeeRatePct.toFixed(2) + "% of item sales";
      el(pfx + "out_net").textContent = F.formatCurrency(r.netProceeds);
      el(pfx + "out_gross").textContent = "Gross item sales: " + F.formatCurrency(r.grossRevenue);
      el(pfx + "out_profit").textContent = F.formatSignedCurrency(r.profit);
      el(pfx + "out_profit").className = "u-kpi-val " + (r.profit >= 0 ? "pos" : "neg");
      el(pfx + "out_roi").textContent = "ROI: " + F.formatPct(r.roiPct) + " | Margin: " + F.formatPct(r.profitMarginPct);

      // Side-by-side comparison across Whatnot, eBay, Poshmark, Mercari
      var qty = Number(p.quantity) || 1;
      var comp = F.compareMarketplaces({
        grossResaleRevenue: Number(p.itemPrice) * qty,
        whatnotCategory: p.categoryId,
        whatnotTier: p.tierId,
        estimatedOrders: qty,
        buyerPaidShipping: Number(p.buyerShippingPerOrder) * qty,
        buyerTaxRatePct: Number(p.buyerTaxRatePct),
        sellerShippingCost: Number(p.sellerShippingCostPerOrder) * qty,
        purchaseBid: Number(p.cogsPerOrder) * qty,
        freightCost: 0,
        targetRoiPct: 100
      });
      var tb = el(pfx + "comp");
      tb.innerHTML = comp.map(function (row) {
        if (row.channelId === "whatnot") {
          return '<tr><td><strong>Whatnot US (' + r.rateInfo.categoryLabel + (r.highValueCapApplied ? ', $1.5k Cap' : '') + ')</strong></td>' +
            '<td class="num">' + F.formatCurrency(r.commissionFee) + '</td>' +
            '<td class="num">' + F.formatCurrency(r.paymentProcessingFee) + '</td>' +
            '<td class="num">' + F.formatCurrency(r.netProceeds) + '</td>' +
            '<td class="num" style="color:' + (r.profit >= 0 ? '#34d399' : '#f87171') + ';font-weight:700;">' + F.formatSignedCurrency(r.profit) + '</td>' +
            '<td class="num">' + F.formatPct(r.roiPct) + '</td></tr>';
        }
        return '<tr><td>' + row.channelName + '</td>' +
          '<td class="num">' + F.formatCurrency(row.marketplaceCommission) + '</td>' +
          '<td class="num">' + F.formatCurrency(row.paymentProcessingFee) + '</td>' +
          '<td class="num">' + F.formatCurrency(row.netProceeds) + '</td>' +
          '<td class="num" style="color:' + (row.profit >= 0 ? '#34d399' : '#f87171') + ';font-weight:700;">' + F.formatSignedCurrency(row.profit) + '</td>' +
          '<td class="num">' + F.formatPct(row.roiPct) + '</td></tr>';
      }).join("");

      if (fromUser && window.ApexAnalytics) {
        window.ApexAnalytics.trackToolUse("whatnot_fee_calculator", {
          category: p.categoryId,
          tier: p.tierId,
          promo: p.highValuePromoCategory
        });
      }
    }

    var inputs = root.querySelectorAll("input, select");
    for (var i = 0; i < inputs.length; i++) {
      inputs[i].addEventListener("input", function () { compute(true); });
      inputs[i].addEventListener("change", function () { compute(true); });
    }
    compute(false);
  }

  window.ApexCalcUI = {
    mountPalletCalculator: mountPalletCalculator,
    mountWhatnotFeeCalculator: mountWhatnotFeeCalculator
  };
})();
