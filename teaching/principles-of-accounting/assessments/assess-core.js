/* ACCT 211 graded assessments: shared helpers.
   Each student's numbers come from a seeded generator keyed on the assessment and their
   name, so the same student always sees the same questions and classmates see different
   figures. Reports are signed with RRBGrade.code (../books/grade.js). */
window.A211 = (function () {
  "use strict";
  function h(s) { var x = 2166136261 >>> 0; for (var i = 0; i < s.length; i++) { x ^= s.charCodeAt(i); x = Math.imul(x, 16777619) >>> 0; } return x >>> 0; }
  function rng(seed) {
    var a = h(seed);
    return function () {
      a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function tools(R) {
    return {
      int: function (lo, hi, step) { step = step || 1; var n = Math.floor((hi - lo) / step) + 1; return lo + step * Math.floor(R() * n); },
      pick: function (a) { return a[Math.floor(R() * a.length)]; },
      shuffle: function (a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(R() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
    };
  }
  function money(v, cents) {
    var neg = v < 0; v = Math.abs(Math.round(v * 100) / 100);
    var s = v.toLocaleString("en-US", { minimumFractionDigits: cents || v % 1 ? 2 : 0, maximumFractionDigits: 2 });
    return (neg ? "−" : "") + "$" + s;
  }
  function num(v) {
    v = String(v == null ? "" : v).trim().replace(/[$,\s]/g, "").replace(/[−–]/g, "-").replace(/^\((.*)\)$/, "-$1");
    if (v === "") return null;
    var n = Number(v); return isNaN(n) ? NaN : n;
  }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function normName(s) { return String(s || "").trim().replace(/\s+/g, " "); }
  function utcMin(ms) { return new Date(ms).toISOString().slice(0, 16) + "Z"; }
  function local(ms) { return new Date(ms).toLocaleString("en-US", { dateStyle: "medium", timeStyle: "short" }); }
  function store(key, val) {
    if (val === undefined) { try { return JSON.parse(localStorage.getItem(key)) || null; } catch (e) { return null; } }
    try { localStorage.setItem(key, JSON.stringify(val)); } catch (e) {}
  }
  /* the name form shared by every assessment */
  function nameForm(intro, onName) {
    var f = el("form", "as-name");
    f.appendChild(el("p", null, intro));
    var lab = el("label", null, "Your full name, as it appears in D2L"), inp = el("input"), go = el("button", "as-btn", "Continue");
    inp.type = "text"; inp.id = "as-name-in"; inp.autocomplete = "name"; inp.required = true; lab.htmlFor = "as-name-in"; go.type = "submit";
    inp.value = store("acct211-name") || "";
    var row = el("div", "as-row"); row.appendChild(inp); row.appendChild(go);
    f.appendChild(lab); f.appendChild(row);
    f.onsubmit = function (e) {
      e.preventDefault(); var v = normName(inp.value); if (v.length < 2) return;
      store("acct211-name", v); onName(v);
    };
    return f;
  }
  function facts(rows) {
    var dl = el("dl", "as-facts");
    rows.forEach(function (r) { dl.appendChild(el("dt", null, r[0])); dl.appendChild(el("dd", null, r[1])); });
    return dl;
  }
  function signature(rec) {
    var box = el("div");
    var rp = el("p", "as-rec"); rp.appendChild(el("span", null, "Record: ")); rp.appendChild(el("code", null, rec)); box.appendChild(rp);
    var cp = el("p", "as-rec"); cp.appendChild(el("span", null, "Check code: ")); cp.appendChild(el("code", "as-code", window.RRBGrade.code(rec))); box.appendChild(cp);
    box.appendChild(el("p", "as-help", "Print this report or save it as a PDF, and upload it to the matching assignment in D2L."));
    var pr = el("button", "as-btn", "Print or save as PDF"); pr.type = "button";
    pr.onclick = function () { window.print(); };
    box.appendChild(pr);
    return box;
  }
  return { rng: rng, tools: tools, money: money, num: num, el: el, normName: normName, utcMin: utcMin, local: local, store: store, nameForm: nameForm, facts: facts, signature: signature };
})();
