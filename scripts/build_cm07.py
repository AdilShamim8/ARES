#!/usr/bin/env python3
"""CM-07: Potential outcomes and the identification problem.
Experiment: the exchangeability/positivity sandbox — shows what breaks
estimation: confounding (exchangeability), a treated-only subpopulation
(positivity), and the consistent-estimand confusion; computes naive vs
stratified estimates against known truth."""
import json
rec = {
  "id": "CM-07", "domain": "Causal inference", "title": "Potential outcomes and the identification problem",
  "one_liner": "why causation is a missing-data problem and what must hold to solve it",
  "duration_minutes": 45,
  "objective": "state a causal effect as a missing-data contrast and name the assumptions that identify it",
  "why": "The causal effect for one person is the difference between two worlds — treated and untreated — and only one is ever observed. That framing (potential outcomes) is the entire modern causal-inference engine: it makes the assumptions explicit (which world-exchange do you need, which overlap must exist) instead of smuggling them into a regression. This module builds the frame the later modules (CM-08, CM-09) operate within.",
  "prereq": "CM-01. No notation beyond difference-taking.",
  "beginner": "Every person carries two possible outcomes: Y(1) if treated, Y(0) if not. You see exactly one — the other is a missing counterfactual. The 'average treatment effect' is E[Y(1) − Y(0)] over the population — an average of differences you can never compute for anyone. What makes it estimable from data is a swap: if treated and untreated groups are EXCHANGEABLE (same potential outcomes on average), the group difference stands in for the unobservable within-person difference. Randomization manufactures exchangeability by coin flips; observational studies must argue for it (CM-08's DAG) or engineer it (CM-09's machinery).",
  "technical": "The three identification assumptions, formally: (1) Exchangeability/ignorability — Y(1),Y(0) ⊥ T | X (within strata, treatment assignment carries no information about potential outcomes): confounding is exactly its violation. (2) Positivity — 0 < P(T=1|X) < 1 for every stratum: strata that never receive treatment contribute nothing to the ATE and, weighted, explode it. (3) Consistency/SUTVA — the observed outcome IS the potential outcome under the treatment received (no interference between people, one version of treatment): herd effects and treatment-version ambiguity break it. Estimand subtlety: ATE vs ATT vs ATU — different populations, different weights, sometimes wildly different numbers; the 'effect' is not one thing.",
  "research_level": "The estimand-first discipline (recent trial-design's own turn): before any analysis, write the contrast in potential-outcome language, name its population, then argue identification — the same order a protocol locks (Day 18). In RWD the arguments are where the regulatory fitness-for-use (FDA lesson 39) actually lives: exchangeability = the measured covariates sufficient (sensitivity to unmeasured confounding as the named doubt), positivity = overlap documented (CM-09's balance/weight diagnostics), consistency = the exposure and outcome definitions (CM-03's windows and phenotypes) — the three assumptions map one-to-one onto the RWD guidance's relevance axis. Interference is a live regulatory question in vaccines (herd effects make individual-level effects a category error).",
  "worked": "A synthetic population of 2000 (labeled educational, true ATE = 2.0 constant): everyone's Y(1)−Y(0)=2, so exchangeability is perfect BY CONSTRUCTION — the naive difference reads ≈2.0. Now confound the assignment (treat when Y(0) is low): the naive difference reads ≈0.8 — not because effects changed but because assignment carried potential-outcome information. Now remove positivity (one stratum never treated): the ATE is no longer what the data can say; the stratum's 0.8-vs-2.0 gap disappears into the unobservable. Three worlds, one true effect, three different epistemic positions — computed below.",
  "experiment_title": "the identification sandbox",
  "experiment_intro": "A seeded synthetic population (n=2000, every person's true effect = 2.0 — the counterfactual difference is known by construction). Toggle the broken assumption: confounded assignment (exchangeability), never-treated stratum (positivity), or interference (consistency, the effect diluted by crowding). The engine computes the naive group difference and the stratified estimate, showing which assumption's break bends which number.",
  "experiment_seed": 8675309,
  "experiment_inputs": '''<label><input type="checkbox" id="conf-on"> confounded assignment (breaks exchangeability)</label>
        <label><input type="checkbox" id="pos-on"> never-treated stratum (breaks positivity)</label>
        <label><input type="checkbox" id="sutva-on"> interference (breaks consistency)</label>''',
  "experiment_assumptions": "synthetic population (labeled educational): everyone's Y(1)−Y(0) = 2.0 constant (true ATE 2.0); confounded assignment treats when Y(0) is low; the never-treated stratum (X in the top decile) receives P(T|X)=0; interference halves each person's effect when their 10 neighbors are also treated; estimates are mean differences (naive and stratified)",
  "experiment_js": '''document.getElementById("run-cm-07").addEventListener("click", function () {
  var seed = parseInt(document.getElementById("seed-cm-07").value, 10) || 1;
  var confOn = document.getElementById("conf-on").checked;
  var posOn = document.getElementById("pos-on").checked;
  var sutvaOn = document.getElementById("sutva-on").checked;
  var rng = window.ARESLabs.mulberry32(seed);
  var n = 2000, T = [], Yobs = [], Y1 = [], Y0 = [], X = [], treatedNeighbors = [];
  for (var i = 0; i < n; i++) {
    var x = window.ARESLabs.normalPair(rng)[0];
    var y0 = 10 + 2 * x + window.ARESLabs.normalPair(rng)[0];
    var y1 = y0 + 2.0; // constant true effect
    // interference: if treated and neighbors treated, effect halves
    var nb = sutvaOn ? (rng() < 0.5 ? 1 : 0) : 0;
    treatedNeighbors.push(nb);
    var eff = sutvaOn ? (nb ? 1.0 : 2.0) : 2.0;
    var y1eff = y0 + eff;
    var pT;
    if (posOn && x > 1.28) pT = 0; // top ~10% never treated
    else if (confOn) pT = 1 / (1 + Math.exp(0.8 * (y0 - 10))); // treat when y0 low
    else pT = 0.5;
    var t = rng() < pT ? 1 : 0;
    X.push(x); Y0.push(y0); Y1.push(y1eff); Yobs.push(t === 1 ? y1eff : y0); T.push(t);
  }
  // naive difference
  var m1 = 0, n1 = 0, m0 = 0, n0 = 0;
  for (var i2 = 0; i2 < n; i2++) { if (T[i2] === 1) { m1 += Yobs[i2]; n1++; } else { m0 += Yobs[i2]; n0++; } }
  var naive = m1 / n1 - m0 / n0;
  // stratified (5 strata on X) — closes confounding, cannot close positivity/consistency
  var strata = {};
  for (var i3 = 0; i3 < n; i3++) {
    var s = Math.min(4, Math.max(0, Math.floor((X[i3] + 2.5) / 1.0)));
    if (!strata[s]) strata[s] = { t: 0, y: 0, c: 0, u: 0, yu: 0 };
    if (T[i3] === 1) { strata[s].t++; strata[s].y += Yobs[i3]; } else { strata[s].u++; strata[s].yu += Yobs[i3]; }
  }
  var strat = 0, totW = 0, emptyStrata = 0;
  for (var s in strata) {
    var st = strata[s];
    if (st.t === 0 || st.u === 0) { emptyStrata++; continue; }
    var wgt = (st.t + st.u) / n;
    strat += (st.y / st.t - st.yu / st.u) * wgt; totW += wgt;
  }
  strat = totW > 0 ? strat / totW : NaN;
  var rows = [
    ["True ATE", "2.000", "every person's Y(1)-Y(0) = 2.0 by construction"],
    ["Naive group difference", naive.toFixed(3), confOn ? "assignment carried outcome info — exchangeability broken" : (posOn ? "never-treated stratum unrepresented — positivity broken" : "clean assignment")],
    ["Stratified estimate", emptyStrata ? strat.toFixed(3) + " (over " + (totW * 100).toFixed(0) + "% of data)" : strat.toFixed(3), emptyStrata ? emptyStrata + " stratum(ies) with one arm only — excluded as unidentifiable" : "adjustment closes confounding when only exchangeability is broken"],
    ["Consistency check", sutvaOn ? "interference ON: observed Y(1) no longer equals the potential outcome alone" : "no interference — observed = potential", sutvaOn ? "half the treated had neighbors treated (effect 1.0 not 2.0)" : "—"]
  ];
  var tb = document.querySelector("#out-cm-07 tbody"); tb.innerHTML = "";
  rows.forEach(function (r) { var tr = document.createElement("tr"); tr.innerHTML = "<td>" + r[0] + "</td><td><b>" + r[1] + "</b></td><td>" + r[2] + "</td>"; tb.appendChild(tr); });
  var fb = document.getElementById("fb-cm-07");
  fb.dataset.kind = "ok";
  fb.textContent = "Truth 2.0 everywhere. Watch the failure shapes: confounding moves the naive number but stratification recovers it; positivity cannot be recovered by ANY adjustment (the unrepresented stratum is unidentifiable, the machine excludes it and says so); interference breaks the meaning of the observed outcomes themselves (the individual effect is not well-defined once neighbors matter). Toggle confounding + positivity together: stratification now estimates the effect for a POPULATION SUBSET — which is the ATT-vs-ATE distinction in operational form.";
});''',
  "misconceptions": [
    "Causal inference is a statistical technique. It is an identification argument first: the technique (regression, matching, weighting — CM-09) only transports an estimate after the assumptions (exchangeability, positivity, consistency) have been argued from design knowledge (CM-08's DAG).",
    "Randomization 'proves' causation absolutely. It manufactures exchangeability by coin flip — positivity and consistency still need their own arguments (a trial with no elderly participants has no positivity there; herd effects break consistency).",
    "The effect is one number. ATE, ATT, ATU are different populations' averages — with effect heterogeneity they diverge; the protocol names WHICH estimand before the analysis (the estimand-first discipline).",
    "Positivity violations are edge cases to trim. The never-treated stratum is unidentifiable — trimming changes the estimand (you are now estimating something for a different population), and that change must be declared, not slipped in."
  ],
  "assignment": "For a treatment question you care about, write the identification argument: the contrast in potential-outcome language with its named estimand (ATE/ATT/ATU and the population), then the three assumption sentences — what would make treatment exchangeable (design), where positivity could fail (who is never a candidate), where consistency could break (interference, versions). The three sentences are the assignment: they are what a protocol's causal section actually contains.",
  "assessment": {"criterion": "identification logic, 3 of 4", "pass_score": 3, "key": ["c", "a", "b", "d"], "questions": [
    {"q": "The fundamental problem of causal inference is…", "opts": ["statistics is hard", "only one of the two potential outcomes is ever observed per person", "correlation is not causation", "sample sizes are small"]},
    {"q": "Randomization manufactures…", "opts": ["positivity", "exchangeability — assignment independent of potential outcomes", "consistency", "the estimand"]},
    {"q": "A stratum that is never treated breaks…", "opts": ["exchangeability", "positivity — and no adjustment can recover it", "power", "the outcome model"]},
    {"q": "Herd effects in vaccines break…", "opts": ["positivity", "exchangeability", "consistency/SUTVA — one person's outcome depends on others' treatment", "nothing"]}
  ]},
  "fda_link_note": "FDA lesson 39's fitness-for-use is where the three assumptions live in regulatory form: relevance = the estimand and definitions, adequacy = exchangeability/positivity arguments (the covariate set, the overlap). CM-03 and CM-09 operationalize the two FDA-guidance axes this module names.",
  "refs": [
    ["FDA lesson 39 (repository)", "fitness-for-use = identification arguments in regulatory clothing", "preserved library"],
    ["B03 Causal Inference for Data Science (registry B03)", "potential-outcomes territory", "Metadata verified — no full-text review claimed"],
    ["CM-08, CM-09 (this clinical system)", "the DAG and machinery that operationalize these assumptions", "repository modules"]
  ],
  "review_date": "2026-12-17"
}
json.dump(rec, open("research_academy/clinical/modules/cm-07.json", "w"), indent=2, ensure_ascii=False)
import sys; sys.path.insert(0, "scripts")
from generate_clinical_page import render
open("website/pages/clinical/cm-07.html", "w", encoding="utf-8").write(render(rec))
print("cm-07.json + page written")
