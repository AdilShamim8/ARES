#!/usr/bin/env python3
"""Lesson page generator for Days 7-50 (mission-spec-original lessons).

Renders the SAME 18-part architecture as the hand-built Days 1-6 from a lesson
JSON record + section content, so the 44 remaining lessons reuse one verified
component instead of 44 hand-copies. Output: website/pages/day-NN.html.

Each lesson record lives in research_academy/curriculum/lessons/day-NN.json
(the single source of truth alongside curriculum.json)."""
import json, os, sys

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")

def render(rec):
    d = rec["day"]
    nid = f"day-{d:02d}"
    nxt = f"day-{d+1:02d}" if d < 50 else None
    prv = f"day-{d-1:02d}" if d > 1 else None
    secs = rec["sections"]

    def sec(sid, title, body, cls=""):
        if isinstance(body, str):
            body_html = f"<p>{body}</p>"
        else:
            body_html = "\n".join(
                (f"<p>{p}</p>" if isinstance(p, str) else
                 "<ul>" + "".join(f"<li>{li}</li>" for li in p["ul"]) + "</ul>")
                for p in body)
        return f'''  <section aria-labelledby="{sid}">
    <h2 id="{sid}">{title}</h2>
{chr(10).join("    " + l for l in body_html.split(chr(10)))}
  </section>'''

    html_secs = []
    for s in secs:
        html_secs.append(sec(s["id"], s["title"], s["body"]))

    quiz = rec["assessment"]
    qrows = "\n".join(
        f'''      <fieldset class="q"><legend>{i+1}. {esc(q["q"])}</legend>
{chr(10).join("        " + f'<label><input type="radio" name="q{i+1}" value="{letter}"> {esc(opt)}</label>' for letter, opt in zip("abcd", q["opts"]))}
      </fieldset>'''
        for i, q in enumerate(quiz["questions"]))
    key = json.dumps({f"q{i+1}": quiz["key"][i] for i in range(len(quiz["questions"]))})

    skills_rows = "\n".join(
        f'      <tr><td><a href="../../{s["path"]}">{s["name"]}</a></td><td>{s["use"]}</td></tr>'
        for s in rec.get("skills", []))

    refs_rows = "\n".join(
        f'      <tr><td><a href="../../{r["path"]}">{r["name"]}</a></td><td>{r["role"]}</td><td>{r["type"]}</td></tr>'
        for r in rec.get("refs", []))

    nav_prev = f'<a class="btn" href="{prv}.html">← Day {d-1}</a>' if prv else '<span></span>'
    nav_next = f'<a class="btn btn-primary" href="{nxt}.html">Next: Day {d+1} — {esc(rec.get("next_title",""))} →</a>' if nxt else '<a class="btn" href="academy.html">Back to the Academy →</a>'

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Day {d} · {esc(rec["title"])} — Research Academy</title>
<meta name="description" content="Day {d} of the Research Academy ({esc(rec["group_name"])}): {esc(rec["objective"])}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 rx=%276%27 fill=%27%231B4332%27/%3E%3Ctext x=%2716%27 y=%2722%27 font-size=%2717%27 font-family=%27Georgia,serif%27 font-weight=%27bold%27 text-anchor=%27middle%27 fill=%27%23FAF7F0%27%3E%CE%91%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="../styles/academy.css">
<script src="../components/progress.js" defer></script>
<script src="../components/theme.js" defer></script>
</head>
<body>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="../../index.html">AI Research Universe <span class="sub">· ARES</span></a>
    <nav class="site-nav" aria-label="Lesson">
      <a href="academy.html">Academy</a>
      <a href="skills.html">Skills</a>
      <a href="labs/lab-index.html">Lab</a>
      <a href="frontier.html">Frontier</a>
      <a href="day-{d:02d}.html" aria-current="page">Day {d}</a>
      {f'<a href="{nxt}.html">Day {d+1} →</a>' if nxt else ''}
    </nav><button class="btn" id="theme-toggle" aria-label="Cycle color theme (auto, light, dark)">Theme</button>
  </div>
</header>

<main class="wrap">
<p class="breadcrumb"><a href="academy.html">Academy</a> › {esc(rec["group_name"])} › Day {d}</p>

<article class="lesson" data-progress-lesson="{nid}">
  <div class="lesson-head">
    <span class="day-tag">Day {d} · {esc(rec["group_name"])} · ~{rec["duration_minutes"]} min · {esc(rec["difficulty"].title())}</span>
    <h1>{esc(rec["title"])}</h1>
    <p class="meta-row"><span><b>Objective:</b> {esc(rec["objective"])}.</span></p>
    <div class="mastery">
      <button class="st" data-state="studied" onclick="ARESProgress.setFlag('{nid}','studied',!ARESProgress.get().lessons['{nid}']?.studied)">studied</button>
      <span class="st" data-state="practiced">practiced</span>
      <span class="st" data-state="assessmentPassed">assessment passed</span>
      <span class="st" data-state="deliverableSaved">deliverable saved</span>
    </div>
  </div>

{chr(10).join(html_secs)}

{f'''  <section aria-labelledby="assessment">
    <h2 id="assessment">Retrieval practice · mastery assessment</h2>
    <p>Criterion-referenced: {esc(quiz["criterion"])}.</p>
{qrows}
    <div class="widget-bar" style="margin-top: var(--sp-3);">
      <button class="btn btn-primary" id="quiz-submit">Check answers</button>
    </div>
    <div class="feedback" id="quiz-fb" role="status" aria-live="polite"></div>
  </section>'''}

  <section aria-labelledby="dlv">
    <h2 id="dlv">Deliverable {d} · {esc(rec["deliverable"]["title"])}</h2>
    <p>{esc(rec["deliverable"]["desc"])}</p>
    <div class="widget">
      <label for="dlv-input" style="font-family: var(--font-head); font-size:.9rem;">Deliverable — {esc(rec["deliverable"]["prompt"])}</label>
      <textarea class="dlv" id="dlv-input" rows="5"></textarea>
      <div class="widget-bar" style="margin-top: var(--sp-3);">
        <button class="btn btn-primary" id="dlv-save">Save deliverable</button>
      </div>
      <div class="feedback" id="dlv-fb" role="status" aria-live="polite"></div>
    </div>
  </section>

{f'''  <section aria-labelledby="skills">
    <h2 id="skills">ARES skills for this stage</h2>
    <div class="tbl-scroll" tabindex="0" role="region" aria-label="Scrollable table"><table class="tbl">
      <thead><tr><th>Skill</th><th>Use it to…</th></tr></thead>
      <tbody>
{skills_rows}
      </tbody>
    </table></div>
  </section>''' if rec.get("skills") else ''}

  <section aria-labelledby="refs">
    <h2 id="refs">References and status</h2>
    <div class="tbl-scroll" tabindex="0" role="region" aria-label="Scrollable table"><table class="tbl">
      <thead><tr><th>Source</th><th>Role</th><th>Type</th></tr></thead>
      <tbody>
{refs_rows}
      <tr><td>Lesson content basis</td><td>Mission §8 ({esc(rec["group_name"])} group spec)</td><td>mission-spec-original; source PDF not yet supplied</td></tr>
      </tbody>
    </table></div>
    <p class="meta-row"><span>Content status: mission-spec-original</span><span>Reviewed {rec["review_date"]}</span><span>Version {rec["version"]}</span></p>
  </section>

  <nav class="card" aria-label="Lesson navigation" style="display:flex; justify-content: space-between; flex-wrap: wrap; gap: var(--sp-3);">
    {nav_prev}
    {nav_next}
  </nav>
</article>
</main>

<footer class="site-foot wrap">
  <p>Day {d} · {esc(rec["group_name"])} · AI Research Universe · <a href="../../research_academy/curriculum/lessons/day-{d:02d}.json">lesson record</a></p>
</footer>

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
    if (unanswered.length) {{
      fb.dataset.kind = "warn"; fb.textContent = "Unanswered: " + unanswered.join(", ") + " — answer all first.";
      return;
    }}
    var passed = window.ARESProgress.setScore("{nid}", score, {len(quiz["questions"])}, {quiz["pass_score"]});
    fb.dataset.kind = passed ? "ok" : "err";
    fb.textContent = "Score " + score + "/" + {len(quiz["questions"])} + " — " + (passed ? "assessment passed. The mastery chip above is now live." : "not yet passed ({quiz['pass_score']}/{len(quiz['questions'])} needed). Reread the section the missed question came from and retake.");
  }});

  document.getElementById("dlv-save").addEventListener("click", function () {{
    var ok = window.ARESProgress.saveDeliverable("{nid}", document.getElementById("dlv-input").value);
    var fb = document.getElementById("dlv-fb");
    fb.dataset.kind = ok ? "ok" : "warn";
    fb.textContent = ok ? "Deliverable saved on this device. {esc(rec["deliverable"]["feeds"])}" : "Nothing to save yet — write the deliverable first.";
  }});

  document.addEventListener("DOMContentLoaded", function () {{
    var d = window.ARESProgress.get();
    var rec = d.lessons["{nid}"];
    if (rec && rec.deliverable) document.getElementById("dlv-input").value = rec.deliverable;
  }});
}})();
</script>
</body>
</html>
'''

if __name__ == "__main__":
    src = sys.argv[1]
    rec = json.load(open(src))
    out = f"website/pages/day-{rec['day']:02d}.html"
    open(out, "w", encoding="utf-8").write(render(rec))
    print("wrote", out)
