// Lab-03 reference computation — the power curve and the planner, same seeding as the page.
const L = require("../website/components/labs.js");

function cdf(x) {
  const erf = (x) => {
    const s = x < 0 ? -1 : 1; x = Math.abs(x);
    const t = 1 / (1 + 0.3275911 * x);
    const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x);
    return s * y;
  };
  return 0.5 * (1 + erf(x / Math.SQRT2));
}
const theoryPower = (n, d) => cdf(-1.959964 + d * Math.sqrt(n / 2)) + cdf(-1.959964 - d * Math.sqrt(n / 2));

// 1. curve agreement at the page's n values
const ns = [10, 20, 30, 40, 50, 64, 70, 80, 90, 100];
let maxGap = 0;
ns.forEach((n, idx) => {
  let sig = 0;
  for (let s = 0; s < 500; s++) {
    const r = L.runTrial(27182818 + idx * 100003 + s * 617, n, 0.5);
    if (r.p < 0.05) sig++;
  }
  const emp = sig / 500, th = theoryPower(n, 0.5);
  maxGap = Math.max(maxGap, Math.abs(emp - th));
  console.log(`n=${String(n).padStart(3)}  empirical ${(emp * 100).toFixed(1)}%  theoretical ${(th * 100).toFixed(1)}%  gap ${((emp - th) * 100).toFixed(1)}pp`);
});
console.log("max gap:", (maxGap * 100).toFixed(1), "pp");

// 2. planner
let n = 2; while (theoryPower(n, 0.5) < 0.8) n++;
console.log("planner: n =", n, "per group for 80% power at d=0.5; theoretical", theoryPower(n, 0.5).toFixed(4));
