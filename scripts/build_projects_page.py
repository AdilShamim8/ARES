#!/usr/bin/env python3
"""Render the Projects site page FROM THE REGISTRY.

Every number on the page — the hero, the meta description, the category
table, the footer — is read from `research_academy/projects/registry.json`
(derived from the tree by `build_project_registry.py`). Nothing here is a
literal count: the December 2026 defect, a page that still said "first 20 /
17 executed" while the tree held 34 / 31, came from literal prose in this
generator. The progress toggles, the category/status filter and the
per-row README links (added by hand in two earlier sessions) are now part
of the template, so the page is never patched by hand again.

Usage: python3 scripts/build_projects_page.py
"""
import html
import json
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(REPO, "research_academy", "projects", "registry.json")
OUT = os.path.join(REPO, "website", "pages", "projects.html")
GITHUB = "https://github.com/AdilShamim8/ARES/blob/main/"

BADGE = {
    4: ('<b class="ok-text">✓ executed · synthetic data · recorded</b>', "executed"),
    5: ('<b class="ok-text">✓ executed · real data/model · recorded</b>', "executed"),
    6: ('<b class="ok-text">✓ executed · reproduced internally</b>', "executed"),
    7: ('<b class="ok-text">✓ executed · independently reproduced</b>', "executed"),
    3: ('<b class="warn-text">implementation available · not executed</b>', "protocol"),
    2: ('<b class="warn-text">protocol — learner-executed</b>', "protocol"),
    1: ('<b class="warn-text">planned</b>', "protocol"),
}


def esc(s):
    return html.escape(str(s), quote=True)


def first_sentence(text):
    """The opening sentence of a manifest's interpretation — the honest
    headline, taken from the artifact rather than written by hand."""
    if not isinstance(text, str) or not text.strip():
        return None
    m = re.search(r"(?<=[.!?])\s", text.strip())
    return text.strip()[:m.end()].strip() if m else text.strip()


def load_results(path):
    with open(os.path.join(REPO, path), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    with open(REGISTRY, encoding="utf-8") as fh:
        reg = json.load(fh)
    c = reg["counts"]
    projects = reg["projects"]
    with open(os.path.join(REPO, "research_academy", "projects", "catalog.json"), encoding="utf-8") as fh:
        reg_date = json.load(fh)["review_date"]

    rows = []
    for p in projects:
        badge, status = BADGE[p["maturity"]]
        readme = p["artifacts"]["readme"]
        name = (f'<a href="{GITHUB}{esc(readme)}" target="_blank" rel="noopener">{esc(p["title"])}</a>'
                if readme else esc(p["title"]))
        rows.append(
            f'      <tr data-cat="{esc(p["category"])}" data-status="{status}">'
            f'<td><input type="checkbox" class="pj-studied" data-pj-lesson="{p["id"]}" '
            f'aria-label="Mark project {p["id"]} as studied" '
            f'onchange="ARESProgress.setFlag(\'{p["id"]}\',\'studied\',this.checked); pjRefresh()"></td>'
            f'<td>{p["num"]:03d}</td><td>{esc(p["category"])}</td><td>{name}</td><td>{badge}</td>'
            f'<td>{esc(p["one_liner"])}</td></tr>\n')

    dist = "".join(
        f'      <tr><td>{esc(k)}</td><td>{esc(v["name"])}</td><td>{v["target"]}</td>'
        f'<td>{v["built"]}</td><td>{v["executed"]}</td></tr>\n'
        for k, v in c["by_category"].items())

    findings = []
    for p in projects:
        res = p["artifacts"]["results"]
        if not res:
            continue
        r = load_results(res)
        s = first_sentence(r.get("interpretation")) or first_sentence(
            (r.get("executed_results") or {}).get("interpretation") if isinstance(r.get("executed_results"), dict) else None)
        if s:
            findings.append(f'  <li><b>{p["id"]} — {esc(p["title"])}:</b> {esc(s)}</li>\n')

    total, built, executed = c["cataloged"], c["implemented"], c["executed"]
    protocols = c["protocols"]
    documented = sum(1 for p in projects if p["maturity"] >= 2)
    desc = (f"The ARES project laboratory: the 100-project catalog with {documented} documented — "
            f"{executed} executed experiments with recorded results and {protocols} learner-executed protocols.")
    hero = (f"A structured catalog toward <b>{reg['target_total']} verified projects</b> — built in stages, "
            f"never as 100 superficial notebooks. <b>{documented} projects are documented</b>: "
            f"<b>{executed} executed</b> with results recorded in a manifest per project (seeds fixed, one reproduction "
            f"command, every run on <b>synthetic data with declared assumptions</b> — no project has yet been executed on "
            f"real data or models), and <b>{protocols} learner-executed protocols</b> (a literature search, an RWE "
            f"assessment, and the manuscript capstone are the <i>learner's</i> artifacts — pre-run generics would simulate "
            f"the work rather than perform it). {reg['target_total'] - documented} of the {reg['target_total']} are still "
            f"to be built. Every number on this page is generated from the project registry, which is derived from the "
            f"repository tree.")

    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Research Projects — AI Research Universe</title>
<meta name="description" content="{esc(desc)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 rx=%276%27 fill=%27%231B4332%27%3E%3Ctext x=%2716%27 y=%2722%27 font-size=%2717%27 font-family=%27Georgia,serif%27 font-weight=%27bold%27 text-anchor=%27middle%27 fill=%27%23FAF7F0%27%3E%CE%91%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="../styles/academy.css">
<script src="../components/theme.js" defer></script>
<script src="../components/progress.js" defer></script>
<style>
  main code {{ overflow-wrap: anywhere; }}
</style>
</head>
<body>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="../../index.html">AI Research Universe <span class="sub">· ARES</span></a>
    <nav class="site-nav" aria-label="Projects">
      <a href="academy.html">Academy</a>
      <a href="clinical.html">Clinical</a>
      <a href="labs/lab-index.html">Lab</a>
      <a href="projects.html" aria-current="page">Projects</a>
    </nav><button class="btn" id="theme-toggle" aria-label="Cycle color theme (auto, light, dark)">Theme</button>
  </div>
</header>
<main class="wrap">
<p class="breadcrumb"><a href="../../index.html">Home</a> › Research projects</p>

<h1>The Project Laboratory</h1>
<p>{hero}</p>

<h2>The documented projects ({documented})</h2>
<p class="meta-row" id="pj-filter-row">
  <span>Filter:
    <label for="pj-cat">category</label>
    <select id="pj-cat"><option value="all">all</option></select>
    <label for="pj-status">status</label>
    <select id="pj-status"><option value="all">all</option><option value="executed">executed &amp; recorded ({executed})</option><option value="protocol">protocol or planned ({protocols})</option></select>
  </span>
  <span>Your progress (device-local): <b id="pj-count">0</b> projects studied</span>
</p>
<div class="tbl-scroll" tabindex="0" role="region" aria-label="Scrollable table"><table class="tbl">
  <thead><tr><th>Done</th><th>#</th><th>Category</th><th>Project</th><th>Status</th><th>In one line</th></tr></thead>
  <tbody>
{"".join(rows)}  </tbody>
</table></div>

<h2>What the executed experiments found</h2>
<p>Each line is the opening sentence of the experiment's own interpretation, read from its <code>results.json</code> — not written for this page.</p>
<ul>
{"".join(findings)}</ul>

<h2>The {reg['target_total']}-project target distribution</h2>
<div class="tbl-scroll" tabindex="0" role="region" aria-label="Scrollable table"><table class="tbl">
  <thead><tr><th>ID</th><th>Category</th><th>Target</th><th>Built</th><th>Executed</th></tr></thead>
  <tbody>
{dist}  </tbody>
</table></div>

<h2>Where each project lives</h2>
<p>Each project's folder under <code>projects/project-NNN/</code> carries its README (question, objectives, protocol, executed results with the honest table, interpretation, limitations, extensions, references) and — for executed projects — <code>results.json</code> (the recorded run: design declared before execution, seeds, numbers, reproduction command, and an explicit <code>data_kind</code>). The catalog record is <code>research_academy/projects/catalog.json</code>; the registry this page is rendered from is <code>research_academy/projects/registry.json</code>, generated by <code>scripts/build_project_registry.py</code> and checked for staleness in CI.</p>

<p class="meta-row"><span>Registry derived from the tree · reviewed {esc(reg_date)}</span><span>{executed} executed · {protocols} protocols · {reg['target_total'] - documented} to build</span><span>Synthetic data throughout, declared per manifest</span></p>
</main>
<footer class="site-foot wrap"><p>Project Laboratory · AI Research Universe · executed results recorded; learner protocols honest</p></footer>
<script>
function pjRefresh() {{
  var d = window.ARESProgress.get();
  var n = Object.keys(d.lessons || {{}}).filter(function (id) {{
    return id.indexOf("P-") === 0 && d.lessons[id].studied;
  }}).length;
  document.getElementById("pj-count").textContent = String(n);
}}
document.addEventListener("DOMContentLoaded", function () {{
  var d = window.ARESProgress.get();
  document.querySelectorAll(".pj-studied").forEach(function (cb) {{
    var id = cb.getAttribute("data-pj-lesson");
    cb.checked = !!(d.lessons[id] && d.lessons[id].studied);
  }});
  pjRefresh();
  var cats = {{}};
  document.querySelectorAll("tr[data-cat]").forEach(function (r) {{ cats[r.getAttribute("data-cat")] = 1; }});
  var sel = document.getElementById("pj-cat");
  Object.keys(cats).sort().forEach(function (c) {{
    var o = document.createElement("option"); o.value = c; o.textContent = c; sel.appendChild(o);
  }});
  function apply() {{
    var cat = sel.value, st = document.getElementById("pj-status").value;
    document.querySelectorAll("tr[data-cat]").forEach(function (r) {{
      var ok = (cat === "all" || r.getAttribute("data-cat") === cat) && (st === "all" || r.getAttribute("data-status") === st);
      r.style.display = ok ? "" : "none";
    }});
  }}
  sel.addEventListener("change", apply);
  document.getElementById("pj-status").addEventListener("change", apply);
  apply();
}});
</script>
</body>
</html>
'''
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(page)
    print(f"wrote website/pages/projects.html from registry: {documented} documented, {executed} executed, {protocols} protocols, {len(findings)} findings")


if __name__ == "__main__":
    main()
