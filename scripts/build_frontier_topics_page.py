#!/usr/bin/env python3
"""Renders the frontier topics layer as a site page (website/pages/
frontier-topics.html) linked from the frontier index."""
import json

def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

TOPICS = json.load(open("research_academy/frontier/topics.json"))["topics"]

cards = ""
for t in TOPICS:
    oqs = "".join(f'<li><b>{esc(o["q"])}</b> <span class="oq-status">— {esc(o["status"])}</span></li>' for o in t["open_questions"])
    dirs = "".join(f"<li>{esc(d)}</li>" for d in t["directions"])
    repo = t["repository"]
    cards += f'''
  <section aria-labelledby="{t["id"]}">
    <h2 id="{t["id"]}">{esc(t["title"])}</h2>
    <p><b>Definition.</b> {esc(t["definition"])}</p>
    <p><b>Why it matters.</b> {esc(t["importance"])}</p>
    <p class="meta-row"><span><b>Prerequisites:</b> {esc(", ".join(t["prerequisites"]))}</span></p>
    <div class="cols">
      <div><h3>Current directions</h3><ul>{dirs}</ul></div>
      <div><h3>Open questions — status stated honestly</h3><ul class="oq">{oqs}</ul></div>
    </div>
    <p class="meta-row"><span><b>Build it here:</b> {esc(repo["build"])}</span><span><b>Read:</b> {esc(repo["read"])}</span></p>
    <p style="font-size:.85rem;color:var(--ink-soft, #55503f);">{esc(t["source_basis"])}</p>
  </section>'''

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Frontier Research Topics — AI Research Universe</title>
<meta name="description" content="The AI-research topic layer: seven frontier topics — attention and transformers, evaluation, causal ML, calibration, agents, interpretability, alignment — with definitions, prerequisites, current directions, and open questions whose unresolved status is stated honestly.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 height=%2732%27 rx=%276%27 fill=%27%231B4332%27/%3E%3Ctext x=%2716%27 y=%2722%27 font-size=%2717%27 font-family=%27Georgia,serif%27 font-weight=%27bold%27 text-anchor=%27middle%27 fill=%27%23FAF7F0%27%3E%CE%91%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="../styles/academy.css">
<script src="../components/theme.js" defer></script>
<style>
  .cols {{ display: grid; grid-template-columns: 1fr 1fr; gap: var(--sp-4, 1rem); }}
  .oq-status {{ color: var(--ink-soft, #55503f); font-style: italic; }}
  section {{ border-top: 1px solid var(--line, #c9c0a5); padding-top: var(--sp-4, 1rem); margin-top: var(--sp-4, 1rem); }}
  @media (max-width: 640px) {{ .cols {{ grid-template-columns: 1fr; }} }}
</style>
</head>
<body>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="../../index.html">AI Research Universe <span class="sub">· ARES</span></a>
    <nav class="site-nav" aria-label="Frontier">
      <a href="academy.html">Academy</a>
      <a href="clinical.html">Clinical</a>
      <a href="frontier.html">Graph</a>
      <a href="frontier-topics.html" aria-current="page">Topics</a>
    </nav><button class="btn" id="theme-toggle" aria-label="Cycle color theme (auto, light, dark)">Theme</button>
  </div>
</header>
<main class="wrap">
<p class="breadcrumb"><a href="frontier.html">Frontier</a> › Research topics</p>

<h1>Frontier Research Topics</h1>
<p>Seven AI-research topics as a knowledge layer — distinct from the <a href="frontier.html">repository-artifact graph</a> (which maps what exists here). Each topic carries a definition, why it matters, prerequisites, current directions, and open questions whose <b>unresolved status is stated as unresolved</b>: where the field has no established answer, this page says so rather than manufacturing one. Where the repository teaches or practices a topic, the project or lesson that does it is named.</p>
<p class="meta-row"><span>7 topics · 12 open questions, all labeled</span><span>Reviewed 2026-12-20</span><span>Source basis stated per topic (registry books at metadata level only)</span></p>
{cards}
</main>
<footer class="site-foot wrap"><p>Frontier topics · AI Research Universe · open questions stay open, honestly</p></footer>
</body>
</html>'''
open("website/pages/frontier-topics.html", "w", encoding="utf-8").write(html)
print("frontier-topics page written:", len(TOPICS), "topics")
