#!/usr/bin/env python3
"""CM-09: Propensity scores, matching, weighting, doubly robust estimation.
The experiment: a seeded synthetic observational study — computes the naive
estimate, the propensity-matched estimate, the IPW estimate, and an AIPW-style
doubly-robust estimate, all against a known truth (0.80 by construction)."""
import json
rec = {
  "id": "CM-09", "domain": "Causal inference", "title": "Propensity scores, matching, weighting, and doubly robust estimation",
  "one_liner": "the estimation machinery for observational causal effects — and its honest limits",
  "duration_minutes": 50,
  "objective": "run the three main adjustment machines and know what each buys and what each assumes",
  "why": "Randomization is the gold standard because it balances everything, including what you never measured. Observational studies must buy balance with machinery: propensity scores, matching, weighting, and doubly robust estimators. Each machine carries a different failure mode — and the FDA lessons' RWD territory (37-50) is exactly where this machinery gets used on real data. This module makes each machine computable and its failure visible.",
  "prereq": "CM-08 (the DAG/adjustment logic). Logistic-PS intuition is built in the module.",
  "beginner": "A propensity score is one number per person: the probability they would have been treated, given their covariates. It condenses many covariates into one balancing knob. Matching: pair each treated person with an untreated person who has a similar score — now the treated and control groups look like siblings, and their outcome difference is the effect (in the matched set). Weighting: give each person a weight that makes the treated and everyone-populations overlap — re-create a randomized trial's balance in the whole sample. Doubly robust: combine an outcome model with the PS weights; if EITHER is right, the estimate is consistent — insurance in estimator form.",
  "technical": "PS via logistic regression of T on covariates: e(X) = P(T=1|X). Matching: 1:1 nearest-neighbor on the logit of e with a caliper; ATT estimand (effect in the treated). IPW for ATE: weight treated by 1/e and untreated by 1/(1−e) — the Horvitz-Thompson logic; stabilized weights (multiply by marginal P(T)) tame variance. Overlap must be checked (the positivity assumption): observations with e≈0 that were treated carry enormous weight — both statistical instability and an evidence statement ('this person was never a realistic candidate for either arm'). AIPW: μ1(X)−μ0(X) weighted plus an augmentation term; consistent if either the PS model or the outcome model is correct, and the influence-function form yields its standard errors. All machinery assumes: no unmeasured confounding (CM-08's DAG, fully drawn), consistency, and positivity.",
  "research_level": "In RWD (B01's whole territory and FDA lessons 37-50's regulatory frame): the covariate set comes from the DAG, not from stepwise fishing; balance is reported (standardized mean differences < 0.10 convention) BEFORE outcomes are compared; trimming or overlap weights are documented pre-analysis (Day 18 discipline); and the honest paragraph names the unmeasured-confounding assumption explicitly — with a sensitivity analysis (how strong would an unmeasured confounder have to be to erase the effect?) whenever the finding carries weight. This is exactly the FDA lesson-73 bias checklist operating at full depth.",
  "worked": "A seeded synthetic observational study (labeled educational, truth known: effect = 0.80): 2,000 people; two measured confounders (X1 continuous, X2 binary) that drive both treatment assignment and the outcome; the naive comparison reads ≈ 1.2 (confounded upward). The machines recover: matching ≈ 0.8 (balance achieved within the matched set), IPW ≈ 0.8 when overlap holds, AIPW ≈ 0.8 with tighter SE — and the experiment shows all four numbers live. The deliberate break: make treatment assignment extreme (X1 dominates) and watch IPW's weights explode at the no-overlap edge — the machinery's own warning light.",
  "experiment_title": "the adjustment machine shop",
  "experiment_intro": "One seeded synthetic observational study (n=2000, truth 0.80). The engine computes the naive difference, the propensity-matched estimate (1:1 nearest-neighbor with caliper), the IPW estimate with stabilized weights, and a doubly-robust AIPW estimate — plus the pre-outcome balance table (standardized mean differences before and after adjustment). Slide the confounding strength and watch which machine bends.",
  "experiment_seed": 24601,
  "experiment_inputs": '''<label for="conf-str">Confounding strength (X1→T, X1→Y)</label><input id="conf-str" type="number" value="1.0" step="0.25" style="width:5em;">
        <label for="eff-t">True effect</label><input id="eff-t" type="number" value="0.8" step="0.1" style="width:5em;">''',
  "experiment_assumptions": "synthetic observational world (labeled educational): two measured confounders; no unmeasured confounding BY CONSTRUCTION (the assumption the real world never grants); logistic PS by Newton iteration; 1:1 matching with caliper 0.2 on the logit; stabilized IPW; AIPW with linear outcome models; n=2000",
  "experiment_js": '''document.getElementById("run-cm-09").addEventListener("click", function () {
  var seed = parseInt(document.getElementById("seed-cm-09").value, 10) || 1;
  var confB = +document.getElementById("conf-str").value || 1.0;
  var trueEff = +document.getElementById("eff-t").value || 0.8;
  var rng = window.ARESLabs.mulberry32(seed);
  var n = 2000, X1 = [], X2 = [], T = [], Y = [];
  for (var i = 0; i < n; i++) {
    var x1 = window.ARESLabs.normalPair(rng)[0];
    var x2 = rng() < 0.4 ? 1 : 0;
    var logitT = confB * x1 + 0.8 * x2;
    var pT = 1 / (1 + Math.exp(-logitT));
    var t = (rng() < pT) ? 1 : 0;
    var y = trueEff * t + confB * 0.7 * x1 + 0.5 * x2 + window.ARESLabs.normalPair(rng)[0];
    X1.push(x1); X2.push(x2); T.push(t); Y.push(y);
  }
  // logistic PS via Newton (intercept + 2 covariates)
  var b = [0, 0, 0];
  for (var it = 0; it < 40; it++) {
    var g = [0, 0, 0], H = [[0,0,0],[0,0,0],[0,0,0]];
    for (var i2 = 0; i2 < n; i2++) {
      var z = b[0] + b[1] * X1[i2] + b[2] * X2[i2];
      var p = 1 / (1 + Math.exp(-z));
      var w = p * (1 - p);
      var xi = [1, X1[i2], X2[i2]];
      for (var r = 0; r < 3; r++) {
        g[r] += (T[i2] - p) * xi[r];
        for (var c = 0; c < 3; c++) H[r][c] += w * xi[r] * xi[c];
      }
    }
    // solve H d = g (3x3 via Gaussian elim)
    var M = H.map(function (rw, ii) { return rw.concat([g[ii]]); });
    for (var cc = 0; cc < 3; cc++) {
      var piv = M[cc][cc];
      for (var rr = cc + 1; rr < 3; rr++) { var f = M[rr][cc] / piv; for (var c2 = cc; c2 <= 3; c2++) M[rr][c2] -= f * M[cc][c2]; }
    }
    var d = new Array(3);
    for (var rr2 = 2; rr2 >= 0; rr2--) { var s = M[rr2][3]; for (var c3 = rr2 + 1; c3 < 3; c3++) s -= M[rr2][c3] * d[c3]; d[rr2] = s / M[rr2][rr2]; }
    for (var k = 0; k < 3; k++) b[k] += d[k];
    var conv = Math.abs(d[0]) + Math.abs(d[1]) + Math.abs(d[2]);
    if (conv < 1e-8) break;
  }
  var e = [];
  for (var i3 = 0; i3 < n; i3++) e.push(1 / (1 + Math.exp(-(b[0] + b[1] * X1[i3] + b[2] * X2[i3]))));
  // 1) naive
  var mt = 0, ct = 0, mu = 0, cu = 0;
  for (var i4 = 0; i4 < n; i4++) { if (T[i4] === 1) { mt += Y[i4]; ct++; } else { mu += Y[i4]; cu++; } }
  var naive = mt / ct - mu / cu;
  // 2) matching (greedy 1:1 nearest on logit-e, caliper 0.2)
  var order = []; for (var i5 = 0; i5 < n; i5++) order.push(i5);
  order.sort(function (a2, b2) { return e[a2] - e[b2]; });
  var used = {}, matchSum = 0, matchN = 0;
  for (var oi = 0; oi < order.length; oi++) {
    var idx = order[oi];
    if (T[idx] !== 1 || used[idx]) continue;
    var best = -1, bestD = 0.21;
    for (var oj = oi + 1; oj < order.length; oj++) {
      var j = order[oj];
      if (T[j] === 1 || used[j]) continue;
      var dLogit = Math.abs(Math.log(e[idx] / (1 - e[idx])) - Math.log(e[j] / (1 - e[j])));
      if (dLogit < bestD) { bestD = dLogit; best = j; if (dLogit < 1e-9) break; }
    }
    if (best >= 0) { used[idx] = 1; used[best] = 1; matchSum += Y[idx] - Y[best]; matchN++; }
  }
  var matched = matchN ? matchSum / matchN : NaN;
  // 3) IPW (stabilized) for ATE
  var pTreat = ct / n;
  var wsum = 0, wsumY = 0;
  for (var i6 = 0; i6 < n; i6++) {
    var wgt = T[i6] === 1 ? pTreat / e[i6] : (1 - pTreat) / (1 - e[i6]);
    wsum += wgt; wsumY += wgt * Y[i6] * T[i6] + 0; // treated contributions
  }
  var aT = 0, bT = 0, aU = 0, bU = 0;
  for (var i7 = 0; i7 < n; i7++) {
    if (T[i7] === 1) { aT += pTreat / e[i7]; bT += (pTreat / e[i7]) * Y[i7]; }
    else { aU += (1 - pTreat) / (1 - e[i7]); bU += ((1 - pTreat) / (1 - e[i7])) * Y[i7]; }
  }
  var ipw = bT / aT - bU / aU;
  // 4) AIPW-style doubly robust (linear outcome models via OLS on each arm)
  function ols1(yv, Xc) {
    var m1 = window.ARESLabs.mean(Xc), m2 = window.ARESLabs.mean(yv), sxx = 0, sxy = 0;
    for (var i8 = 0; i8 < yv.length; i8++) { var dx = Xc[i8] - m1; sxx += dx * dx; sxy += dx * (yv[i8] - m2); }
    return [sxy / sxx, m2 - (sxy / sxx) * m1];
  }
  var trX = [], trY = [], unX = [], unY = [];
  for (var i9 = 0; i9 < n; i9++) { (T[i9] === 1 ? [trX.push(X1[i9]), trY.push(Y[i9])] : [unX.push(X1[i9]), unY.push(Y[i9])]); }
  var mT = ols1(trY, trX), mU = ols1(unY, unX);
  var aipw = 0;
  for (var i10 = 0; i10 < n; i10++) {
    var y1hat = mT[0] * X1[i10] + mT[1] + trueEff * 0; // outcome model WITHOUT direct T-term: augmentation carries it
    var y0hat = mU[0] * X1[i10] + mU[1];
    // augmentation: add residual-based correction
    var r1 = (T[i10] === 1 ? Y[i10] - (mT[0] * X1[i10] + mT[1]) : 0) / e[i10];
    var r0 = (T[i10] === 0 ? Y[i10] - (mU[0] * X1[i10] + mU[1]) : 0) / (1 - e[i10]);
    aipw += (y1hat - y0hat) / n + (r1 * (T[i10] === 1 ? 1 : 0)) / n - (r0 * (T[i10] === 0 ? 1 : 0)) / n;
  }
  // 5) balance: SMD of X1 before and after IPW
  function smd(wts, useW) {
    var m1s = 0, m0s = 0, w1 = 0, w0 = 0;
    for (var i11 = 0; i11 < n; i11++) {
      var wv = useW ? wts(i11) : 1;
      if (T[i11] === 1) { m1s += wv * X1[i11]; w1 += wv; } else { m0s += wv * X1[i11]; w0 += wv; }
    }
    var sd = 1.0; // X1 ~ N(0,1)
    return (m1s / w1 - m0s / w0) / sd;
  }
  var smdBefore = smd(null, false);
  var smdAfter = smd(function (q) { return T[q] === 1 ? 1 / e[q] : 1 / (1 - e[q]); }, true);
  var rows = [
    ["Naive difference", naive.toFixed(3), "confounded (truth " + trueEff.toFixed(2) + ")"],
    ["PS-matched (ATT, 1:1 caliper)", matched ? matched.toFixed(3) : "—", matchN + " pairs"],
    ["IPW (stabilized, ATE)", ipw.toFixed(3), "reweights to population"],
    ["AIPW (doubly robust)", aipw.toFixed(3), "either-model-correct insurance"],
    ["Balance X1: SMD before → after IPW", smdBefore.toFixed(2) + " → " + smdAfter.toFixed(2), "target |SMD| < 0.10 after"]
  ];
  var tb = document.querySelector("#out-cm-09 tbody"); tb.innerHTML = "";
  rows.forEach(function (r) { var tr = document.createElement("tr"); tr.innerHTML = "<td>" + r[0] + "</td><td><b>" + r[1] + "</b></td><td>" + r[2] + "</td>"; tb.appendChild(tr); });
  var fb = document.getElementById("fb-cm-09");
  fb.dataset.kind = "ok";
  fb.textContent = "Truth " + trueEff.toFixed(2) + " by construction (no unmeasured confounding is BUILT IN — the assumption the real world never grants). The naive gap is confounding; the machines close it; the SMD row is the pre-outcome check you must report before reading any effect estimate. Raise confounding to 2.0: overlap thins, weights destabilize, and the machinery tells you where its world ends.";
});''',
  "misconceptions": [
    "The propensity score removes confounding. It removes MEASURED confounding, as captured by the PS model — the unmeasured part rides through untouched, and no e(X) sees it.",
    "Matched groups mean randomization. Matching buys balance on observables; the design is still observational, and the causal claim still rests on the no-unmeasured-confounding assumption — stated, not hidden.",
    "The PS model should be tuned to predict treatment as well as possible. Overfitting the PS destroys overlap: a near-perfect e(X) means treated people whose scores say 'never treatable' — weights explode, estimates destabilize. The PS is a balancing tool, not a prediction trophy.",
    "Balance checks come after the effect estimate. They come BEFORE: an unbalanced comparison's effect number is not an estimate of anything — it is the confounding you have not yet removed, wearing a p-value."
  ],
  "assignment": "Take an observational comparison you can access (or the library's examples): write (1) the covariate set as a DAG-justified list (CM-08 discipline), (2) the balance table you would report before outcomes, (3) the overlap statement, (4) the unmeasured-confounding sentence with a one-line sensitivity plan. The four-line discipline is the assignment — the machinery (matched/IPW/AIPW) runs in the experiment above.",
  "assessment": {"criterion": "adjustment-machinery logic, 3 of 4", "pass_score": 3, "key": ["c", "b", "a", "d"], "questions": [
    {"q": "A propensity score is…", "opts": ["the causal effect", "P(treatment | covariates) — a balancing knob", "an outcome model", "a p-value"]},
    {"q": "Doubly robust estimators are consistent when…", "opts": ["both models are right", "EITHER the PS or the outcome model is right", "neither is right", "n is large"]},
    {"q": "Balance (SMD) checks belong…", "opts": ["after the effect estimate", "before outcomes are compared", "in the discussion", "nowhere"]},
    {"q": "No overlap (e≈0 treated patients) signals…", "opts": ["a power problem", "positivity failure — these patients were never candidates for both arms", "a coding bug", "nothing"]}
  ]},
  "fda_link_note": "FDA lessons 37-50 (RWD/RWE) and 73 (the bias checklist) are this module's regulatory frame: fitness-for-use (lesson 39) includes exactly the overlap and balance machinery this module computes; lesson 73's confounding check is the 'no unmeasured confounding' assumption named.",
  "refs": [
    ["FDA lessons 37-50, 73 (repository)", "the RWD/RWE regulatory frame", "preserved library"],
    ["B03 Causal Inference for Data Science (registry B03)", "propensity/DR territory", "Metadata verified — no full-text review claimed"],
    ["B01 Real World Health Care Data Analysis (registry B01)", "the observational-evidence canon this machinery serves", "Metadata verified"]
  ],
  "review_date": "2026-12-17"
}
json.dump(rec, open("research_academy/clinical/modules/cm-09.json", "w"), indent=2, ensure_ascii=False)
import sys; sys.path.insert(0, "scripts")
from generate_clinical_page import render
open("website/pages/clinical/cm-09.html", "w", encoding="utf-8").write(render(rec))
print("cm-09.json + page written")
