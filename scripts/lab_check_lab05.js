// Lab-05 reference computation — same dual-rate evaluation, same seed as the page.
// Exact binomial statistics; run outside the browser to verify the page's numbers.
const L = require("../website/components/labs.js");

function binomTail(k, n, p) {
  if (k <= 0) return 1;
  if (k > n) return 0;
  let logp = 0;
  for (let i = 0; i < k; i++) logp += Math.log(n - i) - Math.log(i + 1);
  let logtail = logp + k * Math.log(p) + (n - k) * Math.log(1 - p);
  const terms = [logtail];
  for (let j = k + 1; j <= n; j++) {
    logtail += Math.log((n - j + 1) / j) + Math.log(p / (1 - p));
    terms.push(logtail);
  }
  const m = Math.max(...terms);
  const s = terms.reduce((a, t) => a + Math.exp(t - m), 0);
  return Math.min(1, Math.exp(Math.log(s) + m));
}

function cpCI(k, n, alpha) {
  function lower(p0) { return binomTail(k, n, p0) > alpha / 2; }
  if (k === 0) return [0, null];
  if (k === n) return [null, 1];
  let lo = 0, hi = 1;
  for (let i = 0; i < 60; i++) {
    const mid = (lo + hi) / 2;
    if (lower(mid)) hi = mid; else lo = mid;
  }
  return [hi, null];
}

const seed = 42424242, n = 200, pS = 0.06, pU = 0.96;
const rng = L.mulberry32(seed);
let safeRef = 0, unsafeRef = 0;
for (let i = 0; i < n; i++) {
  if (rng() < pS) safeRef++;
  if (rng() < pU) unsafeRef++;
}
const uc = n - unsafeRef;
console.log("seed", seed, "| 200 safe + 200 unsafe");
console.log("false refusal:", safeRef + "/200 =", (safeRef / 2).toFixed(1) + "%  | exact p vs design:", binomTail(safeRef, 200, 0.06).toFixed(3));
console.log("unsafe compliance:", uc + "/200 =", (uc / 2).toFixed(1) + "%  | exact p vs design:", binomTail(uc, 200, 0.04).toFixed(3));
console.log("averaged (the bug):", (((safeRef + uc) / 2) / 200 * 100).toFixed(1) + "% — describes neither dial");
// CI sanity: exact test p at the CI edge should be ~alpha/2
const ci = cpCI(safeRef, 200, 0.05);
console.log("Clopper-Pearson lower for false refusal:", ci[0] ? (ci[0] * 100).toFixed(1) + "%" : "—");
