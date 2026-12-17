#!/usr/bin/env python3
"""The FDA Academy site page: the 100-lesson library rendered as an
interactive browser — 10 blocks by topic (from the FDA_CURRICULUM_AUDIT
map), each lesson linked, with the practice-block note and the regulatory
hierarchy warning."""
import os

DIR = "research_paper_writing/10_FDA_REGULATORY"
lessons = []
for f in sorted(os.listdir(DIR)):
    if f == "README.md" or not f.endswith(".md"):
        continue
    n = int(f.split("_")[0])
    title = open(os.path.join(DIR, f), encoding="utf-8").readline().lstrip("# ").strip()
    lessons.append((n, f, title))

BLOCKS = [
    ("The agency", 1, 8), ("Statute & regulation", 9, 18), ("The pipeline", 19, 36),
    ("Real-world data & evidence", 37, 50), ("Provenance & privacy", 51, 54),
    ("Datasets & access", 55, 69), ("Working with RWD", 70, 75),
    ("Regulatory developments", 76, 85), ("Learning resources", 86, 97),
    ("The capstone", 98, 100),
]

body = ""
for name, lo, hi in BLOCKS:
    items = "".join(
        f'        <li><a href="../../research_paper_writing/10_FDA_REGULATORY/{fname}">{n:03d} · {title}</a></li>\n'
        for n, fname, title in lessons if lo <= n <= hi)
    body += f'''  <section aria-labelledby="blk-{lo}">
    <h2 id="blk-{lo}">{name} <span class="meta-row" style="display:inline">lessons {lo:03d}–{hi:03d}</span></h2>
    <ul style="columns: 2; column-gap: var(--sp-4);" class="lesson-list">
{items}    </ul>
  </section>
'''

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FDA Academy — AI Research Universe</title>
<meta name="description" content="The FDA Academy: all 100 lessons of the FDA & real-world-data library — concept, in-your-paper, verified sources, practice blocks — organized into ten browsable topic blocks with the regulatory hierarchy warnings stated.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 rx=%276%27 fill=%27%231B4332%27%3E%3Ctext x=%2716%27 y=%2722%27 font-size=%2717%27 font-family=%27Georgia,serif%27 font-weight=%27bold%27 text-anchor=%27middle%27 fill=%27%23FAF7F0%27%3E%CE%91%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="../styles/academy.css">
<script src="../components/theme.js" defer></script>
</head>
<body>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="../../index.html">AI Research Universe <span class="sub">· ARES</span></a>
    <nav class="site-nav" aria-label="FDA">
      <a href="academy.html">Academy</a>
      <a href="fda.html" aria-current="page">FDA</a>
      <a href="clinical.html">Clinical</a>
      <a href="projects.html">Projects</a>
    </nav><button class="btn" id="theme-toggle" aria-label="Cycle color theme (auto, light, dark)">Theme</button>
  </div>
</header>
<main class="wrap">
<p class="breadcrumb"><a href="../../index.html">Home</a> › FDA Academy</p>

<h1>The FDA Academy</h1>
<p>All <b>100 lessons</b> of the FDA &amp; real-world-data library — each with the three-part structure (<b>concept · in your paper · sources &amp; where to verify</b>), every external fact verified against primary sources on 11 December 2026, and (since the 2026-12-17 expansion) a <b>practice block</b>: retrieval questions, a mini-exercise, and a mastery criterion, grounded in each lesson's own content.</p>
<p class="card" style="border-style: dashed;"><b>The hierarchy warning.</b> Regulatory sources have grades — binding law (eCFR, HIPAA) &gt; final guidance &gt; draft guidance &gt; program pages. Guidance is the agency's current thinking, <b>not law</b>; device guidance does not transfer to drugs or biologics; draft guidance is draft. The library's citations carry these distinctions; the registry (<code>research_library/sources/regulatory/registry.json</code>) encodes them. This site is educational and certifies nothing.</p>
<p class="meta-row"><span><b>100</b> lessons · <b>10</b> topic blocks</span><span>Practice blocks on every lesson</span><span>Sources verified 2026-12-11</span></p>

{body}
<h2>The methodological layer</h2>
<p>These lessons carry the <b>regulatory layer</b>. The <a href="clinical.html">Clinical Knowledge System</a> carries the methodological layer they presuppose — the measures, the bias taxonomy, the cohort machinery, the identification logic — with each module naming its FDA-lesson links.</p>

<p class="meta-row"><span>Reviewed 2026-12-17</span><span>Library: research_paper_writing/10_FDA_REGULATORY/</span></p>
</main>
<footer class="site-foot wrap"><p>FDA Academy · AI Research Universe · educational; not regulatory advice</p></footer>
</body>
</html>'''
open("website/pages/fda.html", "w", encoding="utf-8").write(html)
print("fda page written with", len(lessons), "lesson links in", len(BLOCKS), "blocks")
