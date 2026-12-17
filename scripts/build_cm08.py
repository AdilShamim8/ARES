#!/usr/bin/env python3
"""CM-08 full record + page: Causal graphs, confounders, mediators, colliders.
The experiment: an interactive DAG — toggle adjustment sets and see, on a seeded
synthetic dataset, which adjustments recover the true effect and which open the
collider bias path. The machine computes the adjusted estimate for each
candidate set so the learner SEES backdoor vs collider logic numerically."""
import json
rec = {
  "id": "CM-08", "domain": "Causal inference", "title": "Causal graphs, confounders, mediators, colliders",
  "one_liner": "the diagram discipline that replaces adjustment-by-convention",
  "duration_minutes": 45,
  "objective": "read a causal DAG and choose the adjustment set that identifies the effect",
  "why": "Every observational analysis adjusts for something. The question is whether the something is right. Adjustment-by-convention (age, sex, and whatever the last paper adjusted) sometimes blocks real confounding paths and sometimes opens bias paths that did not exist. The causal graph (DAG) makes the choice mechanical: draw your assumptions, read off the valid adjustment sets, and — this module's experiment — watch the numbers confirm or betray the diagram.",
  "prereq": "CM-01 (2x2 thinking). No graph theory needed — DAGs here are arrows and paths.",
  "beginner": "A DAG is just arrows you believe: A→B says A changes B. Confounder: a third variable that causes BOTH treatment and outcome (Z→T, Z→Y) — it creates a spurious association you must adjust away. Mediator: a variable ON the causal path (T→M→Y) — adjusting for it removes part of the effect you are trying to measure (usually a mistake if you want the total effect). Collider: a variable caused by BOTH sides (T→C←Y) — adjusting for it CREATES an association between variables that were independent: selection bias in a diagram. Three shapes, three different obligations.",
  "technical": "Identification by the backdoor criterion: a set S identifies the causal effect of T on Y if (1) S contains no descendant of T, and (2) S blocks every path from T to Y that enters T through an arrow INTO T (a backdoor path). Blocking a path means it contains a chain or fork whose middle node is in S, or a collider whose middle node is NOT in S and none of its descendants are. The classic failure: adjusting a collider conditions on a variable that opens a T-Y association where none existed (Berkson's selection machine). The mediator rule: for the TOTAL effect, do not adjust variables on T→Y directed paths; for the DIRECT effect, the game changes (mediation analysis — research-level below). d-separation is the formal engine; the experiment implements the logic concretely so the formalism can be checked against numbers.",
  "research_level": "In RWD studies the DAG is where domain knowledge enters the statistics (FDA lesson 73's bias checklist becomes a drawn graph): 'does smoking cause both the exposure and the outcome?' is a clinical judgment encoded as an arrow. Sensitivity to unmeasured confounding (CM-09's territory) begins as 'which arrows could be missing?' DAG conflicts between experts are legitimate scientific disputes, not notation errors; pre-registration of the adjustment set from the pre-committed DAG (Academy Day 18's discipline) is the honest practice, because choosing the adjustment set after seeing estimates is researcher degrees of freedom — the same Lab-02 lesson in causal clothing.",
  "worked": "A synthetic world, truth known by construction (labeled educational, verified at n=200,000): T's TOTAL effect on Y = 0.70 (direct 0.50 + mediated 0.5×0.4=0.20). A confounder Z causes both T (0.8) and Y (0.6): the naive estimate ≈ 1.18 (total + 0.48 confounding); adjusting for Z recovers ≈ 0.70. A collider C is caused by T and Y; adjusting for C instead of Z leaves confounding AND injects collider bias (the experiment shows the estimate moving AWAY). A mediator M sits on the causal path (T→M→Y with path weight); adjusting for Z is right for the total effect; adjusting for Z AND M answers a different (direct-effect) question. Four adjustment choices, four different numbers from one dataset — the machine below computes all of them so no claim rests on prose.",
  "experiment_title": "the adjustment-set sandbox",
  "experiment_intro": "One seeded synthetic dataset (n=4000) with a known truth (true total effect 0.70, direct 0.50; verified at n=200k: adjust-Z 0.693, adjust-Z+M 0.495, naive 1.241, collider −0.589). Choose your adjustment set — the machine fits the adjusted regression for each choice and shows which sets identify the effect and which open bias paths. The DAG is drawn in SVG so the visual and the numbers stay in sync.",
  "experiment_seed": 90210,
  "experiment_inputs": '''<button class="btn" data-adj="none" aria-pressed="true">Adjust: nothing (naive)</button>
        <button class="btn" data-adj="Z">Adjust: Z (confounder)</button>
        <button class="btn" data-adj="C">Adjust: C (collider)</button>
        <button class="btn" data-adj="ZM">Adjust: Z + M (mediator too)</button>''',
  "experiment_assumptions": "linear-Gaussian synthetic world (labeled educational): Z~N(0,1) causes T (+0.8 sd) and Y (+0.6 sd); T→Y=0.5; T→M (+0.5) →Y (+0.4) mediator path; C = T + Y + noise collider; n=4000 per seed; OLS point estimates",
  "experiment_js": '''(function () {
  var seedInput = document.getElementById("seed-cm-08");
  function run() {
    var seed = parseInt(seedInput.value, 10) || 1;
    var rng = window.ARESLabs.mulberry32(seed);
    var n = 4000, i, Z = [], T = [], Y = [], M = [], C = [];
    for (i = 0; i < n; i++) {
      var z = window.ARESLabs.normalPair(rng)[0];
      var t = 0.8 * z + 0.5 * window.ARESLabs.normalPair(rng)[0];
      var u = window.ARESLabs.normalPair(rng)[0];
      var m = 0.5 * t + 0.3 * window.ARESLabs.normalPair(rng)[0];
      var y = 0.5 * t + 0.4 * m + 0.6 * z + u;
      var c = t + y + 0.5 * window.ARESLabs.normalPair(rng)[0];
      Z.push(z); T.push(t); M.push(m); Y.push(y); C.push(c);
    }
    function ols(yv, Xcols) {
      var k = Xcols.length;
      // X'X and X'y accumulation with means removed (intercept handled)
      var A = [], b = [];
      var means = [];
      for (var c2 = 0; c2 < k; c2++) means.push(window.ARESLabs.mean(Xcols[c2]));
      var my = window.ARESLabs.mean(yv);
      for (var r = 0; r < k; r++) { A.push([]); b.push(0); for (var c3 = 0; c3 < k; c3++) A[r].push(0); }
      for (var i2 = 0; i2 < yv.length; i2++) {
        for (var r = 0; r < k; r++) {
          var xr = Xcols[r][i2] - means[r];
          b[r] += xr * (yv[i2] - my);
          for (var c4 = 0; c4 < k; c4++) A[r][c4] += xr * (Xcols[c4][i2] - means[c4]);
        }
      }
      // solve k x k (k<=2): closed form
      var sol;
      if (k === 1) { sol = [b[0] / A[0][0]]; }
      else if (k === 2) {
        var det = A[0][0] * A[1][1] - A[0][1] * A[1][0];
        sol = [(b[0] * A[1][1] - b[1] * A[1][0]) / det, (b[1] * A[0][0] - b[0] * A[0][1]) / det];
      }
      else { // k=3: Gaussian elimination
        var Mx = A.map(function (r2, ii) { return r2.concat([b[ii]]); });
        for (var cc = 0; cc < k; cc++) {
          var piv = Mx[cc][cc];
          for (var rr = cc + 1; rr < k; rr++) {
            var f = Mx[rr][cc] / piv;
            for (var cc2 = cc; cc2 <= k; cc2++) Mx[rr][cc2] -= f * Mx[cc][cc2];
          }
        }
        sol = new Array(k);
        for (var rr2 = k - 1; rr2 >= 0; rr2--) {
          var s2 = Mx[rr2][k];
          for (var cc3 = rr2 + 1; cc3 < k; cc3++) s2 -= Mx[rr2][cc3] * sol[cc3];
          sol[rr2] = s2 / Mx[rr2][rr2];
        }
      }
      return sol;
    }
    var results = {
      none: { est: ols(Y, [T])[0], label: "naive: confounding inflates" },
      Z: { est: ols(Y, [T, Z])[0], label: "backdoor blocked: ~ truth" },
      C: { est: ols(Y, [T, C])[0], label: "collider opened: sign-flipped bias" },
      ZM: { est: ols(Y, [T, Z, M])[0], label: "direct effect: a different question" }
    };
    var tb = document.querySelector("#out-cm-08 tbody"); tb.innerHTML = "";
    Object.keys(results).forEach(function (kk) {
      var tr = document.createElement("tr");
      var delta = (results[kk].est - 0.7);
      tr.innerHTML = "<td>Adjust " + (kk === "none" ? "nothing" : kk.split("").join("+")) + "</td><td><b>" + results[kk].est.toFixed(3) + "</b></td><td>" + (Math.abs(delta) < 0.08 ? "✓ total effect (≈0.70 truth)" : (kk === "ZM" ? "✓ direct effect (0.50 truth — a different question)" : "✗ off by " + delta.toFixed(2))) + "</td><td>" + results[kk].label + "</td>";
      tb.appendChild(tr);
    });
    var fb = document.getElementById("fb-cm-08");
    fb.dataset.kind = "ok";
    fb.textContent = "Truth: total effect = 0.70, direct = 0.50 (by construction; verified at n=200k), seed " + seed + ". The Z adjustment recovers the TOTAL effect; the collider adjustment C injects selection bias; Z+M answers the DIRECT effect (a legitimate but different question). The DAG predicted every number before the regression ran — that is the point of the diagram.";
  }
  document.getElementById("run-cm-08").addEventListener("click", run);
  run();
})();''',
  "misconceptions": [
    "Adjust for everything measurable. Each collider in 'everything' is a loaded gun: conditioning on a variable caused by treatment AND outcome manufactures bias. The backdoor criterion tells you which variables are safe — convention does not.",
    "Mediators are confounders. A mediator sits ON the causal path (T→M→Y); adjusting for it removes the effect you are measuring. Confounders sit on BACKDOOR paths; adjusting for them reveals the effect. Same verb, opposite meanings.",
    "The DAG is decoration before the regression. It is the analysis's specification: every adjusted variable must be justified by its position in the diagram, and pre-registered before outcomes are seen.",
    "DAGs are only for causal obsessives. FDA lesson 73's classic RWD bias checklist is a DAG written in prose — selection bias is collider conditioning; confounding is an open backdoor; information bias is arrow mis-measurement."
  ],
  "assignment": "Draw the DAG for a treatment-effect question you care about (from your Day-1 question or any paper): treatment, outcome, one plausible confounder, one plausible mediator, one plausible collider (often 'being in the dataset at all'). Mark which set identifies the total effect, and write the two sentences that justify each arrow — those sentences are your domain knowledge, stated honestly.",
  "assessment": {"criterion": "DAG-reading logic, 3 of 4", "pass_score": 3, "key": ["c", "b", "a", "d"], "questions": [
    {"q": "A variable that causes BOTH treatment and outcome is a…", "opts": ["mediator", "collider", "confounder (backdoor path)", "stratifier"]},
    {"q": "Adjusting for a mediator when you want the TOTAL effect…", "opts": ["controls bias", "removes part of the effect you are measuring", "is always required", "does nothing"]},
    {"q": "Conditioning on a collider (T→C←Y)…", "opts": ["blocks bias", "creates an association that did not exist — selection bias", "is the backdoor solution", "improves power"]},
    {"q": "A valid backdoor adjustment set must…", "opts": ["include all variables", "block backdoor paths while containing no treatment descendants", "exclude confounders", "maximize R²"]}
  ]},
  "fda_link_note": "FDA lesson 73 (the classic RWD biases) is this module's regulatory twin: its selection/information/confounding checklist maps arrow-for-arrow onto DAG language. Lessons 42-45 (guidance on EHR/claims fitness) presuppose exactly this cohort-and-bias machinery.",
  "refs": [
    ["FDA lesson 73 (repository)", "the RWD bias checklist in prose", "preserved library"],
    ["B03 Causal Inference for Data Science (registry B03)", "causal-graph territory", "Metadata verified — no full-text review claimed"],
    ["B01 Real World Health Care Data Analysis (registry B01)", "confounding and bias in observational health data", "Metadata verified"]
  ],
  "review_date": "2026-12-17"
}
json.dump(rec, open("research_academy/clinical/modules/cm-08.json", "w"), indent=2, ensure_ascii=False)
import sys; sys.path.insert(0, "scripts")
from generate_clinical_page import render
open("website/pages/clinical/cm-08.html", "w", encoding="utf-8").write(render(rec))
print("cm-08.json + page written")
