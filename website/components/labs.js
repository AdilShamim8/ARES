/* ============================================================
   AI Research Universe — Laboratory shared engine (no framework)
   Deterministic, seeded RNG (mulberry32) so every run is
   reproducible from its seed; every number shown on a lab page is
   computed here in the browser, and each lab has a Python reference
   implementation (scripts/lab_check_*.py) that must reproduce the
   same numbers from the same seed.
   ============================================================ */
(function () {
  "use strict";

  function mulberry32(seed) {
    var a = seed >>> 0;
    return function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function normalPair(rng) {
    // Box–Muller from two uniforms; deterministic from the same rng
    var u1 = Math.max(rng(), 1e-12), u2 = rng();
    var r = Math.sqrt(-2 * Math.log(u1));
    return [r * Math.cos(2 * Math.PI * u2), r * Math.sin(2 * Math.PI * u2)];
  }

  function mean(xs) { return xs.reduce(function (a, b) { return a + b; }, 0) / xs.length; }
  function sd(xs) {
    if (xs.length < 2) return 0;
    var m = mean(xs);
    return Math.sqrt(xs.reduce(function (a, b) { return a + (b - m) * (b - m); }, 0) / (xs.length - 1));
  }

  function twoSampleT(a, b) {
    var ma = mean(a), mb = mean(b);
    var va = sd(a) * sd(a) / a.length, vb = sd(b) * sd(b) / b.length;
    var t = (ma - mb) / Math.sqrt(va + vb);
    var df = Math.pow(va + vb, 2) / (va * va / (a.length - 1) + vb * vb / (b.length - 1));
    return { t: t, df: df };
  }

  // survival function of standard normal (two-sided p for |z|)
  function normSf(z) {
    // Zelen & Severo approximation, |error| < 7.5e-8 — sufficient for teaching labs
    var az = Math.abs(z);
    var t = 1 / (1 + 0.2316419 * az);
    var d = 0.3989422804014327 * Math.exp(-az * az / 2);
    var p = d * t * (0.319381530 + t * (-0.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429))));
    return 2 * p;
  }

  var API = {
    mulberry32: mulberry32, normalPair: normalPair,
    mean: mean, sd: sd, twoSampleT: twoSampleT, normSf: normSf,
    runTrial: function (seed, n, effect, draw) {
      var rng = mulberry32(seed);
      var g1 = [], g2 = [];
      for (var i = 0; i < n; i++) {
        var p1 = normalPair(rng), p2 = normalPair(rng);
        g1.push(p1[0]); g2.push(p2[0] + effect);
      }
      var tt = twoSampleT(g1, g2);
      var p = normSf(Math.abs(tt.t));
      return { mean1: mean(g1), mean2: mean(g2), sd1: sd(g1), sd2: sd(g2), t: tt.t, df: tt.df, p: p };
    }
  };
  if (typeof window !== "undefined") { window.ARESLabs = API; }
  if (typeof module !== "undefined" && module.exports) { module.exports = API; }
})();
