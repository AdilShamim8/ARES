// Lab-02 reference computation — same protocols and seeding scheme as the page.
// Runs 1000 fixed-horizon + 1000 optional-stopping studies under the true null.
const L = require("../website/components/labs.js");

function peekStudy(seed) {
  const rng = L.mulberry32(seed);
  let g1 = [], g2 = [];
  while (g1.length < 100) {
    for (let i = 0; i < 10; i++) {
      const a = L.normalPair(rng), b = L.normalPair(rng);
      g1.push(a[0]); g2.push(b[0]);
    }
    const tt = L.twoSampleT(g1, g2);
    if (L.normSf(Math.abs(tt.t)) < 0.05) return true; // stopped as "discovery"
  }
  return false;
}

const seedBase = 31415926;
let fixDisc = 0, peekDisc = 0;
for (let s = 0; s < 1000; s++) {
  const rng = L.mulberry32(seedBase + s);
  let g1 = [], g2 = [];
  for (let i = 0; i < 100; i++) {
    const a = L.normalPair(rng), b = L.normalPair(rng);
    g1.push(a[0]); g2.push(b[0]);
  }
  const tt = L.twoSampleT(g1, g2);
  if (L.normSf(Math.abs(tt.t)) < 0.05) fixDisc++;
  if (peekStudy(seedBase + 500000 + s)) peekDisc++;
}
console.log("fixed horizon:", fixDisc + "/1000 =", (fixDisc / 10).toFixed(1) + "% false positives");
console.log("optional stopping:", peekDisc + "/1000 =", (peekDisc / 10).toFixed(1) + "% false positives");
console.log("inflation factor:", (peekDisc / Math.max(fixDisc, 1)).toFixed(2) + "x");
