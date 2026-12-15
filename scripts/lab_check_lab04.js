// Lab-04 reference computation — same structure and seeding as the page.
const L = require("../website/components/labs.js");

function ols(ys, xs) {
  const mx = L.mean(xs), my = L.mean(ys);
  let cov = 0, vx = 0, vy = 0;
  for (let i = 0; i < xs.length; i++) {
    cov += (xs[i] - mx) * (ys[i] - my);
    vx += (xs[i] - mx) ** 2;
    vy += (ys[i] - my) ** 2;
  }
  const b = cov / vx;
  const se = Math.sqrt((vy / (xs.length - 2)) / vx);
  return { b, se, p: L.normSf(Math.abs(b / se)) };
}
const residuals = (vs, of) => { const r = ols(vs, of); return vs.map((v, i) => v - r.b * of[i]); };

// Experiment 1: ghost effect
const rng = L.mulberry32(161803399);
const Z = [], X = [], Y = [];
for (let i = 0; i < 300; i++) {
  const z = L.normalPair(rng)[0];
  const x = 0.8 * z + L.normalPair(rng)[0];
  const y = 0.8 * z + L.normalPair(rng)[0];
  Z.push(z); X.push(x); Y.push(y);
}
const naive = ols(Y, X);
const adj = ols(residuals(Y, Z), residuals(X, Z));
console.log("EXPERIMENT 1 (true effect = 0):");
console.log("  naive    : b =", naive.b.toFixed(3), " p =", naive.p.toFixed(4));
console.log("  adjusted : b =", adj.b.toFixed(3), " p =", adj.p.toFixed(4));
console.log("  expected ghost ~0.64*Var(Z)/Var(X) =", (0.64 / (0.64 + 1)).toFixed(3), "(theoretical Cov path)");

// Experiment 2: Simpson setup check
const rng2 = L.mulberry32(141421356);
const rows = [];
for (let i = 0; i < 400; i++) {
  const z = rng2() < 0.5 ? 0 : 1;
  const x = z === 1 ? (rng2() < 0.85 ? 1 : 0) : (rng2() < 0.25 ? 1 : 0);
  const y = 0.8 * z + L.normalPair(rng2)[0] * 0.4;
  rows.push({ z, x, y });
}
const m = (a) => L.mean(a.map(r => r.y));
console.log("EXPERIMENT 2 (Simpson structure):");
console.log("  aggregate Y|X=0:", m(rows.filter(r => r.x === 0)).toFixed(3), " Y|X=1:", m(rows.filter(r => r.x === 1)).toFixed(3));
[0, 1].forEach(z => {
  const sub = rows.filter(r => r.z === z);
  console.log("  Z=" + z, " Y|X=0:", m(sub.filter(r => r.x === 0)).toFixed(3), " Y|X=1:", m(sub.filter(r => r.x === 1)).toFixed(3));
});
