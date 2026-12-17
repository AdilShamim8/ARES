#!/usr/bin/env python3
"""CM-01 full record + page: Incidence, prevalence, and study designs.
The experiment: a live cohort/case-control calculator on a seeded synthetic
population — computes prevalence, cumulative incidence, incidence-rate, RR, OR
with correct CIs (log-based), demonstrating which design yields which measure."""
import json
rec = {
  "id": "CM-01", "domain": "Epidemiology", "title": "Incidence, prevalence, and study designs",
  "one_liner": "the population-health measurement system: counts, rates, and the designs that produce them",
  "duration_minutes": 40, "objective": "compute the core epidemiological measures and choose the design that produces each",
  "why": "Every clinical or public-health number you will ever read — rates, risks, associations — comes from one of a handful of measurement designs. Misreading which design produced a number is the most common error in the literature: prevalence quoted as risk, an odds ratio quoted as a risk ratio when the outcome is common. This module makes the design-to-measure map explicit and computable.",
  "prereq": "None — this is the entry module of the clinical system. Basic arithmetic fluency.",
  "beginner": "Prevalence is a snapshot: how many people have the condition right now, divided by how many were surveyed. Incidence is a movie: how many NEW cases appear over a period among people who started healthy. A cohort study follows people forward and can measure incidence directly. A case-control study starts from the outcome and looks backward — it cannot measure incidence, only exposure odds. That single asymmetry drives everything else.",
  "technical": "Cumulative incidence (risk) = new cases / population at risk over the period; incidence rate = cases / person-time, the denominator that respects people joining and leaving. Prevalence ≈ incidence × duration (the steady-state relation). From a 2×2 table (a exposed-cases, b exposed-noncases, c unexposed-cases, d unexposed-noncases): risk ratio = [a/(a+b)] / [c/(c+d)]; rate ratio uses person-time; odds ratio (cohort or case-control) = ad/bc — and OR approximates RR only when the outcome is rare (<~10%); for common outcomes OR overstates RR — the exact trap of the module's quiz. Confidence intervals on RR/OR are computed on the log scale: ln(RR) ± 1.96·sqrt(1/a − 1/(a+b) + 1/c − 1/(c+d)) for RR; ln(OR) ± 1.96·sqrt(1/a+1/b+1/c+1/d) for OR.",
  "research_level": "In a real protocol you choose the design from the question's time structure: a rare outcome forces case-control (you cannot wait for enough cohort cases); a slow onset makes cross-sectional prevalence the feasible measure; a rate question (time-to-event) demands person-time. In real-world-data studies (the FDA lessons 37-50 territory), the 'cohort' is constructed from records (module CM-03) and every measure inherits the data-source's validity caveats. Registry linkage (SEER-style) can give true population incidence; claims-based incidence requires case definitions with documented positive predictive value.",
  "worked": "A synthetic town of 10,000 (labeled educational): 40 people have the condition on January 1 (prevalence 0.4%); 120 new cases appear during the year among the 9,960 at risk (cumulative incidence ≈ 1.20%; incidence rate ≈ 120/9,920 person-years ≈ 1.21 per 100 person-years if we credit half a year to the cases). Exposed (smoker-like) 2,000 people see 60 of the 120 cases; unexposed 8,000 see 60: RR = (60/2000)/(60/8000) = 4.0 — but the OR = (60·7940)/(1940·60) ≈ 4.10: already diverging at ~3% outcome risk, and the gap grows exactly as the outcome gets more common. The experiment below computes all of this live from a 2×2 you control.",
  "experiment_title": "the 2×2 measure machine",
  "experiment_intro": "Set the four cells of a synthetic 2×2 table (or roll a seeded synthetic population). The machine computes prevalence, cumulative incidence, rate (person-time), RR and OR each with its log-scale CI — and shows the OR-vs-RR divergence as the outcome becomes common.",
  "experiment_seed": 31337,
  "experiment_inputs": '''<label for="a-cell">a (exposed, cases)</label><input id="a-cell" type="number" value="60" style="width:5em;">
        <label for="b-cell">b (exposed, non)</label><input id="b-cell" type="number" value="1940" style="width:5em;">
        <label for="c-cell">c (unexp, cases)</label><input id="c-cell" type="number" value="60" style="width:5em;">
        <label for="d-cell">d (unexp, non)</label><input id="d-cell" type="number" value="7940" style="width:5em;">''',
  "experiment_assumptions": "closed synthetic population, equal follow-up (person-time ≈ n·T with half-time credited to cases); log-scale normal-approximation CIs (valid for moderate cell counts)",
  "experiment_js": '''document.getElementById("run-cm-01").addEventListener("click", function () {
  var a = +document.getElementById("a-cell").value, b = +document.getElementById("b-cell").value,
      c = +document.getElementById("c-cell").value, d = +document.getElementById("d-cell").value;
  function logci(logm, se) { var z = 1.96; return "[" + Math.exp(logm - z * se).toFixed(2) + ", " + Math.exp(logm + z * se).toFixed(2) + "]"; }
  var n = a + b + c + d;
  var riskE = a / (a + b), riskU = c / (c + d);
  var RR = riskE / riskU, seRR = Math.sqrt(1/a - 1/(a+b) + 1/c - 1/(c+d));
  var OR = (a * d) / (b * c), seOR = Math.sqrt(1/a + 1/b + 1/c + 1/d);
  var ptE = (a + b) - 0.5 * a, ptU = (c + d) - 0.5 * c;
  var IR = (a / ptE) / (c / ptU);
  var rows = [
    ["Prevalence (whole pop, snapshot)", ((a + c) / n * 100).toFixed(2) + "%", "—"],
    ["Cumulative incidence — exposed", (riskE * 100).toFixed(2) + "%", "—"],
    ["Cumulative incidence — unexposed", (riskU * 100).toFixed(2) + "%", "—"],
    ["Risk ratio (RR)", RR.toFixed(3), logci(Math.log(RR), seRR)],
    ["Odds ratio (OR)", OR.toFixed(3), logci(Math.log(OR), seOR)],
    ["Rate ratio (person-time)", IR.toFixed(3), "—"],
    ["OR ÷ RR divergence", (OR / RR).toFixed(3) + "×", "grows as outcome becomes common"]
  ];
  var tb = document.querySelector("#out-cm-01 tbody"); tb.innerHTML = "";
  rows.forEach(function (r) {
    var tr = document.createElement("tr"); tr.innerHTML = "<td>" + r[0] + "</td><td><b>" + r[1] + "</b></td><td>" + r[2] + "</td>"; tb.appendChild(tr);
  });
  var fb = document.getElementById("fb-cm-01");
  fb.dataset.kind = "ok";
  fb.textContent = "Outcome risk unexposed: " + (riskU * 100).toFixed(1) + "% — the OR/RR gap is " + ((OR / RR - 1) * 100).toFixed(1) + "% and grows as you raise the case counts. Raise c and d until risk passes ~10%: the OR visibly overstates the RR.";
});''',
  "misconceptions": [
    "Prevalence measures risk. Prevalence mixes how often a condition starts with how long it lasts; a chronic disease can be prevalent while barely incident.",
    "The odds ratio is the risk ratio. Only when the outcome is rare; the module's machine shows the divergence growing with cell counts.",
    "Case-control studies measure incidence. They sample from the outcome — no denominator of person-time exists; they measure exposure odds. (Their OR estimates the incidence-rate ratio under certain designs — a research-level subtlety, stated here to be exact.)",
    "A big population fixes measurement. The denominators must be the population AT RISK — including the wrong people (existing cases) inflates prevalence and corrupts incidence."
  ],
  "assignment": "Take any clinical finding cited in a paper you can access (or the library's biomedical example set): identify the design, the measure it actually produced (prevalence / risk / rate / RR / OR), and run the numbers through the machine above to verify the paper's arithmetic and CI honesty. Write the three-line audit: design → measure → CI check.",
  "assessment": {"criterion": "design-to-measure mapping, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"], "questions": [
    {"q": "A study reports '30% of clinic patients have the condition.' That number is a…", "opts": ["cumulative incidence", "prevalence (snapshot)", "incidence rate", "a risk ratio"]},
    {"q": "Which design can directly measure incidence (new cases over time)?", "opts": ["case-control", "cross-sectional", "cohort (follow-up)", "case series"]},
    {"q": "The odds ratio approximates the risk ratio only when…", "opts": ["always", "the outcome is rare", "the exposure is rare", "the sample is large"]},
    {"q": "Prevalence ≈ incidence × duration describes…", "opts": ["a bias", "the steady-state relation between snapshot and movie", "a CI formula", "confounding"]}
  ]},
  "fda_link_note": "FDA lesson 73 (the classic RWD biases) assumes this vocabulary; lessons 37-50 (RWD/RWE) repeatedly rely on cohort-construction measures this module computes. The regulatory lessons carry the source rules; this module carries the arithmetic they presuppose.",
  "refs": [
    ["FDA lessons 37-50, 73 (repository)", "the RWD/RWE regulatory and bias context", "preserved library, verified 2026-12-11"],
    ["B01 Real World Health Care Data Analysis (registry B01)", "observational design territory", "Metadata verified — no full-text review claimed"],
    ["B05 Biostatistics For Dummies 2e (registry B05)", "beginner statistical intuition", "Metadata verified"]
  ],
  "review_date": "2026-12-17"
}
json.dump(rec, open("research_academy/clinical/modules/cm-01.json", "w"), indent=2, ensure_ascii=False)
# generate the page via the shared generator
import sys; sys.path.insert(0, "scripts")
from generate_clinical_page import render
open("website/pages/clinical/cm-01.html", "w", encoding="utf-8").write(render(rec))
print("cm-01.json + page written")
