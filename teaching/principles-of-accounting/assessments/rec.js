/* ACCT 211 graded bank reconciliation. Each student gets their own October bank
   statement and Cash account (seeded from their name), completes the reconciliation,
   records the entries the books need, and submits once. Amounts are kept in cents. */
(function () {
  "use strict";
  var A = window.A211, el = A.el;
  var root = document.getElementById("assess");
  if (!root) return;
  var KEY = "acct211-bankrec-v1", S = A.store(KEY) || {};
  function save() { A.store(KEY, S); }
  function $c(c) { return A.money(c / 100, true); }
  var ACCTS = ["Cash", "Accounts receivable", "Notes receivable", "Interest revenue", "Interest expense", "Bank service charges", "Utilities expense", "Supplies expense", "Rent expense", "Accounts payable", "Sales", "Miscellaneous expense"];

  function make(name) {
    var R = A.rng("acct211|bankrec|" + name.toLowerCase()), T = A.tools(R);
    var b0 = T.int(1400000, 2600000, 1);
    var deps = [3, 9, 16, 23, 31].map(function (d) { return { d: d, amt: T.int(120000, 480000, 1) }; });
    var payees = ["North Star Cycle Wholesale, on account", "Lyon Street Properties, October rent", "Prairie Electric, electricity", "Office supply store", "Ridge Line Parts, on account", "Payroll, part-time mechanic", "Cornerstone Insurance"];
    var no = T.int(410, 470, 1), days = [2, 6, 11, 14, 20, 28, 30];
    var checks = payees.map(function (p, i) { return { no: no + i, d: days[i], payee: p, amt: T.int(8000, 260000, 1) }; });
    /* the electricity check (index 2) was recorded with two digits transposed */
    var H = T.int(1, 4, 1), a = T.int(1, 9, 1), b = T.pick([1, 2, 3, 4, 5, 6, 7, 8, 9].filter(function (x) { return x !== a; }));
    var ec = checks[2]; ec.amt = (H * 100 + a * 10 + b) * 100; ec.rec = (H * 100 + b * 10 + a) * 100;
    var cust = T.pick(["Lakeview Farms", "Prairie View Dairy", "Tracy Youth League", "Garvin Park Rentals"]);
    var nsf = T.int(15000, 60000, 1), nsfFrom = T.pick([2, 3]);
    var P = T.int(10, 40, 1) * 10000, rate = T.pick([6, 8, 9, 12]), mo = T.pick([3, 4, 6]), I = Math.round(P * rate / 100 * mo / 12);
    var sc = T.int(1500, 4500, 500) + T.pick([0, 0, 50]);

    var book = [], bank = [];
    var ev = [];
    deps.forEach(function (x) { ev.push({ d: x.d, t: "Deposit", dr: x.amt }); if (x.d < 31) bank.push({ d: x.d + 1, t: "Deposit", cr: x.amt }); });
    checks.forEach(function (x) {
      ev.push({ d: x.d, t: "Check #" + x.no + ": " + x.payee, cr: x.rec || x.amt });
      if (x.d < 28) bank.push({ d: x.d + T.int(2, 4, 1), t: "Check #" + x.no, dr: x.amt });
    });
    ev.sort(function (p, q) { return p.d - q.d || (p.dr ? -1 : 1); });
    var bal = b0; book.push({ d: 1, t: "Balance", bal: b0 });
    ev.forEach(function (x) { bal += (x.dr || 0) - (x.cr || 0); x.bal = bal; book.push(x); });
    bank.push({ d: deps[nsfFrom].d + 4, t: "NSF check returned: " + cust, dr: nsf });
    bank.push({ d: 20, t: "Collection of note receivable: principal " + $c(P) + ", interest " + $c(I), cr: P + I });
    bank.push({ d: 31, t: "Monthly service charge", dr: sc });
    bank.sort(function (p, q) { return p.d - q.d; });
    var bb = b0; bank.forEach(function (x) { bb += (x.cr || 0) - (x.dr || 0); x.bal = bb; });
    bank.unshift({ d: 1, t: "Opening balance", bal: b0 });

    var dit = deps[4].amt, oc = checks[5].amt + checks[6].amt, corr = ec.rec - ec.amt;
    var adjBank = bb + dit - oc, adjBook = bal + P + I - nsf - sc + corr;
    var diff = Math.abs(corr), errEntry = corr < 0 ? [["Utilities expense", diff, 0], ["Cash", 0, diff]] : [["Cash", diff, 0], ["Utilities expense", 0, diff]];
    return {
      b0: b0, bankEnd: bb, bookEnd: bal, book: book, bank: bank, cust: cust, nsfDeposit: deps[nsfFrom].d,
      lines: [
        { id: "dit", side: "bank", label: "Add: deposits in transit", ans: dit },
        { id: "oc", side: "bank", label: "Deduct: outstanding checks", ans: oc },
        { id: "ab", side: "bank", label: "Adjusted bank balance", ans: adjBank, total: true },
        { id: "note", side: "book", label: "Add: note and interest collected by the bank", ans: P + I },
        { id: "nsf", side: "book", label: "Deduct: NSF check", ans: nsf },
        { id: "sc", side: "book", label: "Deduct: bank service charge", ans: sc },
        { id: "err", side: "book", label: "Add or deduct: error in recording a check (enter a deduction as a negative number)", ans: corr },
        { id: "abk", side: "book", label: "Adjusted book balance", ans: adjBook, total: true }
      ],
      entries: [
        { what: "Note collected", lines: [["Cash", P + I, 0], ["Notes receivable", 0, P], ["Interest revenue", 0, I]] },
        { what: "NSF check", lines: [["Accounts receivable", nsf, 0], ["Cash", 0, nsf]] },
        { what: "Service charge", lines: [["Bank service charges", sc, 0], ["Cash", 0, sc]] },
        { what: "Check error", lines: errEntry }
      ]
    };
  }

  function cents(v) { var n = A.num(v); return n === null || isNaN(n) ? null : Math.round(n * 100); }
  function netOf(rows) {
    var m = {};
    (rows || []).forEach(function (r) {
      if (!r || !r[0]) return; var d = cents(r[1]) || 0, c = cents(r[2]) || 0;
      if (!d && !c) return; m[r[0]] = (m[r[0]] || 0) + d - c;
    });
    Object.keys(m).forEach(function (k) { if (!m[k]) delete m[k]; });
    return m;
  }
  function same(a, b) { var k = Object.keys(a); return k.length === Object.keys(b).length && k.every(function (x) { return a[x] === b[x]; }); }
  function grade(X) {
    var ans = S.ans || {}, res = { lines: [], entries: [], score: 0, bits: "" };
    X.lines.forEach(function (l) { var ok = cents(ans[l.id]) === l.ans; res.lines.push(ok); res.bits += ok ? "1" : "0"; if (ok) res.score++; });
    var used = {}, sub = [0, 1, 2, 3].map(function (i) { return netOf((S.je || {})[i]); });
    X.entries.forEach(function (e, i) {
      var want = netOf(e.lines.map(function (l) { return [l[0], l[1] / 100, l[2] / 100]; })), hit = -1;
      sub.forEach(function (s, j) { if (hit < 0 && !used[j] && same(s, want)) hit = j; });
      if (hit >= 0) used[hit] = true;
      res.entries.push(hit >= 0); res.bits += hit >= 0 ? "1" : "0"; if (hit >= 0) res.score++;
    });
    return res;
  }

  function stmt(title, sub, head, rows, f) {
    var box = el("div", "as-doc");
    box.appendChild(el("h3", "as-doctitle", title)); if (sub) box.appendChild(el("p", "as-docsub", sub));
    var t = el("table", "as-ledger"), tr = el("tr");
    head.forEach(function (h, i) { tr.appendChild(el("th", i > 1 ? "num" : null, h)); }); t.appendChild(tr);
    rows.forEach(function (r) { var tr = el("tr"); f(r).forEach(function (c, i) { tr.appendChild(el("td", i > 1 ? "num" : null, c)); }); t.appendChild(tr); });
    box.appendChild(t); return box;
  }

  function render() {
    root.innerHTML = "";
    if (!S.name) {
      root.appendChild(A.nameForm("Enter your name to open your bank statement. Your figures are generated from your name, so use it exactly as it appears in D2L.", function (v) { S.name = v; S.ans = {}; S.je = {}; save(); render(); }));
      return;
    }
    var X = make(S.name);
    if (S.end) { root.appendChild(report(X)); return; }
    var wrap = el("div", "as-rec");
    wrap.appendChild(el("p", "as-who", "Bank reconciliation for " + S.name + ". Your answers save as you type; you can leave and come back on this browser and device."));
    var docs = el("div", "as-docs");
    docs.appendChild(stmt("Second Prairie Bank · Statement of account", "Harbour Bikes · October 1–31", ["Date", "Description", "Withdrawals", "Deposits", "Balance"], X.bank, function (r) {
      return ["Oct " + r.d, r.t, r.dr ? $c(r.dr) : "", r.cr ? $c(r.cr) : "", $c(r.bal)]; }));
    docs.appendChild(stmt("Harbour Bikes · General ledger: Cash", "Last month's reconciliation had no outstanding items.", ["Date", "Description", "Debit", "Credit", "Balance"], X.book, function (r) {
      return ["Oct " + r.d, r.t, r.dr ? $c(r.dr) : "", r.cr ? $c(r.cr) : "", $c(r.bal)]; }));
    var note = el("div", "as-doc as-memo");
    note.appendChild(el("h3", "as-doctitle", "Notes from the owner"));
    [ "The check returned NSF was from " + X.cust + " and was part of the October " + X.nsfDeposit + " deposit. " + X.cust + " still owes us the money.",
      "The bank's figure for every check is the amount actually written on it.",
      "The electricity check was for October's electricity." ].forEach(function (t) { note.appendChild(el("p", null, t)); });
    docs.appendChild(note);
    wrap.appendChild(docs);
    var pd = el("button", "as-link", "Print the bank statement and ledger to work on paper"); pd.type = "button";
    pd.onclick = function () { document.body.classList.add("print-docs"); window.print(); setTimeout(function () { document.body.classList.remove("print-docs"); }, 500); };
    docs.parentNode.insertBefore(pd, docs);

    S.ans = S.ans || {}; S.je = S.je || {};
    var form = el("div", "as-recform");
    form.appendChild(el("h3", "as-doctitle", "Part 1 · Bank reconciliation, October 31"));
    function side(label, start, which) {
      var t = el("table", "as-rectab");
      var h = el("tr"); h.appendChild(el("th", null, label)); h.appendChild(el("th", "num", "")); t.appendChild(h);
      var r0 = el("tr"); r0.appendChild(el("td", null, which === "bank" ? "Balance per bank statement" : "Balance per books")); r0.appendChild(el("td", "num", $c(start))); t.appendChild(r0);
      X.lines.filter(function (l) { return l.side === which; }).forEach(function (l) {
        var tr = el("tr", l.total ? "tot" : null), inp = el("input");
        inp.type = "text"; inp.inputMode = "decimal"; inp.value = S.ans[l.id] || ""; inp.setAttribute("aria-label", l.label);
        inp.oninput = function () { S.ans[l.id] = inp.value; save(); };
        var td = el("td", "num"); td.appendChild(inp);
        tr.appendChild(el("td", null, l.label)); tr.appendChild(td); t.appendChild(tr);
      });
      return t;
    }
    var two = el("div", "as-two");
    two.appendChild(side("Bank side", X.bankEnd, "bank")); two.appendChild(side("Book side", X.bookEnd, "book"));
    form.appendChild(two);
    form.appendChild(el("p", "as-hint", "Enter amounts in dollars and cents, without signs, except for the check error. Enter 0 if an item doesn't apply."));

    form.appendChild(el("h3", "as-doctitle", "Part 2 · Journal entries the books need"));
    form.appendChild(el("p", "as-hint", "Record each entry separately, in any order. Leave unused lines blank."));
    var grid = el("div", "as-jes");
    [0, 1, 2, 3].forEach(function (i) {
      var rows = S.je[i] = S.je[i] || [["", "", ""], ["", "", ""], ["", "", ""]];
      var box = el("div", "as-je"); box.appendChild(el("p", "as-jen", "Entry " + (i + 1)));
      var t = el("table", "as-jtab"), h = el("tr");
      ["Account", "Debit", "Credit"].forEach(function (x, k) { h.appendChild(el("th", k ? "num" : null, x)); }); t.appendChild(h);
      rows.forEach(function (r, k) {
        var tr = el("tr"), s = el("select");
        s.appendChild(new Option("— account —", ""));
        ACCTS.forEach(function (a) { s.appendChild(new Option(a, a)); });
        s.value = r[0]; s.setAttribute("aria-label", "Entry " + (i + 1) + " line " + (k + 1) + " account");
        s.onchange = function () { r[0] = s.value; save(); };
        var td = el("td"); td.appendChild(s); tr.appendChild(td);
        [1, 2].forEach(function (c) {
          var inp = el("input"); inp.type = "text"; inp.inputMode = "decimal"; inp.value = r[c];
          inp.setAttribute("aria-label", "Entry " + (i + 1) + " line " + (k + 1) + (c === 1 ? " debit" : " credit"));
          inp.oninput = function () { r[c] = inp.value; save(); };
          var td2 = el("td", "num"); td2.appendChild(inp); tr.appendChild(td2);
        });
        t.appendChild(tr);
      });
      box.appendChild(t); grid.appendChild(box);
    });
    form.appendChild(grid);
    var sub = el("button", "as-btn", "Submit the reconciliation"); sub.type = "button";
    sub.onclick = function () {
      if (!window.confirm("Submit your bank reconciliation? You can submit only once, and you can't change it afterwards.")) return;
      S.end = Date.now(); save(); render(); window.scrollTo(0, 0);
    };
    form.appendChild(sub);
    wrap.appendChild(form);
    root.appendChild(wrap);
  }

  function report(X) {
    var g = grade(X), box = el("div", "as-report"), total = X.lines.length + X.entries.length;
    box.appendChild(el("p", "as-kicker", "ACCT 211 · Graded assignment report"));
    box.appendChild(el("h2", "as-rtitle", "Bank reconciliation: Harbour Bikes, October"));
    box.appendChild(A.facts([["Student", S.name], ["Score", g.score + " / " + total + " (" + Math.round(g.score / total * 100) + "%)"], ["Submitted", A.local(S.end)]]));
    var t = el("table", "as-rtab"), h = el("tr");
    ["Item", "Your answer", "Result"].forEach(function (x) { h.appendChild(el("th", null, x)); }); t.appendChild(h);
    function row(a, b, ok) { var tr = el("tr"); tr.appendChild(el("td", null, a)); tr.appendChild(el("td", "num", b)); tr.appendChild(el("td", ok ? "ok" : "no", ok ? "Correct" : "Incorrect")); t.appendChild(tr); }
    X.lines.forEach(function (l, i) { var v = cents((S.ans || {})[l.id]); row((l.side === "bank" ? "Bank side · " : "Book side · ") + l.label.replace(/ \(enter.*\)$/, ""), v === null ? "—" : $c(v), g.lines[i]); });
    X.entries.forEach(function (e, i) { row("Journal entry · " + e.what, "", g.entries[i]); });
    box.appendChild(t);
    var jw = el("div", "as-rjes"); jw.appendChild(el("p", "as-rsub", "Your journal entries"));
    [0, 1, 2, 3].forEach(function (i) {
      var rows = ((S.je || {})[i] || []).filter(function (r) { return r[0] || r[1] || r[2]; });
      var p = el("p", "as-rje"); p.appendChild(el("b", null, "Entry " + (i + 1) + ": "));
      p.appendChild(document.createTextNode(rows.length ? rows.map(function (r) { var d = cents(r[1]), c = cents(r[2]); return (r[0] || "(no account)") + (d ? " Dr " + $c(d) : "") + (c ? " Cr " + $c(c) : ""); }).join("; ") : "blank"));
      jw.appendChild(p);
    });
    box.appendChild(jw);
    var rec = ["BR", S.name.replace(/\|/g, "/"), A.utcMin(S.end), g.score + "/" + total, g.bits].join("|");
    box.appendChild(A.signature(rec));
    return box;
  }

  render();
})();
