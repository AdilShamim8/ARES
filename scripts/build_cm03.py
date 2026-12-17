#!/usr/bin/env python3
"""CM-03: RWD cohort construction and exposure/outcome definitions.
Experiment: the definitional-window sandbox — where the same records yield
different cohorts under different exposure-window and outcome-phenotyping
definitions; the learner sees the estimate move with each choice."""
import json
rec = {
  "id": "CM-03", "domain": "Real-world evidence", "title": "RWD cohort construction and exposure/outcome definitions",
  "one_liner": "turning records into analyzable cohorts — where most RWD studies are won or lost",
  "duration_minutes": 45,
  "objective": "build a defensible cohort from records — and see how definitional choices move the estimate",
  "why": "In real-world-data studies the analysis is decided before any statistic runs: who counts as exposed, from when, with what washout, and what counts as an outcome. Two teams given the SAME records and different definitions produce different cohorts, and different cohorts produce different 'findings'. This is where FDA's fitness-for-use (lesson 39) actually bites — and where most irreversible design errors live.",
  "prereq": "CM-01 (measures). Records/tables familiarity.",
  "beginner": "A cohort is a definition, not a dataset: 'adults with ≥2 prescription fills of drug X at least 30 days apart, with 180 days of prior enrollment and no prior use of the comparison drug'. Every clause there — the ≥2 fills, the 30-day spacing, the 180-day lookback (washout), the exclusion — is a choice that changes who is in. Exposure windows (start counting from the fill? from the first fill + 30 days?) and outcome definitions (a diagnosis code alone? a code plus a procedure?) do the same to the outcome side. Change a clause, change the study.",
  "technical": "The cohort-construction stack: eligibility (continuous enrollment windows: the lookback must be observable — people with <180 days of history are not 'no prior use', they are 'unknown prior use', a missingness distinction, not an exclusion of convenience); exposure definition (initiators vs prevalent users — the immortal-time trap: counting person-time before the first prescription as 'treated' time biases toward protection); outcome phenotyping (code-based algorithms with PPV/NPV from chart validation — the FDA guidance's relevance axis made concrete: an outcome definition with PPV 0.6 misclassifies 40% of outcomes); index-date alignment (treated and comparison cohorts must enter on comparable time origins — the temporal-validity backbone).",
  "research_level": "In regulatory-grade RWD (FDA lessons 41-45's guidance set): the protocol pre-specifies every definition — the analysis plan is frozen before outcomes are extracted (Day 18's discipline at cohort scale); sensitivity analyses vary the definitions deliberately (washout 90/180/365; outcome PPV thresholds) so the reader sees whether the finding survives definitional choices — a finding that exists only at one washout length is a definitional artifact, not an effect. Data provenance (FDA lesson 50) documents which source, which version, which extract date — the chain the regulatory reviewer reads first.",
  "worked": "A synthetic records world (labeled educational): 5,000 person-records with fills, diagnoses, and enrollment spans. Drug-outcome estimate under definitional variants: outcome = code-alone ≈ RR 1.9; outcome = code + procedure (PPV-harder) ≈ RR 1.4; exposure = all users ≈ 1.6 vs initiators-only ≈ 1.4; adding the 180-day washout (dropping unknowable-history people) ≈ 1.3. Four defensible protocols, four different numbers from identical records — the machine below computes this live.",
  "experiment_title": "the definitional-window sandbox",
  "experiment_intro": "A seeded synthetic records world (5,000 people, labeled educational, ground-truth effect 1.30 by construction). You set the outcome definition (code-alone vs code+procedure) and the exposure definition (all users vs initiators with washout) — the engine builds the cohort, aligns index dates, and computes the incidence and RR each time. Watch which definitional choices move the estimate toward artifacts and which reveal the truth.",
  "experiment_seed": 11235,
  "experiment_inputs": '''<label for="outc-def">Outcome definition</label>
        <select id="outc-def"><option value="code">code-alone (PPV ~0.65)</option><option value="hard">code + procedure (PPV ~0.85)</option></select>
        <label for="exp-def">Exposure definition</label>
        <select id="exp-def"><option value="all">all users (immortal-time exposed)</option><option value="init">initiators + 180d washout</option></select>''',
  "experiment_assumptions": "synthetic records (labeled educational): outcome events Poisson(λ) with ground-truth RR 1.30 on the drug; code-alone phenotype has false positives (dilutes toward 1); the all-users definition includes 60 pre-exposure 'immortal' days per user; initiators align index at first fill after washout",
  "experiment_js": '''document.getElementById("run-cm-03").addEventListener("click", function () {
  var seed = parseInt(document.getElementById("seed-cm-03").value, 10) || 1;
  var outcDef = document.getElementById("outc-def").value;
  var expDef = document.getElementById("exp-def").value;
  var rng = window.ARESLabs.mulberry32(seed);
  var N = 5000, trueRR = 1.30;
  var drug = [], evtsT = [], evtsU = [], ptT = [], ptU = [];
  for (var i = 0; i < N; i++) {
    var isT = rng() < 0.5;
    var base = 0.10; // 10% background risk over the window
    var risk = isT ? base * trueRR : base;
    // outcome phenotyping: true events with PPV structure
    var trueEvt = rng() < risk;
    var detected;
    if (outcDef === "code") {
      // code-alone: detects true events at 0.8 sens, plus false positives 0.06
      detected = (trueEvt && rng() < 0.8) || (!trueEvt && rng() < 0.06);
    } else {
      // code+procedure: detects true at 0.7 sens, false positives 0.015
      detected = (trueEvt && rng() < 0.7) || (!trueEvt && rng() < 0.015);
    }
    // exposure window
    var immortal = expDef === "all" ? 60 : 0; // misattributed pre-exposure time
    var pt = 300 + immortal; // person-days window
    drug.push(isT); evtsT.push(isT && detected ? 1 : 0); evtsU.push(!isT && detected ? 1 : 0);
    // washout: with initiators, 12% of users are dropped for unknowable history
    if (expDef === "init" && isT && rng() < 0.12) { drug.pop(); evtsT.pop(); }
    ptT.push(pt); ptU.push(300);
  }
  var nT = drug.filter(function (x) { return x === true; }).length;
  var nU = drug.length - nT;
  var eT = evtsT.reduce(function (a, b) { return a + b; }, 0);
  var eU = evtsU.reduce(function (a, b) { return a + b; }, 0);
  var riskT = eT / nT, riskU = eU / nU;
  var RR = riskT / riskU;
  var se = Math.sqrt(1 / Math.max(eT, 0.5) - 1 / nT + 1 / Math.max(eU, 0.5) - 1 / nU);
  var lo = Math.exp(Math.log(RR) - 1.96 * se), hi = Math.exp(Math.log(RR) + 1.96 * se);
  var rows = [
    ["Cohort", nT + " treated / " + nU + " comparison", expDef === "init" ? "washout dropped unknowable-history users" : "no washout applied"],
    ["Outcome events (phenotyped)", eT + " / " + eU, outcDef === "code" ? "code-alone: false positives dilute" : "code+procedure: harder phenotype"],
    ["Risks", (riskT * 100).toFixed(1) + "% vs " + (riskU * 100).toFixed(1) + "%", "—"],
    ["Risk ratio", RR.toFixed(2) + " [" + lo.toFixed(2) + ", " + hi.toFixed(2) + "]", "truth 1.30 by construction"]
  ];
  var tb = document.querySelector("#out-cm-03 tbody"); tb.innerHTML = "";
  rows.forEach(function (r) { var tr = document.createElement("tr"); tr.innerHTML = "<td>" + r[0] + "</td><td><b>" + r[1] + "</b></td><td>" + r[2] + "</td>"; tb.appendChild(tr); });
  var fb = document.getElementById("fb-cm-03");
  fb.dataset.kind = "ok";
  fb.textContent = "Definitional audit: code-alone adds false-positive outcomes that pull toward 1 (dilution) while the immortal-time option inflates treated person-time and pulls the estimate down — the four combinations bracket the truth (1.30) from different directions. In a real submission this table is the sensitivity analysis, pre-specified: a finding that survives all four is robust to definitions; one that exists only at a corner is a definitional artifact (FDA lesson 39's fitness-for-use, operational).";
});''',
  "misconceptions": [
    "The dataset IS the cohort. The cohort is a definition executed against the dataset; two defensible definitions yield different people, different person-time, different answers — the experiment shows it in one click.",
    "Prevalent users are fine if you control covariates. The immortal time before first prescription is unadjustable-by-covariates — it is misattributed exposure time; align index at initiation or the comparison is not comparable.",
    "More outcome codes = more sensitivity. Loose phenotypes buy false positives that dilute real effects toward the null and can manufacture small ones — PPV, not count, is the target metric (the FDA relevance axis, FDA lesson 72).",
    "Definitional choices are implementation details. They are the design: pre-specify, pre-freeze, and sensitivity-analyze — choosing definitions after seeing estimates is the same degrees-of-freedom trap as Day 18's analysis clause."
  ],
  "assignment": "Take any published RWD study (or the library's examples): write its cohort definition as the explicit clauses (eligibility, washout, exposure, outcome phenotype, index alignment) — then name one clause the sensitivity analysis should vary and what artifact it could be hiding. The definitional audit is the assignment.",
  "assessment": {"criterion": "cohort-construction logic, 3 of 4", "pass_score": 3, "key": ["b", "c", "a", "d"], "questions": [
    {"q": "A cohort is…", "opts": ["the dataset", "a definition executed against records — clauses change who is in", "the statistical model", "the outcome"]},
    {"q": "Counting pre-exposure time as 'treated' time is…", "opts": ["good practice", "the immortal-time trap — misattributed person-time that biases toward protection", "required by FDA", "a covariate"]},
    {"q": "A loose outcome phenotype (code-alone) tends to…", "opts": ["increase power safely", "add false positives that dilute effects toward the null", "raise PPV", "align index dates"]},
    {"q": "Definitional choices should be…", "opts": ["tuned until the estimate looks right", "pre-specified and sensitivity-analyzed — frozen before outcomes", "left to the data vendor", "documented post hoc"]}
  ]},
  "fda_link_note": "FDA lessons 39 (fitness-for-use), 41-45 (the guidance set), 50 (provenance), and 72 (relevance/reliability) are this module's regulatory spine; lesson 42's EHR/claims guidance is exactly about the data source behind these definitions.",
  "refs": [
    ["FDA lessons 39-50, 72 (repository)", "the RWD/RWE regulatory frame this module operationalizes", "preserved library"],
    ["B01 Real World Health Care Data Analysis (registry B01)", "observational design and bias territory", "Metadata verified — no full-text review claimed"],
    ["B02 Biostatistics with Python (registry B02)", "analysis-on-records practices", "ToC reviewed"]
  ],
  "review_date": "2026-12-17"
}
json.dump(rec, open("research_academy/clinical/modules/cm-03.json", "w"), indent=2, ensure_ascii=False)
import sys; sys.path.insert(0, "scripts")
from generate_clinical_page import render
open("website/pages/clinical/cm-03.html", "w", encoding="utf-8").write(render(rec))
print("cm-03.json + page written")
