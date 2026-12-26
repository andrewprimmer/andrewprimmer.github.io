/* SMSU Tax Clinic practice: Minnesota residents, tax year 2026.
   A return engine (Form 1040 + Schedule 8812 + EIC, Minnesota M1 + M1CWFC + M1RENT)
   and a practice interface. Figures: IRS Rev. Proc. 2025-32 and OBBBA; Minnesota
   Department of Revenue inflation-adjusted amounts for 2026 and the 2026 desk reference. */
(function () {
'use strict';

/* ---------- 2026 parameters ---------- */
var P = {
  fed: {
    std: { single: 16100, mfj: 32200, hoh: 24150 },
    add65: { single: 2050, hoh: 2050, mfj: 1650 },
    senior: 6000, seniorThr: { single: 75000, hoh: 75000, mfj: 150000 }, seniorRate: 0.06,
    br: {
      single: [[12400, .10], [50400, .12], [105700, .22], [201775, .24], [Infinity, .32]],
      hoh:    [[17700, .10], [67450, .12], [105700, .22], [201750, .24], [Infinity, .32]],
      mfj:    [[24800, .10], [100800, .12], [211400, .22], [403550, .24], [Infinity, .32]]
    },
    ctc: 2200, actc: 1700, odc: 500, actcFloor: 2500, actcRate: .15,
    eic: [ { ei: 8680, max: 664, ph: .0765 }, { ei: 13020, max: 4427, ph: .1598 },
           { ei: 18290, max: 7316, ph: .2106 }, { ei: 18290, max: 8231, ph: .2106 } ],
    eicThr: { other: [10860, 23890, 23890, 23890], mfj: [18140, 31160, 31160, 31160] },
    eicInv: 12200,
    ss: { single: [25000, 34000], hoh: [25000, 34000], mfj: [32000, 44000] }
  },
  mn: {
    std: { single: 15300, mfj: 30600, hoh: 23000 },
    add65: { single: 2000, hoh: 2000, mfj: 1600 },
    depEx: 5300,
    br: {
      single: [[33310, .0535], [109430, .068], [203150, .0785], [Infinity, .0985]],
      hoh:    [[41010, .0535], [164800, .068], [270060, .0785], [Infinity, .0985]],
      mfj:    [[48700, .0535], [193480, .068], [337930, .0785], [Infinity, .0985]]
    },
    ctc: 1800, wfcRate: .04, wfcMax: 388, phThr: { mfj: 38770, other: 32680 }, phRate: .12,
    rcpt: .17, depMult: [1.4, 1.3, 1.2, 1.1, 1.0],
    rent: [ // upper income, % of income, % paid by claimant, max credit
      [6819, .010, .05, 2780], [9059, .010, .10, 2780], [11319, .011, .10, 2700], [15879, .012, .10, 2640],
      [20409, .013, .15, 2560], [22669, .014, .15, 2490], [24919, .014, .20, 2430], [29469, .015, .20, 2360],
      [31739, .016, .20, 2290], [33999, .017, .25, 2290], [38539, .018, .25, 2290], [40799, .019, .30, 2290],
      [47589, .020, .30, 2290], [54389, .020, .35, 2290], [63469, .020, .40, 2290], [65719, .020, .45, 2080],
      [67999, .020, .45, 1870], [70279, .020, .45, 1590], [72529, .020, .50, 1390], [74809, .020, .50, 1250],
      [77069, .020, .50, 690], [79329, .020, .50, 270]
    ]
  }
};
var STATUS = { single: 'Single', hoh: 'Head of household', mfj: 'Married filing jointly' };

function r(x) { return Math.round(x); }
function money(x) { var n = r(x); return (n < 0 ? '−$' : '$') + Math.abs(n).toLocaleString('en-US'); }
function bracketTax(ti, br) {
  var t = 0, lo = 0;
  for (var i = 0; i < br.length; i++) { var hi = br[i][0]; if (ti > lo) t += (Math.min(ti, hi) - lo) * br[i][1]; lo = hi; }
  return t;
}
function tableMid(x) { // IRS tax table bands
  if (x < 5) return 0; if (x < 15) return 10; if (x < 25) return 20;
  if (x < 3000) return Math.floor(x / 25) * 25 + 12.5;
  return Math.floor(x / 50) * 50 + 25;
}

/* ---------- engine ---------- */
function compute(c) {
  var F = P.fed, M = P.mn, st = c.status, o = { notes: [] };
  var people = c.status === 'mfj' ? [c.tp, c.sp] : [c.tp];
  var wages = 0, fedWH = 0, mnWH = 0;
  (c.w2 || []).forEach(function (w) { wages += w.wages; fedWH += w.fedWH; mnWH += w.mnWH; });
  var interest = c.interest || 0, unemp = c.unemployment || 0, ss = c.ssBenefits || 0;
  fedWH += (c.unempFedWH || 0) + (c.ssFedWH || 0); mnWH += (c.unempMnWH || 0);
  var earned = wages;
  o.wages = wages; o.interest = interest; o.unemployment = unemp; o.fedWH = fedWH; o.mnWH = mnWH; o.earned = earned;

  // taxable social security (Pub 915 worksheet)
  var other = wages + interest + unemp, pi = other + ss / 2, b = F.ss[st], tss = 0;
  if (ss > 0 && pi > b[0]) {
    var tier1 = Math.min(ss / 2, (Math.min(pi, b[1]) - b[0]) / 2);
    tss = pi > b[1] ? Math.min(.85 * ss, .85 * (pi - b[1]) + Math.min(ss / 2, (b[1] - b[0]) / 2)) : tier1;
  }
  o.provisional = pi; o.taxableSS = r(tss);
  o.agi = wages + interest + unemp + o.taxableSS;

  // deductions
  var n65 = people.filter(function (p) { return p.age >= 65; }).length;
  o.std = F.std[st] + n65 * F.add65[st];
  var sen = 0;
  people.forEach(function (p) { if (p.age >= 65) sen += F.senior; });
  if (sen > 0) sen = Math.max(0, sen - F.seniorRate * Math.max(0, o.agi - F.seniorThr[st]));
  o.senior = r(sen);
  o.ti = Math.max(0, o.agi - o.std - o.senior);
  o.taxExact = r(bracketTax(o.ti, F.br[st]));
  o.tax = o.ti < 100000 ? r(bracketTax(tableMid(o.ti), F.br[st])) : o.taxExact;

  // dependents
  var deps = c.deps || [];
  o.ctcKids = deps.filter(function (d) { return d.age < 17 && d.ssn !== false; }).length;
  o.odcDeps = deps.length - o.ctcKids;
  o.eicKids = deps.filter(function (d) { return d.eicQual !== false && (d.age < 19 || (d.student && d.age < 24)); }).length;
  o.mnKids = deps.filter(function (d) { return d.age < 18; }).length;

  // Schedule 8812
  var ctcTot = o.ctcKids * F.ctc + o.odcDeps * F.odc;
  o.ctcOdcTotal = ctcTot;
  o.nonref = Math.min(o.tax, ctcTot);
  o.actc = o.ctcKids ? r(Math.min(ctcTot - o.nonref, o.ctcKids * F.actc, Math.max(0, F.actcRate * (earned - F.actcFloor)))) : 0;
  o.totalTax = o.tax - o.nonref;

  // EIC
  var kids = Math.min(o.eicKids, 3), age = people.map(function (p) { return p.age; });
  var eicOK = earned > 0 && !c.claimedAsDependent && interest <= F.eicInv;
  if (kids === 0) {
    var inRange = age.some(function (a) { return a >= 25 && a <= 64; });
    if (!inRange) { eicOK = false; o.notes.push('No EIC: with no qualifying child, the taxpayer (or spouse, if joint) must be aged 25 to 64.'); }
  }
  if (c.claimedAsDependent) o.notes.push('No EIC: the filer can be claimed as someone else’s dependent.');
  var p = F.eic[kids], thr = F.eicThr[st === 'mfj' ? 'mfj' : 'other'][kids];
  function eicAt(x) { return Math.max(0, Math.min(p.max * Math.min(x, p.ei) / p.ei, p.max) - p.ph * Math.max(0, x - thr)); }
  function eicVal(useTable) {
    if (!eicOK) return 0;
    var e = useTable ? tableMidE(earned) : earned, a = useTable ? tableMidE(o.agi) : o.agi;
    var v = eicAt(e);
    if (o.agi !== earned && o.agi >= thr) v = Math.min(v, eicAt(a));
    return r(v);
  }
  function tableMidE(x) { return x < 1 ? 0 : Math.floor(x / 50) * 50 + 25; }
  o.eicExact = eicVal(false); o.eic = eicVal(true);
  o.eicThr = thr; o.eicKidsUsed = kids;
  o.fedPayments = fedWH + o.eic + o.actc;
  o.fedRefund = o.fedPayments - o.totalTax;

  // Minnesota M1
  o.mnSSsub = o.taxableSS;
  o.mnStd = M.std[st] + n65 * M.add65[st];
  o.mnDepEx = deps.length * M.depEx;
  o.mnTI = Math.max(0, o.agi - o.mnSSsub - o.mnStd - o.mnDepEx);
  o.mnTax = r(bracketTax(o.mnTI, M.br[st]));

  // M1CWFC
  var wfcAge = age.some(function (a) { return a >= 19 && a <= 64; });
  var wfcOK = earned > 0 && !c.claimedAsDependent && (o.mnKids > 0 || wfcAge);
  if (!wfcOK && earned > 0 && o.mnKids === 0) o.notes.push('No Working Family Credit: with no qualifying child, the filer (or spouse) must be aged 19 to 64.');
  o.mnCtcGross = o.mnKids * M.ctc;
  o.wfcGross = wfcOK ? r(Math.min(M.wfcRate * earned, M.wfcMax)) : 0;
  o.phBase = Math.max(o.agi, earned);
  o.phThr = M.phThr[st === 'mfj' ? 'mfj' : 'other'];
  var red = M.phRate * Math.max(0, o.phBase - o.phThr);
  o.mnReduction = r(red);
  o.mnCtc = r(Math.max(0, o.mnCtcGross - red));
  o.wfc = r(Math.max(0, o.wfcGross - Math.max(0, red - o.mnCtcGross)));
  o.cwfc = o.mnCtc + o.wfc;

  // M1RENT
  o.rentPaid = c.rentPaid || 0;
  o.renter = 0;
  if (o.rentPaid > 0) {
    var dsub = 0;
    deps.forEach(function (d, i) { dsub += M.depEx * (M.depMult[Math.min(i, 4)]); });
    o.rentDepSub = r(dsub);
    o.rentIncome = Math.max(0, o.agi - o.rentDepSub);
    o.rcpt = r(M.rcpt * o.rentPaid);
    var row = null;
    for (var i = 0; i < M.rent.length; i++) if (o.rentIncome <= M.rent[i][0]) { row = M.rent[i]; break; }
    o.rentRow = row;
    if (row) {
      var excess = Math.max(0, o.rcpt - row[1] * o.rentIncome);
      o.rentExcess = excess;
      o.renter = r(Math.min(row[3], excess * (1 - row[2])));
    } else o.notes.push('No renter’s credit: household income is above the limit.');
  }
  o.mnRefundable = o.cwfc + o.renter;
  o.mnRefund = mnWH + o.mnRefundable - o.mnTax;
  return o;
}

/* ---------- casebook ---------- */
var CASES = [
 { id: 'kayla', name: 'Kayla Brandt', tag: 'Single · no children · age 23',
   story: 'Kayla is 23, finished at SMSU in May and now works full time at a Marshall coffee shop. She rents a room in a shared house on East College Drive and pays her own way; her parents no longer claim her.',
   status: 'single', tp: { name: 'Kayla', age: 23 }, deps: [],
   w2: [{ employer: 'Prairie Grind Coffee, Marshall', wages: 18640, fedWH: 410, mnWH: 520 }],
   rentPaid: 5100, landlord: 'Tall Grass Properties LLC',
   point: 'The age rules differ: no federal EIC without a qualifying child under 25, but Minnesota’s Working Family Credit starts at 19.' },
 { id: 'maria', name: 'María Ochoa', tag: 'Head of household · two children',
   story: 'María is 31 and works on the production line at a food-processing plant in Marshall. Her children Sofía (9) and Mateo (4) live with her all year. She rents a two-bedroom apartment.',
   status: 'hoh', tp: { name: 'María', age: 31 }, deps: [{ name: 'Sofía', age: 9, rel: 'daughter' }, { name: 'Mateo', age: 4, rel: 'son' }],
   w2: [{ employer: 'Redwood Valley Foods, Marshall', wages: 27500, fedWH: 620, mnWH: 690 }],
   rentPaid: 10200, landlord: 'Lyon County HRA',
   point: 'A typical clinic return: the refund is almost all refundable credits, federal and state.' },
 { id: 'nguyen', name: 'Tuan & Linh Nguyen', tag: 'Married filing jointly · three children',
   story: 'Tuan (36) drives for a Marshall logistics firm and Linh (34) works part time at a care home. Their children are An (15), Bao (7) and Chi (2). They rent a house and have a small savings account.',
   status: 'mfj', tp: { name: 'Tuan', age: 36 }, sp: { name: 'Linh', age: 34 },
   deps: [{ name: 'An', age: 15, rel: 'son' }, { name: 'Bao', age: 7, rel: 'son' }, { name: 'Chi', age: 2, rel: 'daughter' }],
   w2: [{ who: 'Tuan', employer: 'Southwest Freight Co., Marshall', wages: 38400, fedWH: 980, mnWH: 1310 },
        { who: 'Linh', employer: 'Prairie Meadows Care Center', wages: 9200, fedWH: 0, mnWH: 160 }],
   interest: 42, rentPaid: 13200, landlord: 'Jorgensen Rentals',
   point: 'Federal tax is wiped out by the child tax credit, the rest comes back as the additional child tax credit, and the Minnesota credits are partly phased out.' },
 { id: 'dale', name: 'Dale Kremer', tag: 'Single · no children · unemployment',
   story: 'Dale is 45. He was laid off from a seasonal construction job in the autumn and drew unemployment until December. He rents an apartment in Marshall.',
   status: 'single', tp: { name: 'Dale', age: 45 }, deps: [],
   w2: [{ employer: 'Buffalo Ridge Builders', wages: 17200, fedWH: 640, mnWH: 590 }],
   unemployment: 2400, unempFedWH: 240, unempMnWH: 0, rentPaid: 7800, landlord: 'Marshall Square Apartments',
   point: 'Unemployment is not earned income. It raises AGI and that is what knocks out the federal EIC here.' },
 { id: 'ruth', name: 'Ruth Haugen', tag: 'Single · age 68 · Social Security',
   story: 'Ruth is 68 and widowed. She lives in the house she owns outright in Tracy, draws Social Security, and works part time at the public library.',
   status: 'single', tp: { name: 'Ruth', age: 68 }, deps: [],
   w2: [{ employer: 'City of Tracy (library)', wages: 6000, fedWH: 120, mnWH: 95 }],
   ssBenefits: 16800, rentPaid: 0,
   point: 'Low provisional income means none of her Social Security is taxable. The additional standard deduction and the senior deduction leave no tax at all, so the return gets her withholding back. (As a homeowner she would also file the separate M1PR property tax refund, which is outside this tool.)' },
 { id: 'jamal', name: 'Jamal Wright', tag: 'Head of household · son aged 17',
   story: 'Jamal is 42 and a maintenance technician in Marshall. His son Isaiah turned 17 in March 2026 and lives with him; Isaiah is a junior at Marshall High School. They rent a townhouse.',
   status: 'hoh', tp: { name: 'Jamal', age: 42 }, deps: [{ name: 'Isaiah', age: 17, rel: 'son' }],
   w2: [{ employer: 'Schwan Industrial Services', wages: 31800, fedWH: 1150, mnWH: 1020 }],
   rentPaid: 9600, landlord: 'Westwood Townhomes',
   point: 'At 17 Isaiah is too old for the federal child tax credit ($500 credit for other dependents instead) but still under 18 for the Minnesota child tax credit, and a qualifying child for the EIC.' }
];

/* random client generator */
function rnd(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
var FIRST = ['Alex', 'Brianna', 'Carlos', 'Destiny', 'Ethan', 'Fatuma', 'Grace', 'Hector', 'Ifrah', 'Jordan', 'Kenji', 'Leah', 'Marcus', 'Nadia', 'Owen', 'Priya', 'Quinn', 'Rosa', 'Samuel', 'Tasha'];
var LAST = ['Andersen', 'Garcia', 'Hassan', 'Johnson', 'Larson', 'Martinez', 'Nelson', 'Olson', 'Peterson', 'Vang', 'Yang', 'Thompson'];
var KIDS = ['Ava', 'Ben', 'Cora', 'Diego', 'Ella', 'Finn', 'Gia', 'Hugo', 'Isla', 'Jonah', 'Kai', 'Lily'];
var EMP = ['Avera Marshall', 'Hy-Vee Marshall', 'Turkey Valley Farms', 'Marshall Public Schools', 'Ralco Nutrition', 'Menards Marshall', 'Casey’s', 'Lyon County'];
function randomCase() {
  var st = pick(['single', 'single', 'hoh', 'hoh', 'mfj']);
  var last = pick(LAST), tp = { name: pick(FIRST), age: rnd(20, 62) };
  var c = { id: 'random', status: st, tp: tp, deps: [], w2: [], name: tp.name + ' ' + last, rentPaid: 0 };
  var nk = st === 'single' ? 0 : st === 'hoh' ? rnd(1, 3) : rnd(0, 3);
  var used = {};
  for (var i = 0; i < nk; i++) { var k; do { k = pick(KIDS); } while (used[k]); used[k] = 1; c.deps.push({ name: k, age: rnd(0, 17), rel: 'child' }); }
  c.deps.sort(function (a, b) { return b.age - a.age; });
  var w = rnd(8, 42) * 1000 + rnd(0, 19) * 50;
  c.w2.push({ who: tp.name, employer: pick(EMP), wages: w, fedWH: r(w * rnd(0, 6) / 100 / 10) * 10, mnWH: r(w * rnd(1, 4) / 100 / 10) * 10 });
  if (st === 'mfj') {
    c.sp = { name: pick(FIRST.filter(function (n) { return n !== tp.name; })), age: Math.max(19, tp.age + rnd(-4, 4)) };
    c.name = tp.name + ' & ' + c.sp.name + ' ' + last;
    if (Math.random() < .6) { var w2 = rnd(4, 20) * 1000; c.w2.push({ who: c.sp.name, employer: pick(EMP), wages: w2, fedWH: r(w2 * rnd(0, 5) / 1000) * 10, mnWH: r(w2 * rnd(1, 3) / 1000) * 10 }); }
  }
  if (Math.random() < .3) c.interest = rnd(5, 180);
  if (Math.random() < .8) c.rentPaid = rnd(45, 115) * 120;
  c.landlord = 'Marshall-area landlord';
  c.tag = STATUS[st] + (nk ? ' · ' + nk + (nk > 1 ? ' children' : ' child') : ' · no children');
  c.story = 'A random clinic client. Everyone on the return lived in Marshall, Minnesota for all of 2026, every child lived with the parent(s) all year and has a Social Security number, and nobody can be claimed as someone else’s dependent.';
  c.point = 'Random clients are drawn fresh each time, so practise until the checks come back clean.';
  return c;
}

/* ---------- the return lines students complete ---------- */
var LINES = [
 { sec: 'fed', k: 'agi', label: 'Adjusted gross income', form: 'Form 1040' },
 { sec: 'fed', k: 'deduction', label: 'Standard deduction (plus any senior deduction)', form: 'Form 1040 / Schedule 1-A' },
 { sec: 'fed', k: 'ti', label: 'Taxable income', form: 'Form 1040' },
 { sec: 'fed', k: 'tax', label: 'Tax (from the tax table)', form: 'Form 1040' },
 { sec: 'fed', k: 'nonref', label: 'Child tax credit / credit for other dependents', form: 'Schedule 8812' },
 { sec: 'fed', k: 'eic', label: 'Earned income credit', form: 'Schedule EIC / EIC table' },
 { sec: 'fed', k: 'actc', label: 'Additional child tax credit (refundable)', form: 'Schedule 8812' },
 { sec: 'fed', k: 'fedRefund', label: 'Refund (enter an amount owed as a negative)', form: 'Form 1040' },
 { sec: 'mn', k: 'mnTI', label: 'Minnesota taxable income', form: 'Form M1' },
 { sec: 'mn', k: 'mnTax', label: 'Minnesota tax', form: 'Form M1' },
 { sec: 'mn', k: 'cwfc', label: 'Child tax credit + Working Family Credit', form: 'Schedule M1CWFC' },
 { sec: 'mn', k: 'renter', label: 'Renter’s credit', form: 'Schedule M1RENT' },
 { sec: 'mn', k: 'mnRefund', label: 'Minnesota refund (enter an amount owed as a negative)', form: 'Form M1' }
];
function answers(o) {
  return { agi: [o.agi], deduction: [o.std + o.senior], ti: [o.ti], tax: [o.tax, o.taxExact], nonref: [o.nonref],
    eic: [o.eic, o.eicExact], actc: [o.actc], fedRefund: [o.fedRefund],
    mnTI: [o.mnTI], mnTax: [o.mnTax], cwfc: [o.cwfc], renter: [o.renter], mnRefund: [o.mnRefund] };
}
var TOL = { tax: 6, eic: 6, fedRefund: 12, mnTax: 10, mnRefund: 12 };

/* ---------- rendering ---------- */
var $ = function (s, el) { return (el || document).querySelector(s); };
var state = { c: null, o: null };

function intakeHTML(c) {
  var h = '<h3 class="cl-name">' + c.name + '</h3><p class="cl-tag">' + c.tag + '</p><p>' + c.story + '</p>';
  h += '<table class="intake"><caption>Intake sheet (Form 13614-C summary)</caption><tbody>';
  h += '<tr><th>Resident</th><td>Full-year Minnesota resident, all of 2026</td></tr>';
  h += '<tr><th>Taxpayer</th><td>' + c.tp.name + ', age ' + c.tp.age + ' at 31 Dec 2026</td></tr>';
  if (c.sp) h += '<tr><th>Spouse</th><td>' + c.sp.name + ', age ' + c.sp.age + '; married all year, want to file jointly</td></tr>';
  else h += '<tr><th>Marital status</th><td>' + (c.tp.age >= 65 && c.id === 'ruth' ? 'Widowed (spouse died 2019)' : 'Unmarried at 31 Dec 2026') + '</td></tr>';
  h += '<tr><th>Lived with filer</th><td>' + (c.deps.length ? c.deps.map(function (d) { return d.name + ' (' + d.rel + ', age ' + d.age + ', 12 months, has an SSN)'; }).join('<br>') : 'Nobody else') + '</td></tr>';
  h += '<tr><th>Can be claimed by another?</th><td>No</td></tr></tbody></table>';
  h += '<table class="intake docs"><caption>Documents brought in</caption><thead><tr><th>Form</th><th>Detail</th><th class="n">Amount</th></tr></thead><tbody>';
  c.w2.forEach(function (w) {
    var who = w.who && c.sp ? w.who + ' — ' : '';
    h += '<tr><td>W-2</td><td>' + who + w.employer + '<br><span class="sub">Box 1 wages</span></td><td class="n">' + money(w.wages) + '</td></tr>';
    h += '<tr><td></td><td><span class="sub">Box 2 federal income tax withheld</span></td><td class="n">' + money(w.fedWH) + '</td></tr>';
    h += '<tr><td></td><td><span class="sub">Box 17 Minnesota income tax withheld</span></td><td class="n">' + money(w.mnWH) + '</td></tr>';
  });
  if (c.interest) h += '<tr><td>1099-INT</td><td>Box 1 interest, local credit union</td><td class="n">' + money(c.interest) + '</td></tr>';
  if (c.unemployment) {
    h += '<tr><td>1099-G</td><td>MN Unemployment Insurance<br><span class="sub">Box 1 unemployment compensation</span></td><td class="n">' + money(c.unemployment) + '</td></tr>';
    h += '<tr><td></td><td><span class="sub">Box 4 federal income tax withheld</span></td><td class="n">' + money(c.unempFedWH || 0) + '</td></tr>';
  }
  if (c.ssBenefits) h += '<tr><td>SSA-1099</td><td>Box 5 net benefits</td><td class="n">' + money(c.ssBenefits) + '</td></tr>';
  if (c.rentPaid) h += '<tr><td>CRP</td><td>Certificate of Rent Paid, ' + c.landlord + '<br><span class="sub">Line A: rent paid for occupancy in 2026</span></td><td class="n">' + money(c.rentPaid) + '</td></tr>';
  else h += '<tr><td>CRP</td><td colspan="2">None: does not rent</td></tr>';
  h += '</tbody></table>';
  return h;
}

function formHTML() {
  var h = '<fieldset class="q-status"><legend>Filing status</legend>';
  ['single', 'hoh', 'mfj'].forEach(function (s) { h += '<label><input type="radio" name="fs" value="' + s + '"> ' + STATUS[s] + '</label>'; });
  h += '<span class="mark" id="m-fs"></span></fieldset>';
  ['fed', 'mn'].forEach(function (sec) {
    h += '<h3 class="ret-h">' + (sec === 'fed' ? 'Federal return' : 'Minnesota return') + '</h3><div class="lines">';
    LINES.filter(function (l) { return l.sec === sec; }).forEach(function (l) {
      h += '<label class="line"><span class="l-lab">' + l.label + '<span class="l-form">' + l.form + '</span></span>' +
        '<span class="l-in"><span class="dollar">$</span><input inputmode="numeric" data-k="' + l.k + '" autocomplete="off"></span><span class="mark" data-m="' + l.k + '"></span></label>';
    });
    h += '</div>';
  });
  return h;
}

// lets a course page keep a practice record (see accounting-capstone)
function tell(n, d) { try { document.dispatchEvent(new CustomEvent('clinic:' + n, { detail: d })); } catch (e) {} }
var loads = 0, session = Date.now().toString(36);
function load(c) {
  var same = state.c === c; if (!same) loads++;
  tell('load', { id: c.id, same: same });
  state.c = c; state.o = compute(c);
  $('#intake').innerHTML = intakeHTML(c);
  $('#form').innerHTML = formHTML();
  $('#result').innerHTML = ''; $('#solution').innerHTML = ''; $('#solution').hidden = true;
  $('#btn-sol').textContent = 'Show worked solution';
  document.querySelectorAll('.case-btn').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.id === c.id ? 'true' : 'false'); });
}

function parse(v) { v = String(v).replace(/[$,\s]/g, '').replace('−', '-'); if (v === '') return null; var n = Number(v); return isNaN(n) ? NaN : n; }

function check() {
  var o = state.o, ans = answers(o), right = 0, total = LINES.length + 1;
  var fs = document.querySelector('input[name=fs]:checked');
  var mfs = $('#m-fs');
  if (fs && fs.value === state.c.status) { mfs.textContent = '✓'; mfs.className = 'mark ok'; right++; }
  else { mfs.textContent = fs ? '✗' : '–'; mfs.className = 'mark bad'; }
  LINES.forEach(function (l) {
    var inp = document.querySelector('input[data-k="' + l.k + '"]'), m = document.querySelector('[data-m="' + l.k + '"]');
    var v = parse(inp.value), tol = TOL[l.k] || 1;
    var ok = v !== null && !isNaN(v) && ans[l.k].some(function (a) { return Math.abs(a - v) <= tol; });
    m.textContent = v === null ? '–' : ok ? '✓' : '✗'; m.className = 'mark ' + (ok ? 'ok' : 'bad');
    inp.classList.toggle('is-ok', ok); inp.classList.toggle('is-bad', v !== null && !ok);
    if (ok) right++;
  });
  $('#result').innerHTML = '<p class="score"><strong>' + right + ' of ' + total + '</strong> correct.' +
    (right === total ? ' Clean return: this one is ready for quality review.' : ' Lines marked ✗ need another look; the worked solution walks through each one.') + '</p>';
  try { var k = 'clinic2026-' + state.c.id; if (state.c.id !== 'random' && right === total) localStorage.setItem(k, '1'); markDone(); } catch (e) {}
  tell('check', { id: state.c.id, key: session + '-' + loads, name: state.c.name, right: right, total: total });
}

function row(label, val, note) { return '<tr><td>' + label + (note ? '<span class="why">' + note + '</span>' : '') + '</td><td class="n">' + val + '</td></tr>'; }
function solution() {
  var c = state.c, o = state.o, st = c.status, F = P.fed, M = P.mn;
  var h = '<h3>Worked solution</h3>';
  h += '<p class="sol-point">' + c.point + '</p>';
  h += '<table class="sol"><caption>Federal: Form 1040, Schedule 8812, EIC</caption><tbody>';
  h += row('Filing status', STATUS[st], st === 'hoh' ? 'Unmarried, paid more than half the cost of keeping up a home for a qualifying child.' : st === 'mfj' ? 'Married at year end; joint filing is needed for the EIC.' : 'Unmarried with no qualifying person.');
  h += row('Wages (W-2 box 1)', money(o.wages));
  if (o.interest) h += row('Taxable interest', money(o.interest));
  if (o.unemployment) h += row('Unemployment compensation (Schedule 1)', money(o.unemployment), 'Taxable, but not earned income for the EIC or the additional child tax credit.');
  if (c.ssBenefits) h += row('Taxable Social Security', money(o.taxableSS), 'Provisional income = other income + half of benefits = ' + money(o.provisional) + '. Base amount ' + money(F.ss[st][0]) + (o.taxableSS ? '.' : ', so none is taxable.'));
  h += row('<strong>Adjusted gross income</strong>', '<strong>' + money(o.agi) + '</strong>');
  h += row('Standard deduction', money(o.std), money(F.std[st]) + (o.std > F.std[st] ? ' + ' + money(o.std - F.std[st]) + ' additional for age 65+' : '') + '.');
  if (o.senior) h += row('Senior deduction (Schedule 1-A)', money(o.senior), '$6,000 for each filer aged 65+, 2025 to 2028; phases out above $75,000 MAGI ($150,000 joint).');
  h += row('<strong>Taxable income</strong>', '<strong>' + money(o.ti) + '</strong>');
  h += row('Tax', money(o.tax), o.ti > 0 ? 'Tax table figure. Rate schedule on the exact amount gives ' + money(o.taxExact) + '; the checker accepts either.' : '');
  h += row('Child tax credit / credit for other dependents', money(o.nonref), o.ctcOdcTotal ? o.ctcKids + ' × $2,200 (under 17)' + (o.odcDeps ? ' + ' + o.odcDeps + ' × $500 (other dependent)' : '') + ' = ' + money(o.ctcOdcTotal) + ', limited to the tax of ' + money(o.tax) + '.' : 'No dependents.');
  h += row('Total tax', money(o.totalTax));
  h += row('Federal withholding', money(o.fedWH));
  h += row('Earned income credit', money(o.eic), o.eic ? o.eicKidsUsed + ' qualifying ' + (o.eicKidsUsed === 1 ? 'child' : 'children') + '; phase-out starts at ' + money(o.eicThr) + '. EIC table figure; the formula gives ' + money(o.eicExact) + '.' : (o.notes.filter(function (n) { return /EIC/.test(n); })[0] || ('Income is past the end of the phase-out for ' + o.eicKidsUsed + ' qualifying children: AGI of ' + money(o.agi) + ' is used because it is higher than earned income.')));
  if (o.ctcKids) h += row('Additional child tax credit', money(o.actc), 'Smallest of: unused credit ' + money(o.ctcOdcTotal - o.nonref) + '; ' + o.ctcKids + ' × $1,700 = ' + money(o.ctcKids * F.actc) + '; 15% × (earned income − $2,500) = ' + money(Math.max(0, F.actcRate * (o.earned - F.actcFloor))) + '.');
  h += row('<strong>' + (o.fedRefund >= 0 ? 'Refund' : 'Amount owed') + '</strong>', '<strong>' + money(Math.abs(o.fedRefund)) + '</strong>');
  h += '</tbody></table>';

  h += '<table class="sol"><caption>Minnesota: Form M1, M1CWFC, M1RENT</caption><tbody>';
  h += row('Federal AGI', money(o.agi));
  if (o.mnSSsub) h += row('Social Security subtraction (M1M)', '−' + money(o.mnSSsub), 'Full subtraction: AGI is below the phase-out threshold.');
  h += row('Minnesota standard deduction', '−' + money(o.mnStd), 'Minnesota’s own amounts, lower than federal' + (o.mnStd > M.std[st] ? ', including the age 65+ addition' : '') + '; no senior deduction.');
  if (o.mnDepEx) h += row('Dependent exemptions', '−' + money(o.mnDepEx), c.deps.length + ' × $5,300. Minnesota still has a dependent exemption.');
  h += row('<strong>Minnesota taxable income</strong>', '<strong>' + money(o.mnTI) + '</strong>');
  h += row('Minnesota tax', money(o.mnTax), o.mnTI ? '5.35% on the first ' + money(M.br[st][0][0]) + '. Software uses the tax table, so the checker allows a few dollars either way.' : '');
  h += row('Minnesota withholding', money(o.mnWH));
  var cw = 'Child tax credit ' + o.mnKids + ' × $1,800 = ' + money(o.mnCtcGross) + '; Working Family Credit 4% of earned income, max $388 = ' + money(o.wfcGross) + '.';
  cw += o.mnReduction ? ' Phase-out: 12% × (' + money(o.phBase) + ' − ' + money(o.phThr) + ') = ' + money(o.mnReduction) + ', taken from the child credit first.' : ' Income is under the ' + money(o.phThr) + ' phase-out threshold, so no reduction.';
  var wfcNote = o.notes.filter(function (n) { return /Working Family/.test(n); })[0]; if (wfcNote) cw += ' ' + wfcNote;
  h += row('Child tax credit + Working Family Credit', money(o.cwfc), cw);
  if (o.rentPaid) {
    var rn = 'Rent constituting property tax = 17% × ' + money(o.rentPaid) + ' = ' + money(o.rcpt) + '. Income = AGI' + (o.rentDepSub ? ' − dependent subtraction ' + money(o.rentDepSub) : '') + ' = ' + money(o.rentIncome) + '.';
    if (o.rentRow) rn += ' Table row: ' + (o.rentRow[1] * 100).toFixed(1) + '% of income, claimant pays ' + (o.rentRow[2] * 100) + '%, maximum ' + money(o.rentRow[3]) + '. (' + money(o.rcpt) + ' − ' + money(o.rentRow[1] * o.rentIncome) + ') × ' + (100 - o.rentRow[2] * 100) + '% = ' + money(o.rentExcess * (1 - o.rentRow[2])) + '.';
    h += row('Renter’s credit', money(o.renter), rn);
  } else h += row('Renter’s credit', money(0), 'No Certificate of Rent Paid.');
  h += row('<strong>' + (o.mnRefund >= 0 ? 'Refund' : 'Amount owed') + '</strong>', '<strong>' + money(Math.abs(o.mnRefund)) + '</strong>');
  h += '</tbody></table>';
  h += '<p class="sol-total">Total back to the client: <strong>' + money(Math.max(0, o.fedRefund) + Math.max(0, o.mnRefund)) + '</strong> against wages of ' + money(o.wages) + '.</p>';
  return h;
}

function markDone() {
  document.querySelectorAll('.case-btn').forEach(function (b) {
    var d = false; try { d = localStorage.getItem('clinic2026-' + b.dataset.id) === '1'; } catch (e) {}
    b.classList.toggle('done', d);
  });
}

function init() {
  var list = $('#cases');
  CASES.forEach(function (c, i) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'case-btn'; b.dataset.id = c.id;
    b.innerHTML = '<span class="cb-n">' + (i + 1) + '</span><span class="cb-name">' + c.name + '</span><span class="cb-tag">' + c.tag + '</span>';
    b.onclick = function () { load(c); $('#workbench').scrollIntoView({ behavior: 'smooth' }); };
    list.appendChild(b);
  });
  var rb = document.createElement('button');
  rb.type = 'button'; rb.className = 'case-btn rand'; rb.dataset.id = 'random';
  rb.innerHTML = '<span class="cb-n">?</span><span class="cb-name">Random client</span><span class="cb-tag">A new household every time</span>';
  rb.onclick = function () { load(randomCase()); $('#workbench').scrollIntoView({ behavior: 'smooth' }); };
  list.appendChild(rb);
  $('#btn-check').onclick = check;
  $('#btn-sol').onclick = function () {
    var s = $('#solution');
    if (s.hidden) { tell('solution', { id: state.c.id }); s.innerHTML = solution(); s.hidden = false; this.textContent = 'Hide worked solution'; }
    else { s.hidden = true; this.textContent = 'Show worked solution'; }
  };
  $('#btn-clear').onclick = function () { load(state.c.id === 'random' ? state.c : state.c); };
  markDone();
  load(CASES[0]);
}

if (typeof document !== 'undefined') document.addEventListener('DOMContentLoaded', init);
if (typeof module !== 'undefined') module.exports = { compute: compute, CASES: CASES, randomCase: randomCase, answers: answers };
})();
