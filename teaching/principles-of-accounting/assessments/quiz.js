/* ACCT 211 timed quizzes. One attempt per quiz; the timer runs from Start and keeps
   running if the page is closed; the quiz submits itself when time is up. */
(function () {
  "use strict";
  var A = window.A211, el = A.el;
  var root = document.getElementById("assess");
  if (!root) return;
  var QID = root.getAttribute("data-quiz"), Q = window.ACCT211_QUIZZES[QID];
  var KEY = "acct211-quiz-" + QID + "-v1";
  var S = A.store(KEY) || {};
  function save() { A.store(KEY, S); }
  var LIMIT = Q.minutes * 60000, timer = null;

  function build(name) {
    var R = A.rng("acct211|quiz" + QID + "|" + name.toLowerCase()), T = A.tools(R);
    return Q.qs.map(function (make) {
      var q = make(T, A.money);
      if (q.opts) {
        var order = T.shuffle(q.opts.map(function (_, i) { return i; }));
        q.shown = order.map(function (i) { return q.opts[i]; });
        q.correct = order.indexOf(0); /* opts are written with the right answer first */
      }
      return q;
    });
  }
  function mark(q, v) {
    if (v == null || v === "") return false;
    if (q.opts) return +v === q.correct;
    var n = A.num(v); return n !== null && !isNaN(n) && Math.abs(n - q.ans) <= (q.tol == null ? 0.5 : q.tol);
  }

  function render() {
    root.innerHTML = "";
    clearInterval(timer);
    if (!S.name) {
      root.appendChild(A.nameForm("Enter your name to see the rules. Your questions are generated from your name, so use it exactly as it appears in D2L.", function (v) { S.name = v; save(); render(); }));
      return;
    }
    if (S.end) return root.appendChild(report());
    if (!S.start) return root.appendChild(intro());
    if (Date.now() >= S.start + LIMIT) { submit(true); return; }
    root.appendChild(paper());
  }

  function intro() {
    var box = el("div", "as-intro");
    box.appendChild(A.facts([["Student", S.name], ["Covers", Q.covers], ["Questions", Q.qs.length + ", 1 point each"], ["Time", Q.minutes + " minutes"], ["Attempts", "One"]]));
    var ul = el("ul", "as-rules");
    ["The timer starts when you press Start and keeps running if you leave or close this page.",
     "Your answers save as you go. When time runs out, the quiz submits what you have.",
     "You may use your textbook, notes and a calculator, but not help from anyone else.",
     "Use the same browser and device from start to finish.",
     "When you submit, print the report or save it as a PDF and upload it to D2L."].forEach(function (t) { ul.appendChild(el("li", null, t)); });
    box.appendChild(ul);
    var go = el("button", "as-btn", "Start the quiz"); go.type = "button";
    go.onclick = function () { if (!window.confirm("Start Quiz " + QID + " now? You will have " + Q.minutes + " minutes.")) return; S.start = Date.now(); S.ans = {}; save(); render(); };
    box.appendChild(go);
    if (!S.start) {
      var ch = el("button", "as-link", "Not " + S.name + "? Change the name"); ch.type = "button";
      ch.onclick = function () { delete S.name; save(); render(); };
      box.appendChild(ch);
    }
    return box;
  }

  function paper() {
    var qs = build(S.name), wrap = el("div", "as-quiz");
    var bar = el("div", "as-timer"); bar.setAttribute("role", "timer");
    var left = el("span", "as-left"), prog = el("span", "as-prog");
    bar.appendChild(el("span", null, "Quiz " + QID + " · " + S.name)); bar.appendChild(prog); bar.appendChild(left);
    wrap.appendChild(bar);
    function answered() { return Object.keys(S.ans).filter(function (k) { return S.ans[k] !== "" && S.ans[k] != null; }).length; }
    function tick() {
      var ms = S.start + LIMIT - Date.now();
      if (ms <= 0) { submit(true); return; }
      var m = Math.floor(ms / 60000), s = Math.floor(ms % 60000 / 1000);
      left.textContent = m + ":" + (s < 10 ? "0" : "") + s + " left";
      bar.classList.toggle("low", ms < 5 * 60000);
      prog.textContent = answered() + " of " + qs.length + " answered";
    }
    qs.forEach(function (q, i) {
      var f = el("fieldset", "as-q");
      var lg = el("legend"); lg.appendChild(el("span", "as-qn", "Question " + (i + 1))); f.appendChild(lg);
      f.appendChild(el("p", "as-qtext", q.text));
      if (q.table) {
        var t = el("table", "as-qtab");
        q.table.forEach(function (r, ri) { var tr = el("tr"); r.forEach(function (c, ci) { tr.appendChild(el(ri === 0 && q.head ? "th" : "td", ci > 0 && /^[−$\d(]/.test(String(c)) ? "num" : null, String(c))); }); t.appendChild(tr); });
        f.appendChild(t);
      }
      if (q.opts) {
        q.shown.forEach(function (o, k) {
          var lab = el("label", "as-opt"), r = el("input");
          r.type = "radio"; r.name = "q" + i; r.value = String(k); r.checked = S.ans[i] === String(k);
          r.onchange = function () { S.ans[i] = String(k); save(); tick(); };
          lab.appendChild(r); lab.appendChild(document.createTextNode(" " + o)); f.appendChild(lab);
        });
      } else {
        var row = el("div", "as-numrow"), inp = el("input");
        inp.type = "text"; inp.inputMode = "decimal"; inp.value = S.ans[i] || ""; inp.setAttribute("aria-label", "Answer to question " + (i + 1));
        inp.oninput = function () { S.ans[i] = inp.value; save(); tick(); };
        row.appendChild(el("span", null, "$")); row.appendChild(inp);
        f.appendChild(row);
        if (q.hint) f.appendChild(el("p", "as-hint", q.hint));
      }
      wrap.appendChild(f);
    });
    var sub = el("button", "as-btn", "Submit the quiz"); sub.type = "button";
    sub.onclick = function () {
      var n = qs.length - answered();
      if (!window.confirm((n ? n + " question" + (n === 1 ? " is" : "s are") + " unanswered. " : "") + "Submit Quiz " + QID + "? You can't change your answers afterwards.")) return;
      submit(false);
    };
    wrap.appendChild(sub);
    tick(); timer = setInterval(tick, 1000);
    return wrap;
  }

  function submit(auto) {
    clearInterval(timer);
    if (S.end) return;
    S.end = Math.min(Date.now(), S.start + LIMIT); S.auto = !!auto; save();
    render(); window.scrollTo(0, 0);
  }

  function report() {
    var qs = build(S.name), bits = "", score = 0;
    var box = el("div", "as-report");
    box.appendChild(el("p", "as-kicker", "ACCT 211 · Graded quiz report"));
    box.appendChild(el("h2", "as-rtitle", "Quiz " + QID + ": " + Q.covers));
    var t = el("table", "as-rtab"), h = el("tr");
    ["", "Topic", "Your answer", "Result"].forEach(function (x) { h.appendChild(el("th", null, x)); }); t.appendChild(h);
    qs.forEach(function (q, i) {
      var v = (S.ans || {})[i], ok = mark(q, v); if (ok) score++; bits += ok ? "1" : "0";
      var shown = v == null || v === "" ? "—" : q.opts ? q.shown[+v] : (isNaN(A.num(v)) ? v : A.money(A.num(v)));
      var tr = el("tr"); tr.appendChild(el("td", null, String(i + 1))); tr.appendChild(el("td", null, q.topic)); tr.appendChild(el("td", "ans", shown));
      tr.appendChild(el("td", ok ? "ok" : "no", ok ? "Correct" : ((S.ans || {})[i] ? "Incorrect" : "Not answered"))); t.appendChild(tr);
    });
    var used = Math.round((S.end - S.start) / 1000), mm = Math.floor(used / 60), ss = used % 60;
    var usedTxt = mm + "m" + (ss < 10 ? "0" : "") + ss + "s" + (S.auto ? " auto" : "");
    box.appendChild(A.facts([["Student", S.name], ["Score", score + " / " + qs.length + " (" + Math.round(score / qs.length * 100) + "%)"],
      ["Started", A.local(S.start)], ["Submitted", A.local(S.end) + (S.auto ? " (time ran out)" : "")], ["Time used", mm + " min " + ss + " s of " + Q.minutes + " min"]]));
    box.appendChild(t);
    var rec = ["Q" + QID, S.name.replace(/\|/g, "/"), A.utcMin(S.start), usedTxt, score + "/" + qs.length, bits].join("|");
    box.appendChild(A.signature(rec));
    return box;
  }

  render();
})();
