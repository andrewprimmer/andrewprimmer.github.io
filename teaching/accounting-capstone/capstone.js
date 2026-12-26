/* ACCT 445 Accounting Capstone: workspaces that save in the student's own browser,
   back up to a file, and print to PDF for D2L. Nothing is sent anywhere. */
(function () {
'use strict';
var OUT = [
  ['1.1a', 'Financial and management accounting'], ['1.1b', 'Financial statement preparation and analysis'],
  ['1.1c', 'Internal controls'], ['1.1d', 'Taxation'], ['1.1e', 'Auditing'],
  ['1.2', 'Supporting analysis with standards'], ['1.3', 'Researching professional standards'],
  ['2.1', 'Written and oral communication'], ['2.2', 'Digital communication'],
  ['3.1', 'Weighing arguments for and against'], ['3.2', 'Solving complex problems'],
  ['4.1', 'Applying codes of ethics'], ['4.2', 'Recognizing ethical issues']
];
var CASE = [
  { n: 'issue', l: 'The issue', t: 'area', h: 'One or two sentences. What must be decided, and why does it matter to users of the numbers?' },
  { n: 'facts', l: 'The facts that matter', t: 'area', h: 'Only the facts that affect the answer.' },
  { n: 'guidance', l: 'Guidance', t: 'area', h: 'The paragraphs or principles you rely on, cited, and what each one requires in your own words.' },
  { n: 'alts', l: 'Alternatives', t: 'area', h: 'Each reasonable treatment, with the strongest argument for it.' },
  { n: 'analysis', l: 'Analysis and calculations', t: 'area', h: 'Apply the guidance to the facts. Answer every numbered question.' },
  { n: 'conc', l: 'Conclusion and recommendation', t: 'area', h: 'Commit to one answer. Say what would change your mind.' },
  { n: 'src', l: 'Sources, and anyone you worked with', t: 'area' }
];
var DOCS = {
  journal: { title: 'Tax clinic journal', add: 'Add a session', item: 'Session',
    head: [{ n: 'site', l: 'Clinic site', t: 'text' }, { n: 'first', l: 'Before you start: what do you expect to find hard?', t: 'area', w: 150 }],
    rep: [{ n: 'date', l: 'Date', t: 'date' }, { n: 'hours', l: 'Hours worked and role', t: 'text', h: 'For example: 3 hours, preparer. Do not name or describe a client.' },
      { n: 'learn', l: 'What did a mistake or a hard moment teach you?', t: 'area' },
      { n: 'grow', l: 'How are you developing as an accountant?', t: 'area' },
      { n: 'mission', l: 'What will you do differently to serve the clinic better?', t: 'area' }], repMax: 500,
    tail: [{ n: 'last', l: 'Looking back over the season: what does a professional owe the community?', t: 'area', w: 400 }] },
  proposal: { title: 'Research proposal',
    head: [{ n: 'q', l: 'Your question', t: 'text', h: 'Phrase it so the answer is a decision: "Should…?" or "Which…?"' },
      { n: 'who', l: 'Who has to decide, and who is affected?', t: 'area', w: 120 },
      { n: 'now', l: 'What happens now? Name the standard, law or practice.', t: 'area', w: 150 },
      { n: 'a', l: 'Alternative 1, and the best argument for it', t: 'area', w: 150 },
      { n: 'b', l: 'Alternative 2, and the best argument for it', t: 'area', w: 150 },
      { n: 'pos', l: 'Your position for now', t: 'area', w: 100, h: 'You can change it. What evidence would change it?' },
      { n: 'src', l: 'Three sources you have already found', t: 'area', h: 'At least one must be a primary source: a standard, statute, exposure draft or comment letter.' }] },
  bib: { title: 'Annotated bibliography', add: 'Add a source', item: 'Source',
    head: [{ n: 'q', l: 'Your research question', t: 'text' }],
    rep: [{ n: 'cite', l: 'Full citation', t: 'area', h: 'APA style, with a link if there is one.' },
      { n: 'type', l: 'Type of source', t: 'select', o: ['Primary: standard, law or regulator', 'Peer-reviewed research', 'Professional firm or body', 'Professional magazine or news', 'Other'] },
      { n: 'says', l: 'What it argues or requires', t: 'area' }, { n: 'trust', l: 'How far can you rely on it?', t: 'area', h: 'Who wrote it, and what do they gain?' },
      { n: 'use', l: 'How it supports or challenges your position', t: 'area' }], repMax: 250 },
  portfolio: { title: 'Learning portfolio', add: 'Add an artifact', item: 'Artifact', cover: true,
    head: [{ n: 'intro', l: 'Who you are as an accountant, in one paragraph', t: 'area', w: 200 }],
    rep: [{ n: 'name', l: 'Artifact', t: 'text', h: 'The title of the paper, workbook, return, presentation or project.' },
      { n: 'where', l: 'Course or job, and when', t: 'text' },
      { n: 'lo', l: 'Learning objective it supports', t: 'select', o: OUT.map(function (x) { return x[0] + ' ' + x[1]; }), h: 'If one artifact supports two objectives, add it twice with a separate explanation for each.' },
      { n: 'why', l: 'How it shows you met that objective', t: 'area', h: 'Point to specific parts of the artifact. Explain, do not describe.' },
      { n: 'rev', l: 'What you revised for the portfolio, and why', t: 'area' }], repMax: 500,
    tail: [{ n: 'refl', l: 'Overall reflection', t: 'area', h: 'Up to 8 pages. Take the four goals in turn and argue that your artifacts, together, show you have met each one.', tall: 1 }] }
};
for (var ci = 1; ci <= 5; ci++) DOCS['case' + ci] = { title: 'Case ' + ci + ' analysis', head: CASE };

function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; }
function words(s) { s = (s || '').trim(); return s ? s.split(/\s+/).length : 0; }
function get(k) { try { return JSON.parse(localStorage.getItem('acct445-' + k)); } catch (e) { return null; } }
function put(k, v) { try { localStorage.setItem('acct445-' + k, JSON.stringify(v)); return true; } catch (e) { return false; } }
function sheet(title, name, build) {
  var old = document.querySelector('.pr-sheet'); if (old) old.remove();
  var s = el('div', 'pr-sheet'); s.appendChild(el('h1', null, title));
  s.appendChild(el('p', null, 'ACCT 445 Accounting Capstone · ' + (name || 'Name not entered') + ' · Printed ' + new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' })));
  build(s); document.body.appendChild(s); document.body.classList.add('printing');
  var done = function () { document.body.classList.remove('printing'); window.removeEventListener('afterprint', done); };
  window.addEventListener('afterprint', done); window.print();
}

function Doc(root) {
  var key = root.dataset.doc, D = DOCS[key], S = get(key) || {}, saved, title = root.dataset.title || D.title;
  S.f = S.f || {}; S.r = S.r || [];
  if (D.rep && !S.r.length) S.r.push({});
  function save() {
    var ok = put(key, S);
    if (saved) saved.textContent = ok ? 'Saved in this browser ' + new Date().toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }) : 'This browser is blocking storage, so nothing is saved. Print or back up before you leave.';
    if (D.cover) cover();
  }
  function field(f, obj, id) {
    var r = el('div', 'doc-row'), l = el('label', null, f.l), i, c; l.htmlFor = id; r.appendChild(l);
    if (f.h) { var h = el('span', 'doc-hint', f.h); h.id = id + '-h'; r.appendChild(h); }
    if (f.t === 'area') { i = el('textarea'); if (f.tall) i.style.minHeight = '20rem'; }
    else if (f.t === 'select') { i = el('select'); i.appendChild(new Option('Choose…', '')); f.o.forEach(function (o) { i.appendChild(new Option(o, o)); }); }
    else { i = el('input'); i.type = f.t; }
    i.id = id; if (f.h) i.setAttribute('aria-describedby', id + '-h'); i.value = obj[f.n] || ''; r.appendChild(i);
    function count() { if (!c) return; var n = words(i.value); c.textContent = n + (f.w ? ' of about ' + f.w : '') + ' words'; c.className = 'doc-count' + (f.w && n > f.w * 1.1 ? ' over' : ''); }
    if (f.t === 'area') { c = el('span', 'doc-count'); r.appendChild(c); count(); }
    i.oninput = i.onchange = function () { obj[f.n] = i.value; count(); save(); if (obj._t) obj._t(); };
    return r;
  }
  var cov;
  function cover() {
    cov.innerHTML = '';
    OUT.forEach(function (o) { var on = S.r.some(function (r) { return (r.lo || '').split(' ')[0] === o[0] && r.name && r.why; }); cov.appendChild(el('span', on ? 'on' : '', o[0] + ' ' + o[1])); });
  }
  function draw() {
    root.innerHTML = '';
    if (D.cover) { root.appendChild(el('p', 'doc-hint', 'Objectives covered so far. Each one lights up once an artifact has a name and an explanation.')); cov = el('div', 'cover'); root.appendChild(cov); cover(); }
    root.appendChild(field({ n: 'name', l: 'Your name', t: 'text' }, S.f, key + '-name'));
    D.head.forEach(function (f) { root.appendChild(field(f, S.f, key + '-' + f.n)); });
    if (D.rep) {
      S.r.forEach(function (o, k) {
        var b = el('div', 'doc-entry'), h = el('h3', null, D.item + ' ' + (k + 1)); 
        if (S.r.length > 1) {
          var d = el('button', 'doc-del', 'Remove'); d.type = 'button'; d.setAttribute('aria-label', 'Remove ' + D.item + ' ' + (k + 1));
          d.onclick = function () { if (confirm('Remove ' + D.item.toLowerCase() + ' ' + (k + 1) + '? This cannot be undone.')) { S.r.splice(k, 1); save(); draw(); } }; h.appendChild(d);
        }
        b.appendChild(h);
        D.rep.forEach(function (f) { b.appendChild(field(f, o, key + '-' + k + '-' + f.n)); });
        if (D.repMax) {
          var t = el('span', 'doc-count'), tot = function () { var n = 0; D.rep.forEach(function (f) { if (f.t === 'area') n += words(o[f.n]); }); t.textContent = D.item + ' total: ' + n + ' of about ' + D.repMax + ' words'; t.className = 'doc-count' + (n > D.repMax * 1.1 ? ' over' : ''); };
          Object.defineProperty(o, '_t', { value: tot, enumerable: false, configurable: true }); tot(); b.appendChild(t);
        }
        root.appendChild(b);
      });
      var a = el('button', 'ex-btn ghost', '+ ' + D.add); a.type = 'button'; a.style.marginTop = '14px';
      a.onclick = function () { S.r.push({}); save(); draw(); var e = root.querySelectorAll('.doc-entry'); e[S.r.length - 1].querySelector('input,textarea').focus(); };
      root.appendChild(a);
    }
    (D.tail || []).forEach(function (f, i) { var r = field(f, S.f, key + '-' + f.n); if (!i) r.classList.add('doc-entry'); root.appendChild(r); });
    var act = el('div', 'doc-actions'), p = el('button', 'ex-btn', 'Print or save as PDF'), bk = el('button', 'ex-btn ghost', 'Back up to a file'), im = el('button', 'ex-btn ghost', 'Restore a backup'), file = el('input');
    [p, bk, im].forEach(function (b) { b.type = 'button'; act.appendChild(b); });
    file.type = 'file'; file.accept = '.json'; file.hidden = true; act.appendChild(file); saved = el('span', 'doc-saved', 'Saves in this browser as you type'); saved.setAttribute('role', 'status'); act.appendChild(saved);
    root.appendChild(act);
    p.onclick = function () {
      sheet(title, S.f.name, function (s) {
        function out(f, o, tag) { if (!o[f.n]) return; s.appendChild(el(tag, null, f.l)); s.appendChild(el('p', null, o[f.n])); }
        D.head.forEach(function (f) { out(f, S.f, 'h2'); });
        if (D.rep) S.r.forEach(function (o, k) { if (!D.rep.some(function (f) { return o[f.n]; })) return; s.appendChild(el('h2', null, D.item + ' ' + (k + 1))); D.rep.forEach(function (f) { out(f, o, 'h3'); }); });
        (D.tail || []).forEach(function (f) { out(f, S.f, 'h2'); });
      });
    };
    bk.onclick = function () { var a = el('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify({ acct445: key, data: S }, null, 1)], { type: 'application/json' })); a.download = 'ACCT445-' + key + '.json'; a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000); };
    im.onclick = function () { file.click(); };
    file.onchange = function () {
      var r = new FileReader(); r.onload = function () {
        var j; try { j = JSON.parse(r.result); } catch (e) {}
        if (!j || j.acct445 !== key || !j.data || typeof j.data.f !== 'object' || (j.data.r && !Array.isArray(j.data.r))) { alert('That file is not a backup of this workspace.'); return; }
        if (confirm('Replace what is on this page with the backup?')) { S = { f: j.data.f || {}, r: j.data.r || [] }; if (D.rep && !S.r.length) S.r.push({}); save(); draw(); }
      }; if (file.files[0]) r.readAsText(file.files[0]); file.value = '';
    };
  }
  draw();
}

/* Practice record: listens to the tax clinic tool */
function Record(root) {
  var R = get('returns') || { name: '', log: [] }, seen = false, NEED_R = 4;
  var ids = ['kayla', 'maria', 'nguyen', 'dale', 'ruth', 'jamal'], cur = null;
  function stats() {
    var cb = ids.filter(function (i) { return R.log.some(function (x) { return x.id === i && x.right === x.total; }); }).length;
    var rn = R.log.filter(function (x) { return x.id === 'random' && x.right === x.total && !x.sol; }).length;
    return { cb: cb, rn: rn };
  }
  function draw() {
    var s = stats(); root.innerHTML = '';
    var r = el('div', 'doc-row'), l = el('label', null, 'Your name'), i = el('input'); l.htmlFor = 'rec-name'; i.id = 'rec-name'; i.type = 'text'; i.value = R.name; i.oninput = function () { R.name = i.value; put('returns', R); }; r.appendChild(l); r.appendChild(i); root.appendChild(r);
    root.appendChild(el('p', null, 'Casebook clients completed: ' + s.cb + ' of 6. Random clients completed without opening the solution: ' + Math.min(s.rn, NEED_R) + ' of ' + NEED_R + '.' + (s.cb === 6 && s.rn >= NEED_R ? ' Ready to submit.' : '')));
    root.appendChild(table());
    var a = el('div', 'doc-actions'), p = el('button', 'ex-btn', 'Print or save as PDF'); p.type = 'button';
    p.onclick = function () { sheet('Tax clinic practice record', R.name, function (d) { var t = stats(); d.appendChild(el('p', null, 'Casebook clients completed: ' + t.cb + ' of 6\nRandom clients completed without opening the solution: ' + t.rn + ' (4 required)')); d.appendChild(table()); }); };
    a.appendChild(p); a.appendChild(el('span', 'doc-saved', 'Every check is recorded in this browser')); root.appendChild(a);
  }
  function table() {
    if (!R.log.length) return el('p', 'doc-hint', 'No returns checked yet. Prepare one above and press Check my return.');
    var w = el('div', 'tablewrap'), t = el('table'), h = el('tr'); ['Date', 'Client', 'Lines correct', 'Solution opened first'].forEach(function (x) { h.appendChild(el('th', null, x)); }); t.appendChild(h);
    R.log.forEach(function (x) { var r = el('tr'); [x.d, x.name, x.right + ' of ' + x.total, x.sol ? 'Yes' : 'No'].forEach(function (y) { r.appendChild(el('td', null, y)); }); t.appendChild(r); });
    w.appendChild(t); return w;
  }
  document.addEventListener('clinic:load', function (e) { if (!e.detail.same) seen = false; });
  document.addEventListener('clinic:solution', function () { seen = true; });
  document.addEventListener('clinic:check', function (e) {
    var d = e.detail, last = R.log[R.log.length - 1];
    if (last && last.key === d.key && last.right === last.total) return;               // already finished this one
    if (last && last.key === d.key) R.log.pop();                                       // keep the latest attempt at the same client
    R.log.push({ key: d.key, id: d.id, name: d.name, right: d.right, total: d.total, sol: seen, d: new Date().toLocaleDateString('en-US') });
    if (R.log.length > 80) R.log.shift(); put('returns', R); draw();
  });
  draw();
}

/* Week checklists */
function Checks(ul) {
  var k = 'week-' + ul.dataset.week, S = get(k) || {};
  ul.querySelectorAll('input').forEach(function (i, n) { i.checked = !!S[n]; i.onchange = function () { S[n] = i.checked; put(k, S); }; });
}

/* Practice exam */
function Exam(root) {
  var B = window.CAP_EXAM, timer;
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function start(area, timed) {
    var qs = shuffle(B.q.filter(function (q) { return area === 'all' || q.a === area; })), ans = [], left = Math.round(qs.length * 1.5) * 60, over = false;
    root.innerHTML = ''; var top = el('div', 'mf-top'), prog = el('span'), clock = el('span'); top.appendChild(prog); top.appendChild(clock); root.appendChild(top);
    var body = el('div'); root.appendChild(body);
    function upd() { prog.textContent = ans.filter(function (x) { return x != null; }).length + ' of ' + qs.length + ' answered'; } upd();
    qs.forEach(function (q, n) {
      var d = el('div', 'mf-q'), g = el('div', 'ex-options'); d.appendChild(el('p', 'ex-kind', 'Question ' + (n + 1))); var qq = el('p', 'ex-q', q.q); qq.id = 'mfq' + n; d.appendChild(qq);
      g.setAttribute('role', 'radiogroup'); g.setAttribute('aria-labelledby', 'mfq' + n);
      shuffle(q.o.map(function (o, i) { return i; })).forEach(function (oi) { var l = el('label', 'ex-opt'), r = el('input'); r.type = 'radio'; r.name = 'mf' + n; r.onchange = function () { ans[n] = oi; upd(); }; l.dataset.o = oi; l.appendChild(r); l.appendChild(el('span', null, q.o[oi])); g.appendChild(l); });
      d.appendChild(g); body.appendChild(d);
    });
    var act = el('div', 'doc-actions'), sub = el('button', 'ex-btn', 'Submit answers'), note = el('span', 'doc-saved'); sub.type = 'button'; note.setAttribute('role', 'status'); act.appendChild(sub); act.appendChild(note); root.appendChild(act);
    var armed = false;
    sub.onclick = function () { var miss = qs.length - ans.filter(function (x) { return x != null; }).length; if (miss && !armed) { armed = true; note.textContent = miss + ' unanswered. Press Submit again to finish anyway.'; return; } finish(false); };
    if (timed) { var tick = function () { clock.textContent = Math.floor(left / 60) + ':' + ('0' + left % 60).slice(-2) + ' left'; if (left-- <= 0) finish(true); }; tick(); timer = setInterval(tick, 1000); }
    function finish(out) {
      if (over) return; over = true; clearInterval(timer); act.remove(); clock.textContent = out ? 'Time is up' : 'Finished';
      var by = {}, right = 0;
      qs.forEach(function (q, n) {
        var ok = ans[n] === 0; by[q.a] = by[q.a] || [0, 0]; by[q.a][1]++; if (ok) { right++; by[q.a][0]++; }
        var d = body.children[n]; d.querySelectorAll('.ex-opt').forEach(function (l) { l.querySelector('input').disabled = true; if (l.dataset.o === '0') l.classList.add('right'); else if (+l.dataset.o === ans[n]) l.classList.add('wrong'); });
        var f = el('div', 'ex-feedback' + (ok ? ' ok' : '')); f.appendChild(el('p', 'ex-msg', ok ? 'Correct' : ans[n] == null ? 'Not answered' : 'Not quite')); f.appendChild(el('p', 'ex-why', q.w)); d.appendChild(f);
      });
      var res = el('div', 'doc'), h = el('h3', null, right + ' of ' + qs.length + ' correct (' + Math.round(100 * right / qs.length) + '%)'); h.tabIndex = -1; h.style.marginTop = 0; res.appendChild(h);
      function tab(links) { var t = el('table'), hr = el('tr'); ['Area', 'Score', links ? 'Review' : null].forEach(function (x) { if (x) hr.appendChild(el('th', null, x)); }); t.appendChild(hr);
        Object.keys(B.areas).forEach(function (a) { if (!by[a]) return; var r = el('tr'); r.appendChild(el('td', null, B.areas[a][0])); r.appendChild(el('td', null, by[a][0] + ' of ' + by[a][1])); if (links) { var c = el('td'), k = el('a', null, B.areas[a][1]); k.href = B.areas[a][2]; c.appendChild(k); r.appendChild(c); } t.appendChild(r); }); return t; }
      res.appendChild(tab(true)); var ac = el('div', 'doc-actions'), p = el('button', 'ex-btn', 'Print or save as PDF'), again = el('button', 'ex-btn ghost', 'Start again'), nm = el('input'); p.type = again.type = 'button';
      var row = el('div', 'doc-row'), nl = el('label', null, 'Your name, for the printout'); nm.type = 'text'; nm.id = 'mf-name'; nl.htmlFor = 'mf-name'; row.appendChild(nl); row.appendChild(nm); res.appendChild(row);
      p.onclick = function () { sheet('Senior exam practice', nm.value, function (s) { s.appendChild(el('h2', null, right + ' of ' + qs.length + ' correct')); s.appendChild(tab(false)); }); }; again.onclick = home; ac.appendChild(p); ac.appendChild(again); res.appendChild(ac);
      root.insertBefore(res, body); h.focus(); res.scrollIntoView();
    }
  }
  function home() {
    clearInterval(timer); root.innerHTML = '';
    var r = el('div', 'doc-row'), l = el('label', null, 'What to practice'), s = el('select'); l.htmlFor = 'mf-area'; s.id = 'mf-area'; s.appendChild(new Option('Full practice exam (' + B.q.length + ' questions)', 'all'));
    Object.keys(B.areas).forEach(function (a) { s.appendChild(new Option(B.areas[a][0] + ' (' + B.q.filter(function (q) { return q.a === a; }).length + ' questions)', a)); }); r.appendChild(l); r.appendChild(s); root.appendChild(r);
    var tl = el('label'), tc = el('input'); tc.type = 'checkbox'; tl.appendChild(tc); tl.appendChild(document.createTextNode(' Time me: 90 seconds a question')); root.appendChild(tl);
    var a = el('div', 'doc-actions'), b = el('button', 'ex-btn', 'Start'); b.type = 'button'; b.onclick = function () { start(s.value, tc.checked); }; a.appendChild(b); root.appendChild(a);
  }
  home();
}
document.addEventListener('DOMContentLoaded', function () {
  document.querySelectorAll('[data-doc]').forEach(Doc);
  document.querySelectorAll('[data-record]').forEach(Record);
  document.querySelectorAll('.check[data-week]').forEach(Checks);
  document.querySelectorAll('[data-exam]').forEach(Exam);
});
})();
