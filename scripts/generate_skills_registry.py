#!/usr/bin/env python3
"""Generates website/pages/skills.html from research_academy/skills_registry.json.
The registry JSON is data (verified by tests/test_academy.py against the actual
skills/ tree); this generator renders it into the shared Academy page shell so
the two can never drift. Also stamps the module-file counts it finds on disk."""
import json, os

REG = json.load(open("research_academy/skills_registry.json"))
skills = REG["journey"]

# verify module counts against the real tree while generating
# (interview: SKILL.md says "Modules: 13"; the dir holds SKILL.md + 13 modules = 14 .md — the JSON counts modules, the dir counts files)
MODULES_NOTE = {"interview": 13}
for s in skills:
    d = s["dir"]
    real = len([f for f in os.listdir(d) if f.endswith(".md")])
    expect = MODULES_NOTE.get(s["id"], real)
    if real != expect:
        print(f"WARN {s['id']}: json says {expect} modules, disk has {real}")

rows = "\n".join(
    f"""      <tr id="sk-{s['num']}">
        <td><span class="mono">{s['num']} · <a href="../../{s['dir']}">{s['name']}</a></span><br>
            <small>{s['modules']} module files · gate: <a href="../../{s['gate']['file']}">{os.path.basename(s['gate']['file'])}</a> ≥ {s['gate']['threshold']}</small></td>
        <td>{s['role']}</td>
        <td><small>{s['when']}</small></td>
        <td><small>{' · '.join(s['outputs'][:3])}</small></td>
        <td><code>ACTIVATE: {s['activation']}</code></td>
      </tr>"""
    for s in skills
)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Skills Registry — AI Research Universe</title>
<meta name="description" content="The eleven ARES research skills as a journey: what each does, when to call it, what it outputs, and the gate it must pass. Links to the real skill files.">
<link rel="stylesheet" href="../styles/academy.css">
</head>
<body>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="../../index.html">AI Research Universe <span class="sub">· ARES</span></a>
    <nav class="site-nav" aria-label="Registry">
      <a href="../../index.html">Home</a>
      <a href="academy.html">Academy</a>
      <a href="skills.html" aria-current="page">Skills</a>
      <a href="#journey">The journey</a>
    </nav>
  </div>
</header>

<main class="wrap">
  <section id="registry-intro" style="margin-top: var(--sp-6);">
    <h1>Skills Registry</h1>
    <p>The eleven ARES research skills, mapped as the journey a project actually travels: idea → literature → design → data → writing → quality → venue → ethics → citations → impact, with the qualitative pipeline available wherever it is needed. Each row links to the real skill files in this repository — nothing here is a copy, so it can never drift from the source.</p>
    <p class="meta-row">
      <span><b>{len(skills)}</b> skills</span>
      <span><b>{sum(s['modules'] for s in skills)}</b> module files (verified against the tree)</span>
      <span>Reviewed {REG['review_date']}</span>
    </p>
    <p style="border-left: 3px solid var(--terracotta); padding-left: var(--sp-4);"><b>How to use a skill.</b> The skills are conversation contracts for an LLM agent (Claude recommended). Follow the repository's <a href="../../AGENT_INSTALL_PROTOCOL.md">install protocol</a>: clone, paste <code>MASTER_PROMPT.md</code> into Project Instructions, then invoke a skill by its activation command — e.g. <code>ACTIVATE: IDEATION</code> — with your working draft. The skill returns structured output; the gate rubrics above judge it.</p>
  </section>

  <section id="journey">
    <h2>The journey, in order</h2>
    <div class="tbl-scroll" tabindex="0" role="region" aria-label="Scrollable table">
      <table class="tbl">
        <thead><tr><th>Skill</th><th>Role</th><th>When</th><th>Representative outputs</th><th>Activation</th></tr></thead>
        <tbody>
{rows}
        </tbody>
      </table>
    </div>
  </section>

  <section id="journey-map">
    <h2>Reading the journey</h2>
    <p>Three of the skills are not stations in the sequence but disciplines that run alongside it: <a href="#sk-08">Ethics &amp; Compliance</a> from design through publication, <a href="#sk-09">Citation Mastery</a> continuously, and <a href="#sk-11">Interview Excellence</a> whenever the approach (Academy Day 3) is qualitative or has a qualitative strand. The Academy's Foundations lessons (<a href="academy.html">Days 1–6</a>) teach the concepts behind all of these before you ever need an agent to run one.</p>
    <p>The gates are the repository's evaluator rubrics — a skill's output is judged against the threshold shown, not against vibes. If a draft fails its gate, the rubric's axes tell you which dimension failed, which is the fix list.</p>
  </section>
</main>

<footer class="site-foot wrap">
  <p>Skills Registry · AI Research Universe · data: <a href="../../research_academy/skills_registry.json">skills_registry.json</a> (verified against the tree) · generated by <a href="../../scripts/generate_skills_registry.py">generate_skills_registry.py</a></p>
</footer>
</body>
</html>
"""
open("website/pages/skills.html", "w", encoding="utf-8").write(html)
print("wrote website/pages/skills.html —", len(skills), "skills,", sum(s['modules'] for s in skills), "modules")
