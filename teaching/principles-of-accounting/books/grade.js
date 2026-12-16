/* Redwood River Books: graded-mode records and check codes.
   A mission report carries a one-line record and a check code made from it. The
   instructor's check page (verify.html) recomputes the code from the record, so a
   report whose record was edited no longer matches. It deters casual editing; it is
   not tamper-proof, because this code runs in the student's browser. */
window.RRBGrade = (function () {
  "use strict";
  var SALT = "rrb-acct211|redwood-river|graded|v1";
  function h32(s, seed) {
    var h = seed >>> 0;
    for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
    h ^= h >>> 15; h = Math.imul(h, 2246822507) >>> 0; h ^= h >>> 13;
    return h >>> 0;
  }
  function hex(n) { return ("00000000" + n.toString(16)).slice(-8).toUpperCase(); }
  function norm(rec) { return String(rec).trim().replace(/\s+/g, " "); }
  function code(rec) {
    var s = SALT + "|" + norm(rec), x = hex(h32(s, 0x811c9dc5)) + hex(h32(s, 0x9747b28c));
    return x.slice(0, 5) + "-" + x.slice(5, 10);
  }
  function fmtPts(p) { return p % 1 ? p.toFixed(1) : String(p); }
  /* M<mission>|<name>|<completed, UTC>|A<attempt>|<points>/<documents>|<failed tries per document, S = skipped> */
  function record(n, name, at, att, pts, total, tries) {
    return ["M" + n, String(name).replace(/\|/g, "/"), at, "A" + att, fmtPts(pts) + "/" + total, tries.join(",")].join("|");
  }
  function parse(rec) {
    var p = norm(rec).split("|");
    if (p.length !== 6 || !/^M\d+$/.test(p[0]) || !/^A\d+$/.test(p[3]) || !/^[\d.]+\/\d+$/.test(p[4])) return null;
    var sc = p[4].split("/");
    return { mission: +p[0].slice(1), name: p[1], at: p[2], attempt: +p[3].slice(1), points: +sc[0], total: +sc[1], tries: p[5].split(",") };
  }
  return { code: code, record: record, parse: parse, fmtPts: fmtPts };
})();
