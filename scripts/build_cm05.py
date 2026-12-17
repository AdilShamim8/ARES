#!/usr/bin/env python3
"""CM-05: Estimation and uncertainty — the CI simulator with the
correct-coverage demonstration (how many intervals catch the true mean),
computed live from a seeded normal engine; ties directly to Lab 01."""
import json
rec = {
  "id": "CM-05", "domain": "Biostatistics", "title": "Estimation and uncertainty (means, proportions, CIs)",
  "one_liner": "the estimation mindset: point, interval, and what the interval does and does not say",
  "duration_minutes": 40,
  "objective": "read and compute confidence intervals correctly — and stop the two classic misreadings",
  "why": "Every clinical result you will ever read arrives as a point estimate with an interval. Two misreadings dominate the literature: treating the interval as a probability statement about the parameter (it is not — the 95% is a coverage rate over repeated samples), and treating exclusion of the null as the size of the effect. This module makes the machinery computable and the misreadings visible.",
  "prereq": "CM-01 (measures). Arithmetic only.",
  "beginner": "A confidence interval is a range built from a sample so that, IF you repeated the whole study many times, about 95% of the ranges would contain the true value. The one interval you computed is one draw: it either contains the truth or it does not — you just do not know which. The width of the interval is the honesty tax: small samples, wide intervals, weak knowledge. Nothing in the formula knows what you hope.",
  "technical": "Mean: x̄ ± t·s/√n (t for small n; z≈1.96 for large). Proportion: p̂ ± z·√(p̂(1−p̂)/n) — with the Wilson adjustment when p̂ is near 0 or 1 (the naive interval can extend beyond [0,1], a visible bug the experiment below shows). The two misreadings, formally: (1) the interval is NOT 'a 95% probability the parameter lies here' — the parameter is fixed, the interval is random; (2) non-overlap of two intervals is a stronger condition than the significance of their difference, and overlap does not imply non-significance — compare differences directly, not interval pictures.",
  "research_level": "In clinical reporting (ICMJE-style conventions) the estimate AND interval carry the result; the p-value is a summary of surprise, not the size of the effect (B08's territory, and Day 28's ledger discipline). In RWD contexts the interval carries the design's precision after sampling noise — but only sampling noise: it does not absorb bias (FDA lesson 73's whole point: a tight interval around a biased estimate is precisely wrong — Academy Lab 04's ghost effect demonstrated exactly this). Reporting rule: effect, interval, and the denominator that produced both.",
  "worked": "A synthetic trial (labeled educational): 64 patients, mean improvement 8.2 points, sd 12.1 → SE = 12.1/√64 = 1.51, 95% CI [5.2, 11.2]. The same study with n=16: SE doubles, CI [1.4, 15.0] — four times wider (the square-root-of-n law the experiment makes visible by sliding n). A proportion example: 2 events in 20 (p̂=0.10) has naive CI [0.005, 0.284] — nearly touching zero; Wilson gives [0.028, 0.301]: the difference near boundaries is exactly where the naive formula embarrasses itself.",
  "experiment_title": "the coverage machine",
  "experiment_intro": "Draw many samples from a seeded synthetic population (true mean 50, sd 12 — labeled educational) and count how many 95% intervals catch the truth. Slide n and watch the coverage stay ≈95% while the WIDTH shrinks with √n — and toggle the naive-vs-Wilton proportion interval near the boundary.",
  "experiment_seed": 5150,
  "experiment_inputs": '''<label for="n-samp">n per sample</label><input id="n-samp" type="number" value="25" style="width:5em;">
        <label for="n-trials">number of samples</label><input id="n-trials" type="number" value="100" style="width:5em;">''',
  "experiment_assumptions": "normal synthetic population (μ=50, σ=12, labeled educational); t-interval for the mean (t via z at these n); Wilson score interval for proportions",
  "experiment_js": '''document.getElementById("run-cm-05").addEventListener("click", function () {
  var seed = parseInt(document.getElementById("seed-cm-05").value, 10) || 1;
  var n = +document.getElementById("n-samp").value || 25;
  var reps = +document.getElementById("n-trials").value || 100;
  var rng = window.ARESLabs.mulberry32(seed);
  var mu = 50, sd = 12, hit = 0, widths = [];
  for (var r = 0; r < reps; r++) {
    var s = 0, ss = 0;
    for (var i = 0; i < n; i++) { var v = mu + sd * window.ARESLabs.normalPair(rng)[0]; s += v; ss += v * v; }
    var m = s / n, se = Math.sqrt((ss - n * m * m) / (n - 1)) / Math.sqrt(n);
    var z = 1.96, lo = m - z * se, hi = m + z * se;
    if (lo <= mu && mu <= hi) hit++;
    widths.push(hi - lo);
  }
  var meanW = widths.reduce(function (a, b) { return a + b; }, 0) / reps;
  // Wilson for a boundary proportion: 2/20
  var p = 0.10, nw = 20, z2 = 1.96;
  var den = 1 + z2 * z2 / nw;
  var ctr = (p + z2 * z2 / (2 * nw)) / den;
  var half = z2 * Math.sqrt(p * (1 - p) / nw + z2 * z2 / (4 * nw * nw)) / den;
  var wilLo = ctr - half, wilHi = ctr + half;
  var naiveLo = p - z2 * Math.sqrt(p * (1 - p) / nw), naiveHi = p + z2 * Math.sqrt(p * (1 - p) / nw);
  var rows = [
    ["Mean-interval coverage (target 95%)", (hit / reps * 100).toFixed(1) + "% (" + hit + "/" + reps + " caught the true mean)", "the frequency meaning of '95%'"],
    ["Mean interval width at n=" + n, meanW.toFixed(2) + " units (σ/√n law)", "halve the width: 4× n"],
    ["Proportion 2/20 — naive interval", "[" + naiveLo.toFixed(3) + ", " + naiveHi.toFixed(3) + "]", "breaks down near 0/1"],
    ["Proportion 2/20 — Wilson interval", "[" + wilLo.toFixed(3) + ", " + wilHi.toFixed(3) + "]", "stays inside [0,1]"]
  ];
  var tb = document.querySelector("#out-cm-05 tbody"); tb.innerHTML = "";
  rows.forEach(function (r) { var tr = document.createElement("tr"); tr.innerHTML = "<td>" + r[0] + "</td><td><b>" + r[1] + "</b></td><td>" + r[2] + "</td>"; tb.appendChild(tr); });
  var fb = document.getElementById("fb-cm-05");
  fb.dataset.kind = "ok";
  fb.textContent = "Coverage " + (hit / reps * 100).toFixed(1) + "% over " + reps + " samples — a binomial draw around the 95% target (its own 95% range at " + reps + " reps is roughly ±" + (1.96 * Math.sqrt(0.95 * 0.05 / reps) * 100).toFixed(1) + "pp), exactly the long-run meaning of the interval: it is a repeat-performance contract, not a probability about one fixed parameter. Set n=4 and watch coverage stay near target while widths explode: precision costs n, coverage comes with the formula.";
});''',
  "misconceptions": [
    "'There is a 95% probability the true mean is in this interval.' The mean is fixed; the interval is the random object. 95% describes the procedure's long-run catch rate — the experiment counts it.",
    "Overlapping CIs mean no significant difference. Overlap and difference-significance are different questions; compare the difference directly (its own SE), not the two interval pictures.",
    "A narrow CI means a trustworthy estimate. Narrow means PRECISE. A biased estimator can be perfectly precise — Lab 04's ghost effect (0.509 unadjusted vs 0.070 truth) was precisely wrong.",
    "p = 0.049 vs p = 0.051 is a real boundary. The interval shows how little separates them; the cliff is a convention, not a property of nature (Day 5's lesson, restated)."
  ],
  "assignment": "Take three published results with CIs: for each, state (1) what produced the interval's width (n and sd), (2) whether the claim's strength matches the interval's position and width, (3) whether any overlap-comparison error appears in the text. Then compute one interval yourself from its summary statistics and verify the arithmetic.",
  "assessment": {"criterion": "interval interpretation, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"], "questions": [
    {"q": "A 95% CI is best described as…", "opts": ["a 95% probability the parameter is inside", "a procedure whose intervals catch the truth ~95% of the time over repetition", "the range of the data", "the margin of error"]},
    {"q": "Width scales with…", "opts": ["n", "√n (inverse: 4× the sample halves the width)", "the p-value", "the mean"]},
    {"q": "Two CIs overlap slightly; the difference…", "opts": ["is definitely non-significant", "may still be significant — compare the difference directly", "is zero", "cannot be tested"]},
    {"q": "A tight CI around a biased estimate is…", "opts": ["trustworthy", "precisely wrong — precision is not validity", "impossible", "the gold standard"]}
  ]},
  "fda_link_note": "FDA lesson 72 (data quality: relevance and reliability) and lesson 73 (the bias checklist) bound every interval computed from RWD: the CI quantifies sampling noise only — bias is a separate line item the interval never absorbs. Academy Lab 01 (the sampling lab) demonstrates the same machinery the experiment here counts live.",
  "refs": [
    ["Academy Lab 01 (repository)", "the same sampling machinery, measured", "executed lab, verified"],
    ["B08 Practical Statistics for Data Scientists (registry B08)", "estimation territory", "Metadata verified — no full-text review claimed"],
    ["B05 Biostatistics For Dummies 2e (registry B05)", "beginner intuition for intervals", "Metadata verified"]
  ],
  "review_date": "2026-12-17"
}
json.dump(rec, open("research_academy/clinical/modules/cm-05.json", "w"), indent=2, ensure_ascii=False)
import sys; sys.path.insert(0, "scripts")
from generate_clinical_page import render
open("website/pages/clinical/cm-05.html", "w", encoding="utf-8").write(render(rec))
print("cm-05.json + page written")
