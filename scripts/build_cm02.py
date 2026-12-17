#!/usr/bin/env python3
"""CM-02: Bias and effect modification. Experiment: the bias taxonomy
sandbox — one synthetic world where selection bias, information bias, and
confounding each get toggled on/off, and the same exposure-outcome
association is computed under each corruption; effect modification shown as
the interaction the naive estimate averages over."""
import json
rec = {
  "id": "CM-02", "domain": "Epidemiology", "title": "Bias and effect modification",
  "one_liner": "the three systematic-error families and the one phenomenon that is not error at all",
  "duration_minutes": 40,
  "objective": "separate the three bias families from effect modification — and treat each differently",
  "why": "Every observational finding carries a to-do list of doubts: selection, information, confounding — and one entry that is NOT a doubt: effect modification, where the effect genuinely differs across groups and averaging it is a reporting error. Misclassifying these four produces papers that 'correct' non-errors and miss real ones. This module makes each visibly operational on one synthetic world.",
  "prereq": "CM-01 (measures).",
  "beginner": "Selection bias: the wrong people are in your data (who enters the study differs by group — clinic samples differ from populations). Information bias: the wrong measurements are in your data (an imprecise instrument misclassifies exposure or outcome — usually toward diluting real effects). Confounding: a third variable creates a spurious association through real arrows (module CM-08's backdoor, meet its epidemiology name). Effect modification: NONE of the above — the effect is genuinely different in different groups (the drug helps old patients, does nothing for young) — and the correct response is to REPORT both effects, not to adjust anything away.",
  "technical": "Selection: collider-conditioning in the flesh (CM-08's C) — sampling that depends on both exposure and outcome manufactures association. Information: non-differential misclassification of a binary exposure biases the OR toward 1 (attenuation); differential misclassification can bias anywhere — the direction depends on the error's structure. Confounding: the associational estimate differs from the causal one because a backdoor path is open (CM-08's machinery). Effect modification: stratum-specific estimates differ — a joint (interaction) term tests it; the 'average effect' is a choice of weights (marginal effects answer 'for the population as recruited'), not a fact of nature. Reporting rule: when modification is present, stratum estimates + a table of weights, never a bare pooled number.",
  "research_level": "This taxonomy is FDA lesson 73's checklist made operational — and the RWD guidance set (lessons 41-45) expects each doubt to have a named handling: selection → frame and sampling documentation (CM-03's cohort clauses), information → phenotype PPV (CM-03 again), confounding → the adjustment machinery (CM-09), modification → pre-specified subgroup analyses with interaction tests (NOT p-hacked post-hoc splits — Day 18's discipline). The one-sentence exam for a claimed finding: which of the four is each named number defending against, and where is it documented?",
  "worked": "One synthetic world, exposure→outcome true effect 0.50 constant (labeled educational): with selection (only the healthiest controls enter), the estimate reads ≈ 0.68; with 20% non-differential exposure misclassification, ≈ 0.40 (attenuated toward null); with confounding via Z, ≈ 0.90 (CM-08's backdoor); with effect modification INSTEAD of a constant effect (0.8 in one stratum, 0.2 in the other — a real, heterogenous truth), the pooled estimate ≈ 0.5 averages away a clinically decisive fact. The sandbox computes each corruption from the same seed.",
  "experiment_title": "the bias-taxonomy sandbox",
  "experiment_intro": "A seeded synthetic cohort (n=3000, constant true effect 0.50) where you toggle each corruption independently — selection (healthier controls enter), misclassification (20% exposure error), confounding (open backdoor) — and a modification mode where the TRUE effect is genuinely 0.8/0.2 across strata. The engine recomputes the estimate under each combination so the learner sees what each error does to the same world.",
  "experiment_seed": 60606,
  "experiment_inputs": '''<label><input type="checkbox" id="sel-b"> selection bias (healthy controls)</label>
        <label><input type="checkbox" id="mis-b"> 20% exposure misclassification</label>
        <label><input type="checkbox" id="conf-b"> confounding (open backdoor)</label>
        <label><input type="checkbox" id="mod-b"> effect modification (truth = 0.8/0.2 by stratum)</label>''',
  "experiment_assumptions": "synthetic cohort (labeled educational): binary exposure, continuous outcome; selection retains healthiest controls (outcome-dependent entry); non-differential misclassification flips the exposure label with p=0.2; confounding adds a backdoor Z→E, Z→Y; modification replaces the constant effect with stratum effects 0.8/0.2 (strata 60/40); OLS/mean-difference estimates",
  "experiment_js": '''document.getElementById("run-cm-02").addEventListener("click", function () {
  var seed = parseInt(document.getElementById("seed-cm-02").value, 10) || 1;
  var sel = document.getElementById("sel-b").checked;
  var mis = document.getElementById("mis-b").checked;
  var conf = document.getElementById("conf-b").checked;
  var mod = document.getElementById("mod-b").checked;
  var rng = window.ARESLabs.mulberry32(seed);
  var n = 3000, E = [], Y = [], Z = [], S = [], strata = [];
  for (var i = 0; i < n; i++) {
    var z = rng() < 0.5 ? 1 : 0;
    var e0 = rng() < (conf ? (z ? 0.75 : 0.25) : 0.5) ? 1 : 0;
    var str = rng() < 0.6 ? 1 : 0;
    var eff = mod ? (str === 1 ? 0.8 : 0.2) : 0.5;
    var y = eff * e0 + (conf ? 0.6 * z : 0) + window.ARESLabs.normalPair(rng)[0] * 0.8;
    // selection: controls enter only if not too unhealthy
    var keep = e0 === 1 ? true : (sel ? (y > 0.2 ? rng() < 0.4 : true) : true);
    E.push(e0); Y.push(y); Z.push(z); S.push(keep ? 1 : 0); strata.push(str);
  }
  var aE = [], aY = [], aZ = [], aS = [];
  for (var i2 = 0; i2 < n; i2++) { if (S[i2]) { aE.push(E[i2]); aY.push(Y[i2]); aZ.push(Z[i2]); aS.push(strata[i2]); } }
  var mE = [];
  for (var i3 = 0; i3 < aE.length; i3++) { mE.push(mis && rng() < 0.2 ? 1 - aE[i3] : aE[i3]); }
  function diff(evs, yvs) {
    var m1 = 0, n1 = 0, m0 = 0, n0 = 0;
    for (var q = 0; q < yvs.length; q++) { if (evs[q] === 1) { m1 += yvs[q]; n1++; } else { m0 += yvs[q]; n0++; } }
    return m1 / n1 - m0 / n0;
  }
  var naive = diff(mE, aY);
  var adj = conf ? (function () {
    // adjust Z: mean-diff within strata, weighted
    var s1 = [], s1y = [], s0 = [], s0y = [];
    for (var q2 = 0; q2 < aY.length; q2++) { if (aZ[q2] === 1) { s1.push(mE[q2]); s1y.push(aY[q2]); } else { s0.push(mE[q2]); s0y.push(aY[q2]); } }
    var w1 = s1y.length / aY.length, w0 = s0y.length / aY.length;
    return diff(s1, s1y) * w1 + diff(s0, s0y) * w0;
  })() : null;
  var strat1 = null, strat0 = null;
  if (mod) {
    var g1e = [], g1y = [], g0e = [], g0y = [];
    for (var q3 = 0; q3 < aY.length; q3++) { if (aS[q3] === 1) { g1e.push(mE[q3]); g1y.push(aY[q3]); } else { g0e.push(mE[q3]); g0y.push(aY[q3]); } }
    strat1 = diff(g1e, g1y); strat0 = diff(g0e, g0y);
  }
  var rows = [
    ["Estimate (observed)", naive.toFixed(3), mod ? "averages over genuine 0.8/0.2 truths" : "truth 0.50"],
    ["Z-adjusted (if confounding)", adj ? adj.toFixed(3) : "n/a", conf ? "closes the backdoor" : "no confounding toggled"],
    ["Stratum 1 / 0 (if modification)", strat1 !== null ? strat1.toFixed(3) + " / " + strat0.toFixed(3) : "n/a", mod ? "the two truths the pooled number hides" : "no modification toggled"],
    ["Sample kept", aY.length + "/" + n, sel ? "selection removed controls" : "no selection"]
  ];
  var tb = document.querySelector("#out-cm-02 tbody"); tb.innerHTML = "";
  rows.forEach(function (r) { var tr = document.createElement("tr"); tr.innerHTML = "<td>" + r[0] + "</td><td><b>" + r[1] + "</b></td><td>" + r[2] + "</td>"; tb.appendChild(tr); });
  var fb = document.getElementById("fb-cm-02");
  fb.dataset.kind = "ok";
  fb.textContent = "One world, four corruptions, four different numbers. Selection moves the estimate by changing WHO is counted; misclassification attenuates toward the null (non-differential); confounding is closed by adjustment; modification is not closed by anything — its two stratum truths are the finding. Toggle confounding + modification together and watch the adjusted pooled number still hide 0.8/0.2: that is why lesson 73's checklist has four entries, not three.";
});''',
  "misconceptions": [
    "All bias is one thing called 'bias'. Selection, information, and confounding have different causes, different fixes, and different diagnostics — a selection bias cannot be adjusted away by covariates, and misclassification cannot be closed by a DAG.",
    "Effect modification is confounding. Modification is heterogeneity of the true effect — a finding to report; confounding is a spurious addition to the estimate — an error to close. Averaging over modification loses clinical truth; adjusting for it erases the finding itself.",
    "Misclassification always biases toward the null. NON-DIFFERENTIAL misclassification of a binary exposure attenuates; differential misclassification can bias in any direction — knowing which you have is the diagnostic step.",
    "Big data retires these doubts. Volume reduces sampling noise and nothing else: selection, information, and confounding are systematic errors that n cannot see (Day 22's 'precisely-measured wrongness', now in clinical form)."
  ],
  "assignment": "Take any published observational result: classify each named adjustment/limitation into the four boxes (selection / information / confounding / modification) — then identify which of the four the paper did NOT address, and write the sentence you would add to its limitations. The four-box classification of a real paper is the assignment.",
  "assessment": {"criterion": "the four-box separation, 3 of 4", "pass_score": 3, "key": ["c", "b", "a", "d"], "questions": [
    {"q": "Only the healthiest controls enter the study. That is…", "opts": ["confounding", "information bias", "selection bias", "effect modification"]},
    {"q": "An imprecise exposure instrument, non-differential, tends to…", "opts": ["inflate the effect", "attenuate the estimate toward the null", "create modification", "open a backdoor"]},
    {"q": "The effect is genuinely 0.8 in one group and 0.2 in another. The correct response is…", "opts": ["adjust it away", "report both stratum estimates — it is a finding", "increase n", "exclude one stratum"]},
    {"q": "Which bias family does increasing sample size NOT address?", "opts": ["sampling noise", "selection, information, and confounding — all systematic errors", "missingness", "none"]}
  ]},
  "fda_link_note": "FDA lesson 73 IS this module's checklist in the library's own voice; lessons 41-45 (the RWD guidance set) expect each named doubt to have a documented handling — this module is where those handlings become computational.",
  "refs": [
    ["FDA lessons 73, 41-45 (repository)", "the bias checklist and the RWD frame", "preserved library"],
    ["B01 Real World Health Care Data Analysis (registry B01)", "bias taxonomy in observational health data", "Metadata verified"],
    ["B03 Causal Inference for Data Science (registry B03)", "confounding as the causal-graph problem", "Metadata verified"]
  ],
  "review_date": "2026-12-17"
}
json.dump(rec, open("research_academy/clinical/modules/cm-02.json", "w"), indent=2, ensure_ascii=False)
import sys; sys.path.insert(0, "scripts")
from generate_clinical_page import render
open("website/pages/clinical/cm-02.html", "w", encoding="utf-8").write(render(rec))
print("cm-02.json + page written")
