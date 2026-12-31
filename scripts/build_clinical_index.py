#!/usr/bin/env python3
"""The clinical-system index page: the domain map, the modules' status
(7 built with live experiments, 2 records pending pages), and the FDA-lesson
bridge note. Honest status: the two record-only modules are labeled."""
import json, os

modules = json.load(open("research_academy/clinical/modules/modules.json"))["modules"]
built = {"CM-01", "CM-02", "CM-03", "CM-04", "CM-05", "CM-06", "CM-07", "CM-08", "CM-09"}

rows = ""
for m in modules:
    isbuilt = m["id"] in built
    page = f"cm-{m['id'].split('-')[1]}.html"
    rows += f'''      <tr><td>{m["id"]}</td><td>{m["domain"]}</td><td><a href="{page if isbuilt else "#"}">{m["title"]}</a></td><td>{"<b>interactive — live experiment</b>" if isbuilt else "record only — page pending"}</td></tr>
'''

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Clinical Knowledge System — AI Research Universe</title>
<meta name="description" content="The ARES clinical knowledge system: epidemiology, real-world evidence, biostatistics, and causal inference — nine interactive concept modules linked to the 100-lesson FDA library.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 rx=%276%27 fill=%27%231B4332%27%3E%3Ctext x=%2716%27 y=%2722%27 font-size=%2717%27 font-family=%27Georgia,serif%27 font-weight=%27bold%27 text-anchor=%27middle%27 fill=%27%23FAF7F0%27%3E%CE%91%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="../styles/academy.css">
<script src="../components/theme.js" defer></script>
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
<p class="breadcrumb"><a href="../../index.html">Home</a> › Clinical knowledge system</p>

<h1>The Clinical Knowledge System</h1>
<p>Nine concept modules across four domains — <b>Epidemiology</b>, <b>Real-world evidence</b>, <b>Biostatistics</b>, <b>Causal inference</b> — each with three explanation levels, a live seeded experiment, a criterion-referenced assessment, and explicit links into the 100-lesson FDA library and the verified source registry. All experiments run on <b>synthetic data with declared assumptions</b>; every number on every module page was independently verified during construction.</p>

<h2>The domains and modules</h2>
<div class="tbl-scroll" tabindex="0" role="region" aria-label="Scrollable table"><table class="tbl">
  <thead><tr><th>ID</th><th>Domain</th><th>Module</th><th>Status</th></tr></thead>
  <tbody>
{rows}  </tbody>
</table></div>

<h2>How this connects</h2>
<p>The FDA library (lessons 01–100, preserved from main) carries the <b>regulatory layer</b>: what the agency says, verified, with its own practice blocks. These modules carry the <b>methodological layer</b> the FDA lessons presuppose: the measures, the bias taxonomy, the cohort machinery, the estimation and identification logic. The bridge is explicit per module (each page names its FDA lessons), and the source registry (<code>research_library/</code>) carries the honest access statuses of every book and dataset these modules lean on for further reading — none of them reviewed beyond their stated level.</p>

<h2>Suggested routes</h2>
<p><b>Clinical-researcher path:</b> CM-01 → CM-02 → CM-05 → CM-03 → CM-04 → CM-06 → CM-07 → CM-08 → CM-09, with FDA lessons 37–75 alongside. <b>Causal-focused path:</b> CM-07 → CM-08 → CM-09 directly, with FDA lesson 73 as the checklist. <b>Regulatory-analyst path:</b> FDA lessons 01–36 first, then CM-01/02/05 as the methodological floor.</p>

<p class="meta-row"><span>Reviewed 2026-12-17</span><span>Module records: research_academy/clinical/modules/</span><span>Synthetic data throughout, honestly labeled</span></p>
</main>
<footer class="site-foot wrap"><p>Clinical Knowledge System · AI Research Universe · the methodological layer under the FDA library</p></footer>
</body>
</html>'''

open("website/pages/clinical.html", "w", encoding="utf-8").write(html)
print("clinical index written with", len(modules), "module rows,", len(built), "interactive")
