// Lab-01 reference computation — same numbers the page will show.
// Runs on Node; the page (browser) must reproduce these exactly from the same seed.
const { mulberry32, normalPair, mean, sd, twoSampleT, normSf } = require("../website/components/labs.js");

const seed = 20261215;
const rng = mulberry32(seed);
let g1 = [], g2 = [];
for (let i = 0; i < 30; i++) {
  const p1 = normalPair(rng), p2 = normalPair(rng);
  g1.push(p1[0]); g2.push(p2[0] + 0.5);
}
console.log("group1 mean/sd:", mean(g1).toFixed(4), sd(g1).toFixed(4));
console.log("group2 mean/sd:", mean(g2).toFixed(4), sd(g2).toFixed(4));
const tt = twoSampleT(g1, g2);
console.log("t:", tt.t.toFixed(4), "df:", tt.df.toFixed(1), "p:", normSf(Math.abs(tt.t)).toFixed(6));
