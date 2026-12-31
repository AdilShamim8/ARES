#!/usr/bin/env python3
"""Interactive clinical-module page generator — the mission §6 15-part
structure on the platform's design system, with a live in-page experiment
per module (a seeded computation the learner can run and vary) and a
criterion-referenced assessment. Generates website/pages/clinical/cm-XX.html
from a full module record."""
import json, sys

def esc(s): return str(s).replace("&", "&amp;").replace("<", "&lt;")

def render(rec):
    mid = rec["id"].lower()
    quiz = rec["assessment"]
    qrows = "\n".join(
        f'      <fieldset class="q"><legend>{i+1}. {esc(q["q"])}</legend>\n'
        + "\n".join(f'        <label><input type="radio" name="q{i+1}" value="{L}"> {esc(o)}</label>' for L, o in zip("abcd", q["opts"]))
        + "\n      </fieldset>"
        for i, q in enumerate(quiz["questions"]))
    key = json.dumps({f"q{i+1}": quiz["key"][i] for i in range(len(quiz["questions"]))})

    exp_js = rec["experiment_js"]

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(rec["title"])} — Clinical Knowledge System</title>
<meta name="description" content="{esc(rec["one_liner"])} — module {rec["id"]} of the ARES clinical knowledge system ({esc(rec['domain'])}).">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 rx=%276%27 fill=%27%231B4332%27/%3E%3Ctext x=%2716%27 y=%2722%27 font-size=%2717%27 font-family=%27Georgia,serif%27 font-weight=%27bold%27 text-anchor=%27middle%27 fill=%27%23FAF7F0%27%3E%CE%91%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="../styles/academy.css">
<script src="../components/progress.js" defer></script>
<script src="../components/theme.js" defer></script>
<script src="../components/labs.js"></script>
</head>
<body>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="../../index.html">AI Research Universe <span class="sub">· ARES</span></a>
    <nav class="site-nav" aria-label="Clinical">
      <a href="academy.html">Academy</a>
      <a href="clinical.html" aria-current="page">Clinical</a>
      <a href="labs/lab-index.html">Lab</a>
      <a href="portfolio.html">Portfolio</a>
    </nav><button class="btn" id="theme-toggle" aria-label="Cycle color theme (auto, light, dark)">Theme</button>
  </div>
</header>
<main class="wrap">
<p class="breadcrumb"><a href="clinical.html">Clinical knowledge system</a> › {esc(rec["domain"])} › {rec["id"]}</p>

<article class="lesson" data-progress-lesson="{mid}">
  <div class="lesson-head">
    <span class="day-tag">{rec["id"]} · {esc(rec["domain"])} · ~{rec["duration_minutes"]} min · Beginner-friendly</span>
    <h1>{esc(rec["title"])}</h1>
    <p class="meta-row"><span><b>Objective:</b> {esc(rec["objective"])}.</span></p>
    <div class="mastery">
      <button class="st" data-state="studied" onclick="ARESProgress.setFlag('{mid}','studied',!ARESProgress.get().lessons['{mid}']?.studied)">studied</button>
      <span class="st" data-state="practiced">practiced</span>
      <span class="st" data-state="assessmentPassed">assessment passed</span>
    </div>
  </div>

  <section aria-labelledby="why"><h2 id="why">Why this matters</h2><p>{esc(rec["why"])}</p></section>
  <section aria-labelledby="prereq"><h2 id="prereq">Prerequisites</h2><p>{esc(rec["prereq"])}</p></section>

  <section aria-labelledby="beginner"><h2 id="beginner">Level 1 · Beginner intuition</h2><p>{esc(rec["beginner"])}</p></section>
  <section aria-labelledby="technical"><h2 id="technical">Level 2 · Technical understanding</h2><p>{esc(rec["technical"])}</p></section>
  <section aria-labelledby="research"><h2 id="research">Level 3 · Research-level application</h2><p>{esc(rec["research_level"])}</p></section>

  <section aria-labelledby="worked"><h2 id="worked">Worked example (educational, labeled as such)</h2><p>{esc(rec["worked"])}</p></section>

  <section aria-labelledby="experiment"><h2 id="experiment">Interactive experiment · {esc(rec["experiment_title"])}</h2>
    <div class="widget">
      <p style="font-size:.9rem; color: var(--ink-soft);">{esc(rec["experiment_intro"])}</p>
      <div class="widget-bar">
        <label for="seed-{mid}">Seed</label><input id="seed-{mid}" type="number" value="{rec["experiment_seed"]}" style="width:10em;">
        {rec["experiment_inputs"]}
        <button class="btn btn-primary" id="run-{mid}">Run</button>
      </div>
      <div class="tbl-scroll" tabindex="0" role="region" aria-label="Scrollable table"><table class="tbl" id="out-{mid}"><tbody><tr><td>Run the experiment to compute results.</td></tr></tbody></table></div>
      <div class="feedback" id="fb-{mid}" role="status" aria-live="polite"></div>
      <p style="font-size:.85rem; color: var(--ink-soft);">Assumptions: {esc(rec["experiment_assumptions"])} — an educational simulation, not real patient data.</p>
    </div>
  </section>

  <section aria-labelledby="miscon"><h2 id="miscon">Common mistakes</h2><ul>{"".join(f"<li>{esc(m)}</li>" for m in rec["misconceptions"])}</ul></section>
  <section aria-labelledby="assign"><h2 id="assign">Practical assignment</h2><p>{esc(rec["assignment"])}</p></section>

  <section aria-labelledby="assessment"><h2 id="assessment">Retrieval practice · mastery assessment</h2>
    <p>Criterion-referenced: {esc(quiz["criterion"])}.</p>
{qrows}
    <div class="widget-bar" style="margin-top: var(--sp-3);">
      <button class="btn btn-primary" id="quiz-submit">Check answers</button>
    </div>
    <div class="feedback" id="quiz-fb" role="status" aria-live="polite"></div>
  </section>

  <section aria-labelledby="fda"><h2 id="fda">Linked FDA lessons</h2><p>{esc(rec["fda_link_note"])}</p></section>

  <section aria-labelledby="refs"><h2 id="refs">References and status</h2>
    <div class="tbl-scroll" tabindex="0" role="region" aria-label="Scrollable table"><table class="tbl">
      <thead><tr><th>Source</th><th>Role</th><th>Access status</th></tr></thead>
      <tbody>{"".join(f"<tr><td>{esc(r[0])}</td><td>{esc(r[1])}</td><td>{esc(r[2])}</td></tr>" for r in rec["refs"])}</tbody>
    </table></div>
    <p class="meta-row"><span>Content status: original ARES teaching material</span><span>Reviewed {rec["review_date"]}</span></p>
  </section>
</article>
</main>
<footer class="site-foot wrap"><p>{rec["id"]} · {esc(rec["domain"])} · AI Research Universe · module record: <code>research_academy/clinical/modules/modules.json</code></p></footer>

<script>
(function () {{
  var KEYQ = {key};
  document.getElementById("quiz-submit").addEventListener("click", function () {{
    var score = 0, unanswered = [];
    Object.keys(KEYQ).forEach(function (q) {{
      var sel = document.querySelector("input[name=" + q + "]:checked");
      if (!sel) unanswered.push(q); else if (sel.value === KEYQ[q]) score++;
    }});
    var fb = document.getElementById("quiz-fb");
    if (unanswered.length) {{ fb.dataset.kind = "warn"; fb.textContent = "Unanswered: " + unanswered.join(", ") + " — answer all first."; return; }}
    var passed = window.ARESProgress.setScore("{mid}", score, {len(quiz["questions"])}, {quiz["pass_score"]});
    fb.dataset.kind = passed ? "ok" : "err";
    fb.textContent = "Score " + score + "/" + {len(quiz["questions"])} + " — " + (passed ? "assessment passed." : "not yet passed ({quiz['pass_score']}/{len(quiz['questions'])} needed); reread the section the missed question came from.");
  }});

  // the experiment
  {exp_js}
}})();
</script>
</body>
</html>
'''
''
