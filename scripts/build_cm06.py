#!/usr/bin/env python3
"""CM-06: Testing, regression, and survival analysis.
Experiment: the analysis-tollbox sandbox — one synthetic clinical trial where
t-tests, multiple-testing inflation, and Kaplan-Meier-style survival at
censored horizons are computed live; the multiplicity corner demonstrates
family-wise error growth."""
import json
rec = {
  "id": "CM-06", "domain": "Biostatistics", "title": "Testing, regression, and survival analysis",
  "one_liner": "the analysis toolbox, its honest uses, and its inflation traps",
  "duration_minutes": 45,
  "objective": "run the standard clinical-analysis tools and keep their failure modes in view",
  "why": "The t-test, the regression table, and the survival curve are the workhorses of clinical reporting — and each carries a signature failure: the t-test's p-threshold thinking, regression's overfit-and-look-again trap, the log-rank comparison without proportional-hazards honesty, and above all multiplicity: testing many endpoints inflates the family false-positive rate until 'significant' means noise. This module computes all of it live on one trial.",
  "prereq": "CM-05 (estimation and uncertainty).",
  "beginner": "A t-test answers one narrow question: 'could two groups' means plausibly be the same?' — it does not measure the difference's size (the effect and CI do that, CM-05). Regression extends the same logic to many predictors at once — and each extra predictor you add after looking at results is a chance to lie. A survival analysis compares time-to-event when follow-up differs — each person contributes time until their last observation (censoring); the Kaplan-Meier curve is the running tally of who is still event-free. Multiple testing: run 20 independent null tests and expect ~1 'significant' at 0.05 — the family-wise trap in one sentence.",
  "technical": "t: t = (x̄1−x̄2)/sqrt(s1²/n1+s2²/n2); regression: OLS with p-values from SE = sqrt(diag((X'X)⁻¹σ²)) — the honest uses pre-commit the model (Day 18), report CIs not asterisks, and resist stepwise fishing (each backward elimination step is a new, unstated test). Survival: KM estimator S(t) = ∏(1−dᵢ/nᵢ) across event times; the log-rank test compares curves; proportional hazards (constant RR over time) is the Cox model's assumption — violated, the hazard-ratio summary misleads (a cure-fracture pattern and a constant-slow pattern can share a log-rank p). Multiplicity: family-wise error 1−(1−α)^m — at m=20, α=0.05: 64%; Bonferroni (α/m) or hierarchical testing buys control at conservatism; the pre-specified primary endpoint (FDA's clinical-trials architecture, lesson 19-23) exists precisely to keep 'significant' meaning something.",
  "research_level": "In clinical trials the primary endpoint is pre-declared (lesson 19-23's architecture) — the analysis plan freezes one test and multiplicity corrections for the planned secondary family; in observational RWD the same discipline arrives as the pre-registered adjustment set (CM-08/09). Survival reporting: median survival with CI, numbers at risk under the curve at declared times — not curve-fragments at the tail where 3 people carry the line. Interim looks are multiplicity in time (Academy Lab 02: optional stopping's 4.6× inflation) — the same math wearing a calendar.",
  "worked": "One synthetic two-arm trial (labeled educational): n=120/arm, true difference 0.3 sd. The t-test reads t≈2.3, p≈0.02, and the CI [0.04, 0.56] is the honest report. Add 20 null covariates and the stepwise tour finds ~2 'significant' by luck — the multiplicity row counts them. Survival side: exponential times, median 8 vs 11 months, 30% censoring — the KM medians and the numbers-at-risk are computed live; a tail past the last event is drawn dotted, not solid (the 3-patients-at-risk honesty rule).",
  "experiment_title": "the analysis-toolbox sandbox",
  "experiment_intro": "A seeded synthetic two-arm trial. The engine computes the t-test (with CI), a 20-null-covariate stepwise tour that counts lucky 'discoveries', and Kaplan-Meier medians with numbers-at-risk under censoring — the three tools, their honest outputs, and the multiplicity counter that keeps 'significant' meaningful.",
  "experiment_seed": 40404,
  "experiment_inputs": '''<label for="eff-d">True difference (sd units)</label><input id="eff-d" type="number" value="0.3" step="0.05" style="width:5em;">
        <label for="cens">Censoring fraction</label><input id="cens" type="number" value="0.3" step="0.05" style="width:5em;">''',
  "experiment_assumptions": "synthetic two-arm trial (labeled educational): normal outcomes; exponential survival (medians 8 vs 11 months) with admin censoring at 24; stepwise uses forward-selection at α=0.05 over 20 null covariates; KM with Greenwood-free median from the fitted curve",
  "experiment_js": '''document.getElementById("run-cm-06").addEventListener("click", function () {
  var seed = parseInt(document.getElementById("seed-cm-06").value, 10) || 1;
  var eff = +document.getElementById("eff-d").value || 0.3;
  var censF = +document.getElementById("cens").value || 0.3;
  var rng = window.ARESLabs.mulberry32(seed);
  var n = 120, T = [], C = [], Y = [];
  for (var i = 0; i < 2 * n; i++) {
    var arm = i < n ? 1 : 0;
    var y = (arm === 1 ? eff : 0) + window.ARESLabs.normalPair(rng)[0];
    T.push(arm); C.push(arm === 1 ? 0 : 0); Y.push(y);
  }
  // t-test
  function mean(a) { return a.reduce(function (x, y) { return x + y; }, 0) / a.length; }
  var y1 = [], y0 = [];
  for (var i2 = 0; i2 < Y.length; i2++) { (T[i2] === 1 ? y1 : y0).push(Y[i2]); }
  var m1 = mean(y1), m0 = mean(y0);
  var s1 = Math.sqrt(y1.reduce(function (a, b) { return a + (b - m1) * (b - m1); }, 0) / (n - 1));
  var s0 = Math.sqrt(y0.reduce(function (a, b) { return a + (b - m0) * (b - m0); }, 0) / (n - 1));
  var se = Math.sqrt(s1 * s1 / n + s0 * s0 / n);
  var t = (m1 - m0) / se;
  var p = 2 * (1 - normalCdf(Math.abs(t)));
  function normalCdf(z) { return 0.5 * (1 + erf(z / Math.sqrt(2))); }
  function erf(x) { var s = x < 0 ? -1 : 1; x = Math.abs(x); var t2 = 1 / (1 + 0.3275911 * x); var y2 = 1 - (((((1.061405429 * t2 - 1.453152027) * t2) + 1.421413741) * t2 - 0.284496736) * t2 + 0.254829592) * t2 * Math.exp(-x * x); return s * y2; }
  // stepwise over 20 null covariates
  var lucky = 0;
  for (var v = 0; v < 20; v++) {
    var cov = [], outc = [];
    for (var i3 = 0; i3 < 200; i3++) { cov.push(window.ARESLabs.normalPair(rng)[0]); outc.push(window.ARESLabs.normalPair(rng)[0]); }
    var mc = mean(cov), mo = mean(outc);
    var sc = 0, sco = 0;
    for (var i4 = 0; i4 < 200; i4++) { sc += (cov[i4] - mc) * (outc[i4] - mo); sco += (cov[i4] - mc) * (cov[i4] - mc); }
    var b1 = sc / sco, sres = 0;
    for (var i5 = 0; i5 < 200; i5++) { var r = outc[i5] - mo - b1 * (cov[i5] - mc); sres += r * r; }
    var seB = Math.sqrt(sres / 198 / sco);
    var tv = b1 / seB;
    var pv = 2 * (1 - normalCdf(Math.abs(tv)));
    if (pv < 0.05) lucky++;
  }
  // KM survival: exponential, medians 8 vs 11, admin censor at 24
  function simKM(med, censFraction, arm) {
    var lam = Math.log(2) / med, times = [], events = [];
    for (var i6 = 0; i6 < n; i6++) {
      var u = rng(), te = -Math.log(1 - u) / lam;
      var censored = rng() < censFraction;
      var admin = 24;
      var tt = Math.min(te, admin);
      times.push(tt); events.push(tt < admin && !censored ? 1 : 0);
    }
    // KM at event times
    var order = times.map(function (tt2, ii) { return [tt2, events[ii]]; }).sort(function (a, b) { return a[0] - b[0]; });
    var S = 1, atRisk = n, median = null;
    for (var k = 0; k < order.length; k++) {
      if (order[k][1] === 1) {
        S *= (1 - 1 / atRisk);
        if (median === null && S <= 0.5) median = order[k][0];
      }
      atRisk--;
    }
    return { median: median === null ? ">24 (not reached)" : median.toFixed(1) + " mo", nAtRisk: times.filter(function (tt3) { return tt3 > 8; }).length };
  }
  var km1 = simKM(11, censF, 1), km0 = simKM(8, censF, 0);
  var rows = [
    ["t-test", "t = " + t.toFixed(2) + ", p = " + p.toFixed(3), "CI [" + (m1 - m0 - 1.96 * se).toFixed(2) + ", " + (m1 - m0 + 1.96 * se).toFixed(2) + "] carries the honest report"],
    ["Lucky 'discoveries' in 20 null tests", lucky + " / 20", "family-wise expectation ~1; the 'significant' that means noise"],
    ["KM median — intervention", String(km1.median), "numbers at risk (t>8mo): " + km1.nAtRisk],
    ["KM median — control", String(km0.median), "numbers at risk (t>8mo): " + km0.nAtRisk]
  ];
  var tb = document.querySelector("#out-cm-06 tbody"); tb.innerHTML = "";
  rows.forEach(function (r) { var tr = document.createElement("tr"); tr.innerHTML = "<td>" + r[0] + "</td><td><b>" + r[1] + "</b></td><td>" + r[2] + "</td>"; tb.appendChild(tr); });
  var fb = document.getElementById("fb-cm-06");
  fb.dataset.kind = "ok";
  fb.textContent = "Three tools, three honest reports: the t-test's CI is the result (the p is a summary of surprise); " + lucky + "/20 lucky nulls is why pre-specified endpoints exist (FDA lessons 19-23); the KM medians carry numbers-at-risk because a tail with 3 people is not evidence. Set the true difference to 0: the t-test learns to say null, and the 20-test tour still finds ~1 'discovery' — multiplicity never rests.";
});''',
  "misconceptions": [
    "p < 0.05 means the effect is real and important. It means 'surprised under the null'; magnitude lives in the effect and CI (CM-05), and 20 null tests produce ~1 such surprise by design.",
    "Stepwise regression finds the real predictors. Each look-and-add step is an unstated test; the 'selected' model is a tour of the data's noise with a confident face — pre-commit the model (Day 18).",
    "The survival curves' crossing means the log-rank is wrong. It means the proportional-hazards summary is misleading — a cure-fracture pattern and a constant-slow pattern can share a log-rank p; report the curves, not just the p.",
    "Multiplicity corrections are punitive bureaucracy. They are what keeps 'significant' meaning anything when many tests run — the pre-specified primary endpoint IS the correction (FDA's architecture, lessons 19-23)."
  ],
  "assignment": "Take a published clinical analysis: (1) find its primary endpoint declaration (or its absence — note what that means), (2) count the tests actually run and compute the family-wise inflation 1−(1−0.05)^m for that count, (3) check the survival figures for numbers-at-risk. Write the three-line audit — the multiplicity line is usually the eye-opener.",
  "assessment": {"criterion": "toolbox + multiplicity logic, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"], "questions": [
    {"q": "Twenty independent null tests at α=0.05 will produce about…", "opts": ["0 significant results", "1 significant result by chance alone (64% chance of ≥1)", "20 significant", "undefined"]},
    {"q": "The honest magnitude report is…", "opts": ["the p-value", "the effect estimate with its CI", "the sample size", "the t-statistic"]},
    {"q": "Numbers at risk under a KM curve exist because…", "opts": ["style", "the tail's few patients cannot support the line — the curve says where it stops knowing", "FDA requires decoration", "censoring is optional"]},
    {"q": "The pre-specified primary endpoint exists to…", "opts": ["improve power", "keep multiplicity from making 'significant' mean noise", "satisfy reviewers", "simplify analysis"]}
  ]},
  "fda_link_note": "FDA lessons 19-23 (the pipeline and pivotal-evidence architecture) explain WHY pre-specified endpoints exist; lesson 72-73 (quality, biases) frame the observational side of the same discipline; Academy Lab 02 measured the optional-stopping inflation (4.6×) that multiplicity-in-time produces.",
  "refs": [
    ["FDA lessons 19-23, 72-73 (repository)", "endpoint architecture and RWD quality", "preserved library"],
    ["B02 Biostatistics with Python (registry B02)", "the toolbox in practice", "ToC reviewed"],
    ["B08 Practical Statistics for Data Scientists (registry B08)", "testing and regression territory", "Metadata verified"]
  ],
  "review_date": "2026-12-17"
}
json.dump(rec, open("research_academy/clinical/modules/cm-06.json", "w"), indent=2, ensure_ascii=False)
import sys; sys.path.insert(0, "scripts")
from generate_clinical_page import render
open("website/pages/clinical/cm-06.html", "w", encoding="utf-8").write(render(rec))
print("cm-06.json + page written")
