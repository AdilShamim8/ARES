#!/usr/bin/env python3
"""The Projects site page: the catalog rendered with statuses, the executed
results' headline numbers, and the honest 20-of-100 progress note."""
import json

cat = json.load(open("research_academy/projects/catalog.json"))
cats = cat["target_distribution"]

rows = ""
for p in cat["first_20"]:
    badge = "✓ executed &amp; verified" if p["status"] == "executed-and-verified" else "protocol — learner-executed"
    cls = "ok-text" if p["status"] == "executed-and-verified" else "warn-text"
    rows += f'''      <tr><td>{p["num"]:03d}</td><td>{p["cat"]}</td><td>{p["title"]}</td><td><b class="{cls}">{badge}</b></td><td>{p["one_liner"]}</td></tr>
'''

dist_rows = "".join(
    f'      <tr><td>{k}</td><td>{v["name"]}</td><td>{v["target"]}</td></tr>\n' for k, v in cats.items())

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Research Projects — AI Research Universe</title>
<meta name="description" content="The ARES project laboratory: the 100-project catalog with the first 20 implemented — executed experiments with recorded results and honest learner-executed protocols.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 rx=%276%27 fill=%27%231B4332%27%3E%3Ctext x=%2716%27 y=%2722%27 font-size=%2717%27 font-family=%27Georgia,serif%27 font-weight=%27bold%27 text-anchor=%27middle%27 fill=%27%23FAF7F0%27%3E%CE%91%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="../styles/academy.css">
<script src="../components/theme.js" defer></script>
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
<p>A structured catalog toward <b>100 verified projects</b> — built in stages, never as 100 superficial notebooks. The <b>first 20</b> are implemented: <b>17 executed and verified</b> (each ran during construction with results recorded, seeds fixed, reproduction one command away) and <b>3 honest learner-executed protocols</b> (a literature search, an RWE assessment, and the manuscript capstone are the *learner's* artifacts — pre-run generics would simulate the work rather than perform it). All experiments run on <b>synthetic data with declared assumptions</b>; every recorded number was verified during construction.</p>

<h2>The first 20</h2>
<div class="tbl-scroll"><table class="tbl">
  <thead><tr><th>#</th><th>Category</th><th>Project</th><th>Status</th><th>In one line</th></tr></thead>
  <tbody>
{rows}  </tbody>
</table></div>

<h2>The 100-project target distribution</h2>
<div class="tbl-scroll"><table class="tbl">
  <thead><tr><th>ID</th><th>Category</th><th>Target</th></tr></thead>
  <tbody>
{dist_rows}  </tbody>
</table></div>

<h2>Headline executed results</h2>
<ul>
  <li><b>P-005:</b> empirical SE sits on theory at every n; the √n law measured (ratios 1.923/1.938 vs theory 2.000); coverage counts the interval's repeat-performance contract.</li>
  <li><b>P-007:</b> the power plan verified against Monte-Carlo (formula 0.801 vs simulated 0.808 at n=63) — and the first-draft formula bug caught by that very check.</li>
  <li><b>P-012:</b> ghost effect 0.814 → stratified 0.077 (truth 0); a genuine Simpson reversal (aggregate −0.120, both strata positive).</li>
  <li><b>P-014:</b> naive 1.510 → matched ATT 0.856 (truth 0.80) with balance closed before outcomes (SMD 0.925 → 0.026).</li>
  <li><b>P-016:</b> age + 3-digit zip isolates <b>92.2%</b> of a synthetic population — "removing names is not anonymization," measured.</li>
  <li><b>P-018:</b> the small transformer trained: loss 2.624 → 1.978, 9,696 parameters, attention rows verified summing to 1.</li>
  <li><b>P-019:</b> two agents statistically indistinguishable (sign p=0.773) yet opposite in error shape — the one-number accuracy lesson.</li>
</ul>

<h2>Where each project lives</h2>
<p>Each project's folder under <code>projects/project-NNN/</code> carries its README (question, objectives, protocol, executed results with the honest table, interpretation, limitations, extensions, references) and — for executed projects — <code>results.json</code> (the recorded run: design declared before execution, seeds, numbers, reproduction command). The catalog record is <code>research_academy/projects/catalog.json</code>.</p>

<p class="meta-row"><span>Reviewed 2026-12-17</span><span>20 of the 100-project staged target</span><span>Synthetic data throughout, honestly labeled</span></p>
</main>
<footer class="site-foot wrap"><p>Project Laboratory · AI Research Universe · executed results recorded; learner protocols honest</p></footer>
</body>
</html>'''
open("website/pages/projects.html", "w", encoding="utf-8").write(html)
print("projects page written")
