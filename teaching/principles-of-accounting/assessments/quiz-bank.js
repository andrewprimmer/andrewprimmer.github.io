/* ACCT 211 quiz banks. Each question is a function of T (seeded random tools) and M
   (money formatter) and returns { topic, text, opts (right answer first) | ans, hint, tol, table }.
   Figures change from student to student; the accounting does not. */
window.ACCT211_QUIZZES = (function () {
  "use strict";
  var NEAR = "Round to the nearest dollar.", CENTS = "Give dollars and cents.";
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

  var q1 = [
    function (T) {
      var v = T.pick([["“Will I be repaid, with interest?”", "A lender"], ["“Will this business earn me a return on my money?”", "An investor"], ["“Is this business paying the right amount of tax?”", "A government tax authority"], ["“Which product line should we cut?”", "A manager"]]);
      var all = ["A lender", "An investor", "A government tax authority", "A manager", "A supplier"].filter(function (x) { return x !== v[1]; });
      return { topic: "Users of accounting information", text: "Which user of accounting information is mainly asking " + v[0], opts: [v[1]].concat(T.shuffle(all).slice(0, 3)) };
    },
    function () {
      return { topic: "Who sets the rules", text: "Which body sets generally accepted accounting principles (GAAP) in the United States?", opts: ["The Financial Accounting Standards Board (FASB)", "The Internal Revenue Service (IRS)", "The Public Company Accounting Oversight Board (PCAOB)", "The International Accounting Standards Board (IASB)"] };
    },
    function (T, M) {
      var a = T.int(40, 160, 5) * 1000, l = T.int(10, 35, 1) * 1000;
      return { topic: "The accounting equation", text: "Harbour Bikes has total assets of " + M(a) + " and total liabilities of " + M(l) + ". What is owner’s equity?", ans: a - l };
    },
    function (T, M) {
      var e0 = T.int(20, 60, 1) * 1000, ni = T.int(8, 30, 1) * 1000, w = T.int(2, 9, 1) * 1000, inv = T.pick([0, 5000, 10000]);
      return { topic: "Statement of owner’s equity", text: "Owner’s capital was " + M(e0) + " at the start of the year. During the year the owner invested " + M(inv) + " more, the business earned net income of " + M(ni) + ", and the owner withdrew " + M(w) + ". What is owner’s capital at the end of the year?", ans: e0 + inv + ni - w };
    },
    function (T, M) {
      var r = T.int(40, 90, 1) * 1000, wg = T.int(9, 20, 1) * 1000, rent = T.int(6, 12, 1) * 1000, ut = T.int(10, 30, 1) * 100, w = T.int(3, 8, 1) * 1000;
      return { topic: "Income statement", text: "For March, a repair shop had service revenue of " + M(r) + ", wages expense of " + M(wg) + ", rent expense of " + M(rent) + " and utilities expense of " + M(ut) + ". The owner also withdrew " + M(w) + ". What was net income for March?", ans: r - wg - rent - ut };
    },
    function (T) {
      var v = T.pick([["Prepaid insurance", "Current assets"], ["Accounts receivable", "Current assets"], ["Equipment", "Property, plant and equipment"], ["Wages payable", "Current liabilities"], ["A note payable due in five years", "Long-term liabilities"]]);
      var all = ["Current assets", "Property, plant and equipment", "Current liabilities", "Long-term liabilities"].filter(function (x) { return x !== v[1]; });
      return { topic: "Classified balance sheet", text: "Where does “" + v[0] + "” appear on a classified balance sheet?", opts: [v[1]].concat(all) };
    },
    function (T) {
      var credit = T.pick([true, false]);
      var cr = ["Service revenue", "Accounts payable", "Owner’s capital", "Unearned revenue"], dr = ["Cash", "Equipment", "Rent expense", "Owner’s withdrawals", "Accounts receivable", "Supplies"];
      var right = T.pick(credit ? cr : dr), wrong = T.shuffle(credit ? dr : cr).slice(0, 3);
      return { topic: "Debits and credits", text: "Which of these accounts is increased by a " + (credit ? "credit" : "debit") + "?", opts: [right].concat(wrong) };
    },
    function (T, M) {
      var amt = M(T.int(3, 40, 1) * 100);
      var v = T.pick([["buys supplies on account for " + amt, "Assets increase and liabilities increase"], ["pays " + amt + " to a supplier it owed", "Assets decrease and liabilities decrease"], ["receives " + amt + " cash for repairs it has just completed", "Assets increase and equity increases"], ["pays the owner a withdrawal of " + amt, "Assets decrease and equity decreases"], ["buys supplies for " + amt + " cash", "Total assets do not change"]]);
      var all = ["Assets increase and liabilities increase", "Assets decrease and liabilities decrease", "Assets increase and equity increases", "Assets decrease and equity decreases", "Total assets do not change"].filter(function (x) { return x !== v[1]; });
      return { topic: "Analyzing transactions", text: "The business " + v[0] + ". What is the effect on the accounting equation?", opts: [v[1]].concat(T.shuffle(all).slice(0, 3)) };
    },
    function (T, M) {
      var eq = T.int(8, 20, 1) * 1000, ar = T.int(15, 60, 1) * 100, sup = T.int(4, 12, 1) * 100, rent = T.int(10, 20, 1) * 100, wg = T.int(20, 45, 1) * 100;
      var ap = T.int(10, 30, 1) * 100, un = T.int(5, 15, 1) * 100, rev = T.int(80, 140, 1) * 100, cap = T.int(15, 25, 1) * 1000;
      var cash = ap + un + rev + cap - (eq + ar + sup + rent + wg);
      if (cash <= 0) { cap += 10000; cash += 10000; }
      return { topic: "Trial balance", text: "All of this trial balance’s balances are normal. What must the Cash balance be for the trial balance to balance?", head: true,
        table: [["Account", "Balance"], ["Cash", "?"], ["Accounts receivable", M(ar)], ["Supplies", M(sup)], ["Equipment", M(eq)], ["Accounts payable", M(ap)], ["Unearned revenue", M(un)], ["Owner’s capital", M(cap)], ["Service revenue", M(rev)], ["Rent expense", M(rent)], ["Wages expense", M(wg)]], ans: cash };
    },
    function (T, M) {
      var a = M(T.int(2, 9, 1) * 100);
      return { topic: "What a trial balance can’t catch", text: "Which error would a trial balance NOT reveal?", opts: ["Posting a " + a + " debit to Repairs expense instead of Rent expense", "Posting the debit of an entry but not the credit", "Posting a " + a + " debit correctly but the credit as a tenth of the amount", "Adding up the debit column wrongly"] };
    }
  ];

  var q2 = [
    function (T, M) {
      var m = T.int(3, 10, 1), p = T.int(10, 40, 1) * 120, months = 13 - m;
      return { topic: "Prepaid expenses", text: "On " + MONTHS[m - 1] + " 1, Harbour Bikes paid " + M(p) + " for a 12-month insurance policy and debited Prepaid insurance. What is insurance expense in the December 31 adjusting entry?", ans: p / 12 * months };
    },
    function (T, M) {
      var s0 = T.int(3, 9, 1) * 100, sp = T.int(10, 30, 1) * 100, sc = T.int(2, 8, 1) * 100;
      return { topic: "Supplies used", text: "Supplies had a balance of " + M(s0) + " at the start of the year, and " + M(sp) + " more were bought during the year. A count at year end finds " + M(sc) + " of supplies on hand. What is supplies expense for the year?", ans: s0 + sp - sc };
    },
    function (T, M) {
      var d = T.int(4, 12, 1) * 100, v = T.pick([["Tuesday", 2], ["Wednesday", 3], ["Thursday", 4]]);
      return { topic: "Accrued wages", text: "Employees earn " + M(d) + " a day in total and are paid every Friday for a Monday-to-Friday week. The year ends on a " + v[0] + ". What accrued wages should be recorded?", ans: d * v[1] };
    },
    function (T, M) {
      var n = T.pick([6, 12]), k = T.int(2, n - 1, 1), u = T.int(3, 12, 1) * n * 100;
      return { topic: "Unearned revenue", text: "A school paid " + M(u) + " in advance for " + n + " months of bike maintenance, starting " + MONTHS[12 - k] + " 1, and the shop credited Unearned revenue. How much revenue has been earned by December 31?", ans: u / n * k };
    },
    function (T, M) {
      var life = T.pick([4, 5, 6, 8]), s = T.int(1, 5, 1) * 500, base = T.int(2, 6, 1) * life * 1200, c = base + s, m = T.int(2, 10, 1);
      return { topic: "Straight-line depreciation", text: "Equipment costing " + M(c) + " with a salvage value of " + M(s) + " and a useful life of " + life + " years was bought on " + MONTHS[m - 1] + " 1. What is straight-line depreciation for the year ending December 31?", ans: base / life * (13 - m) / 12 };
    },
    function (T) {
      var v = T.pick([["accrued wages", "Expenses are understated and net income is overstated"], ["insurance that has expired", "Expenses are understated and net income is overstated"], ["revenue earned from cash received in advance", "Revenue is understated and net income is understated"]]);
      var all = ["Expenses are understated and net income is overstated", "Expenses are overstated and net income is understated", "Revenue is understated and net income is understated", "Revenue is overstated and net income is overstated"].filter(function (x) { return x !== v[1]; });
      return { topic: "Missing adjustments", text: "The bookkeeper forgets the year-end adjusting entry for " + v[0] + ". What is the effect on the income statement?", opts: [v[1]].concat(all) };
    },
    function (T) {
      var right = T.pick(["Accumulated depreciation", "Unearned revenue", "Accounts payable", "Prepaid insurance"]);
      return { topic: "Closing entries", text: "Which account is NOT closed at the end of the year?", opts: [right].concat(T.shuffle(["Service revenue", "Rent expense", "Owner’s withdrawals", "Depreciation expense", "Income summary"]).slice(0, 3)) };
    },
    function (T, M) {
      var p = T.int(20, 80, 1) * 100, r = T.pick([0, 0, T.int(2, 8, 1) * 100]);
      return { topic: "Purchase discounts", text: "Harbour Bikes buys bikes for resale for " + M(p) + ", terms 2/10, n/30, using a perpetual system." + (r ? " It returns " + M(r) + " of the bikes before paying." : "") + " How much cash does it pay if it pays within the discount period?", ans: (p - r) * 0.98, hint: CENTS, tol: 0.01 };
    },
    function (T, M) {
      var s = T.int(80, 160, 1) * 1000, ret = T.int(2, 6, 1) * 1000, dis = T.int(5, 20, 1) * 100, cogs = T.int(40, 70, 1) * 1000;
      return { topic: "Gross profit", text: "Sales were " + M(s) + ", sales returns and allowances " + M(ret) + ", sales discounts " + M(dis) + " and cost of goods sold " + M(cogs) + ". Operating expenses were " + M(T.int(10, 25, 1) * 1000) + ". What is gross profit?", ans: s - ret - dis - cogs };
    },
    function (T, M) {
      var b = [T.int(10, 30, 5), T.int(100, 140, 5)], p1 = [T.int(20, 40, 5), b[1] + T.int(5, 20, 5)], p2 = [T.int(20, 40, 5), p1[1] + T.int(5, 20, 5)];
      var units = b[0] + p1[0] + p2[0], sold = T.int(b[0] + 5, units - 10, 1), method = T.pick(["FIFO", "LIFO"]);
      var layers = method === "FIFO" ? [b, p1, p2] : [p2, p1, b], left = sold, cogs = 0;
      layers.forEach(function (l) { var u = Math.min(left, l[0]); cogs += u * l[1]; left -= u; });
      return { topic: "Inventory costing", text: "Harbour Bikes uses a periodic system. It had the bikes below and sold " + sold + " of them. What is cost of goods sold under " + method + "?", head: true,
        table: [["", "Units", "Cost per bike"], ["Beginning inventory", b[0], M(b[1])], ["Purchase, May", p1[0], M(p1[1])], ["Purchase, August", p2[0], M(p2[1])]], ans: cogs };
    }
  ];

  var q3 = [
    function (T) {
      var v = T.pick([["has large personal debts and can’t pay them", "Pressure"], ["is the only person who both takes cash from customers and records it", "Opportunity"], ["believes the job is underpaid and that any money taken will be paid back", "Rationalization"]]);
      return { topic: "The fraud triangle", text: "A cashier at the shop " + v[0] + ". Which element of the fraud triangle is this?", opts: [v[1]].concat(["Pressure", "Opportunity", "Rationalization", "Collusion"].filter(function (x) { return x !== v[1]; })) };
    },
    function (T) {
      var v = T.pick([["The person who writes the checks also reconciles the bank account. Which control is missing?", "Separation of duties"], ["Every sales receipt is pre-numbered, and each number is accounted for. Which control is this?", "Documentation procedures"], ["Cash is kept in a locked safe that only the manager can open. Which control is this?", "Physical controls"], ["An outside accountant checks the records each quarter. Which control is this?", "Independent review"]]);
      return { topic: "Internal control", text: v[0], opts: [v[1]].concat(["Separation of duties", "Documentation procedures", "Physical controls", "Independent review"].filter(function (x) { return x !== v[1]; })) };
    },
    function (T, M) {
      var f = T.pick([200, 250, 300]), a = T.int(3, 9, 1) * 10, b = T.int(4, 9, 1) * 10, c = T.int(2, 6, 1) * 10, ov = T.pick([-4, -2, 0, 3]);
      var box = f - a - b - c + ov;
      return { topic: "Petty cash", text: "The petty cash fund is " + M(f) + ". It holds receipts for postage " + M(a) + ", supplies " + M(b) + " and delivery " + M(c) + ", and " + M(box) + " in cash. How much cash is needed to replenish the fund?", ans: f - box };
    },
    function (T) {
      var v = T.pick([["A deposit made on the last day of the month that is not on the bank statement", "Add to the bank balance"], ["A check written to a supplier that has not cleared the bank", "Deduct from the bank balance"], ["A customer’s check returned by the bank marked NSF", "Deduct from the book balance"], ["The bank’s monthly service charge", "Deduct from the book balance"], ["A note receivable the bank collected for the business", "Add to the book balance"]]);
      return { topic: "Bank reconciliation items", text: "How does this item appear on a bank reconciliation? " + v[0] + ".", opts: [v[1]].concat(["Add to the bank balance", "Deduct from the bank balance", "Add to the book balance", "Deduct from the book balance"].filter(function (x) { return x !== v[1]; })) };
    },
    function (T, M) {
      var pct = T.pick([1, 1.5, 2, 2.5, 3]), cs = T.int(10, 50, 1) * 10000;
      return { topic: "Bad debts: percent of sales", text: "Credit sales for the year were " + M(cs) + ". The shop estimates that " + pct + "% of credit sales will not be collected. Using the percent-of-sales method, what is bad debt expense?", ans: cs * pct / 100 };
    },
    function (T, M) {
      var req = T.int(30, 90, 1) * 100, existing = T.int(2, 15, 1) * 100, side = T.pick(["credit", "debit"]);
      return { topic: "Bad debts: aging", text: "An aging of accounts receivable shows that the Allowance for doubtful accounts should have a " + M(req) + " credit balance. Before adjusting, the allowance has a " + M(existing) + " " + side + " balance. What is bad debt expense?", ans: side === "credit" ? req - existing : req + existing };
    },
    function (T, M) {
      var p = T.int(4, 30, 1) * 1000, r = T.pick([6, 8, 9, 10, 12]), m = T.pick([3, 4, 6, 9]);
      return { topic: "Notes receivable", text: "The shop accepts a " + m + "-month, " + r + "% note for " + M(p) + " from a customer. How much interest will it receive when the note is paid at maturity?", ans: p * r / 100 * m / 12, hint: CENTS, tol: 0.01 };
    },
    function (T, M) {
      var price = T.int(20, 60, 1) * 1000, fr = T.int(4, 15, 1) * 100, inst = T.int(5, 20, 1) * 100, ins = T.int(1, 4, 1) * 100, rep = T.int(2, 9, 1) * 100, yr = T.int(8, 15, 1) * 100;
      return { topic: "Cost of a long-term asset", text: "The shop buys a frame-alignment machine. What is the machine’s cost?", head: true,
        table: [["Item", "Amount"], ["Purchase price", M(price)], ["Freight to deliver it", M(fr)], ["Insurance while in transit", M(ins)], ["Installation", M(inst)], ["First year’s insurance after it is in use", M(yr)], ["Repair after an employee dropped a tool on it", M(rep)]], ans: price + fr + ins + inst };
    },
    function (T, M) {
      var life = T.pick([4, 5, 8, 10]), rate = 2 / life, c = T.int(4, 20, 1) * 1000 * (life === 8 ? 4 : life === 4 ? 2 : 5), s = Math.round(c * 0.05 / 100) * 100, yr = T.pick([1, 2]);
      var d1 = c * rate, ans = yr === 1 ? d1 : (c - d1) * rate;
      return { topic: "Double-declining-balance", text: "A van costing " + M(c) + " has a salvage value of " + M(s) + " and a useful life of " + life + " years. Using the double-declining-balance method, what is depreciation in year " + yr + "?", ans: ans, hint: NEAR, tol: 0.5 };
    },
    function (T, M) {
      var units = T.int(4, 12, 1) * 10000, rate = T.pick([0.25, 0.4, 0.5, 0.75, 1.2]), s = T.int(1, 5, 1) * 1000, c = units * rate + s, used = T.int(5, 30, 1) * 500;
      return { topic: "Units-of-production", text: "A wheel-truing machine costs " + M(c) + ", has a salvage value of " + M(s) + " and is expected to true " + units.toLocaleString("en-US") + " wheels over its life. This year it trued " + used.toLocaleString("en-US") + " wheels. What is depreciation for the year?", ans: used * rate };
    }
  ];

  var q4 = [
    function (T, M) {
      var c = T.int(20, 60, 1) * 1000, a = T.int(5, Math.floor(c / 1000) - 5, 1) * 1000, p = T.int(Math.max(1, (c - a) / 1000 - 6), (c - a) / 1000 + 6, 1) * 1000 + T.pick([0, 500]);
      return { topic: "Selling an asset", text: "The shop sells equipment that cost " + M(c) + ", with accumulated depreciation of " + M(a) + ", for " + M(p) + " cash. What is the gain or loss? Enter a gain as a positive number and a loss as a negative number.", ans: p - (c - a) };
    },
    function (T, M) {
      var tons = T.int(10, 50, 1) * 10000, rate = T.pick([0.5, 1, 1.5, 2, 2.5]), s = T.int(2, 10, 1) * 10000, c = tons * rate + s, mined = T.int(10, 60, 1) * 1000;
      return { topic: "Depletion", text: "A gravel pit cost " + M(c) + ", will be worth " + M(s) + " when it is used up, and is estimated to hold " + tons.toLocaleString("en-US") + " tons. This year " + mined.toLocaleString("en-US") + " tons were extracted. What is the depletion for the year?", ans: mined * rate };
    },
    function (T, M) {
      var u = T.pick([5, 8, 10, 12]), c = T.int(3, 20, 1) * u * 1000;
      return { topic: "Amortization", text: "The shop buys a patent on a bike-lock design for " + M(c) + ". The patent has 20 years of legal life left, but the design is expected to be useful for only " + u + " years. What is the annual straight-line amortization?", ans: c / u };
    },
    function (T) {
      var v = T.pick([["Replacing a delivery van’s engine, which adds three years to its life", 0], ["Adding a new loading ramp to the building", 0], ["A routine oil change for the delivery van", 1], ["Repainting the shop’s sign, as it is every few years", 1]]);
      var opts = ["Capitalize it: add it to the asset’s cost", "Expense it in the current period"];
      return { topic: "Capital or revenue expenditure", text: "How should this cost be recorded? " + v[0] + ".", opts: [opts[v[1]], opts[1 - v[1]], "Record it as a liability", "Record nothing until the asset is sold"] };
    },
    function (T, M) {
      var rate = T.pick([6, 6.5, 7, 7.5, 8]), s = T.int(5, 40, 1) * 200, ask = T.pick(["tax", "total"]);
      return { topic: "Sales tax", text: "The shop sells a bike for " + M(s) + " plus " + rate + "% sales tax. " + (ask === "tax" ? "How much sales tax payable is recorded?" : "How much cash does it collect from the customer?"), ans: ask === "tax" ? s * rate / 100 : s * (1 + rate / 100), hint: CENTS, tol: 0.01 };
    },
    function (T, M) {
      var i = T.int(4, 12, 1) * 1000, n = i * T.int(3, 6, 1);
      return { topic: "Current portion of long-term debt", text: "At year end the shop owes " + M(n) + " on a note payable. It repays " + M(i) + " of principal every year, and the next payment is due in six months. How much of the note is reported as a long-term liability?", ans: n - i };
    },
    function (T, M) {
      var p = T.int(10, 50, 1) * 1000, r = T.pick([6, 8, 9, 10, 12]), m = T.int(2, 10, 1);
      return { topic: "Accrued interest", text: "On " + MONTHS[12 - m] + " 1, the shop signed a one-year, " + r + "% note payable for " + M(p) + ", with interest due at maturity. What interest expense should be accrued on December 31?", ans: p * r / 100 * m / 12, hint: CENTS, tol: 0.01 };
    },
    function (T, M) {
      var u = T.int(4, 20, 1) * 50, pct = T.pick([2, 4, 5, 8, 10]), cost = T.int(3, 12, 1) * 10;
      return { topic: "Warranty liabilities", text: "The shop sold " + u + " e-bikes with a one-year warranty. It expects " + pct + "% of them to need a warranty repair, costing " + M(cost) + " each on average. What warranty expense should be recorded?", ans: u * pct / 100 * cost };
    },
    function (T) {
      var v = T.pick([["probable and the amount can be reasonably estimated", "Record a liability and disclose it in the notes"], ["reasonably possible", "Disclose it in the notes, but record no liability"], ["remote", "Neither record nor disclose it"]]);
      return { topic: "Contingent liabilities", text: "A customer is suing the shop. The lawyer says a loss is " + v[0] + ". How should the shop report it?", opts: [v[1]].concat(["Record a liability and disclose it in the notes", "Disclose it in the notes, but record no liability", "Neither record nor disclose it", "Record a liability only when the case is settled"].filter(function (x) { return x !== v[1]; }).slice(0, 3)) };
    },
    function (T, M) {
      var g = T.int(12, 40, 1) * 100, fit = T.int(5, 25, 1) * 10, kind = T.pick(["net", "employer"]), suta = T.pick([1, 2.5, 3.4, 5.4]);
      if (kind === "net") return { topic: "Payroll", text: "An employee earns gross pay of " + M(g) + " this period. Federal income tax withheld is " + M(fit) + ". Social Security is 6.2% and Medicare 1.45%. What is the employee’s net pay?", ans: g - fit - g * 0.0765, hint: CENTS, tol: 0.011 };
      return { topic: "Payroll", text: "An employee earns gross pay of " + M(g) + " this period, all below the tax wage limits. The employer pays Social Security 6.2%, Medicare 1.45%, FUTA 0.6% and SUTA " + suta + "%. What is the employer’s total payroll tax for this employee?", ans: g * (0.0765 + 0.006 + suta / 100), hint: CENTS, tol: 0.011 };
    }
  ];

  return {
    "1": { covers: "Weeks 1–3", minutes: 30, qs: q1 },
    "2": { covers: "Weeks 4–7", minutes: 30, qs: q2 },
    "3": { covers: "Weeks 9–11", minutes: 30, qs: q3 },
    "4": { covers: "Weeks 12–14", minutes: 30, qs: q4 }
  };
})();
