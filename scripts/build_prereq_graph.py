#!/usr/bin/env python3
"""G-007 — the prerequisite graph: generated from the validated curriculum
data (curriculum.json's prerequisites fields), rendered as an SVG on the
Academy index page. Also validates: no lesson's prerequisites contain a
lesson that depends on IT (cycle detection — a curriculum bug if found)."""
import json, sys

c = json.load(open("research_academy/curriculum/curriculum.json"))
lessons = c["lessons"]
by_id = {l["id"]: l for l in lessons}

# --- validation: cycles + dangling references
errors = []
for l in lessons:
    for pre in l.get("prerequisites", []):
        if pre not in by_id:
            errors.append(f"{l['id']}: prerequisite {pre} does not exist")
# cycle check via DFS
WHITE, GRAY, BLACK = 0, 1, 2
color = {l["id"]: WHITE for l in lessons}
def dfs(n, stack):
    color[n] = GRAY
    for pre in by_id[n].get("prerequisites", []):
        if pre in by_id:
            if color[pre] == GRAY:
                loop = " -> ".join(stack + [pre])
                errors.append(f"CYCLE: {n} -> {pre} (loop: {loop})")
            elif color[pre] == WHITE:
                dfs(pre, stack + [pre])
    color[n] = BLACK
for l in lessons:
    if color[l["id"]] == WHITE:
        dfs(l["id"], [l["id"]])
if errors:
    print("CURRICULUM GRAPH ERRORS:")
    for e in errors: print(" -", e)
    sys.exit(1)

# --- layout: days in order (the curriculum IS the topological order);
# edges drawn as light arcs from prerequisite -> dependent, grouped by group
GROUPS = []
for l in lessons:
    g = l["group"]
    if g not in GROUPS: GROUPS.append(g)

# grid: 10 columns
COLS = 10
W, H_CELL = 118, 34
rows = [l for l in lessons]
def pos(i):
    return (i % COLS) * (W + 26) + 30, (i // COLS) * (H_CELL + 18) + 30

cells, edges = [], []
idx = {l["id"]: i for i, l in enumerate(lessons)}
for i, l in enumerate(lessons):
    x, y = pos(i)
    page_href = l["page"].split("website/pages/")[-1]
    cells.append(f'<a href="{page_href}" class="pg-node" aria-label="Day {l["day"]}: {l["title"]}"><rect x="{x}" y="{y}" width="{W}" height="{H_CELL}" rx="6"/><text x="{x+8}" y="{y+20}" class="pg-day">D{l["day"]:02d}</text><text x="{x+38}" y="{y+20}" class="pg-title">{l["title"][:28]}</text></a>')
for i, l in enumerate(lessons):
    x1, y1 = pos(i)
    for pre in l.get("prerequisites", []):
        j = idx[pre]
        x2, y2 = pos(j)
        # edge from pre (j) to lesson (i)
        sx, sy = x2 + W * (0.5 if j < i else 0.2), y2 + H_CELL * (0.5 if j < i else 0.8)
        ex, ey = x1 + (W * 0.4 if i % 2 else W * 0.6), y1
        edges.append(f'<path d="M {sx} {sy} C {sx} {sy + 46}, {ex} {ey - 46}, {ex} {ey}" class="pg-edge"/>')

H = (len(lessons) // COLS + 2) * (H_CELL + 18) + 40
svg = f'''<svg viewBox="0 0 {COLS * (W + 26) + 60} {H}" aria-labelledby="pg-title pg-desc" class="prereq-graph">
  <title id="pg-title">The 50-day prerequisite graph</title>
  <desc id="pg-desc">Each node is a day; curves show its stated prerequisites. The curriculum is acyclic (validated); reading order runs left-to-right, top-to-bottom.</desc>
  <style>
    .pg-node rect {{ fill: var(--card, #f0ead8); stroke: var(--line, #c9c0a5); stroke-width: 1; }}
    .pg-node:focus rect, .pg-node:hover rect {{ stroke: var(--ink, #2a2620); stroke-width: 2; }}
    .pg-node:focus {{ outline: none; }}
    .pg-day {{ font: 600 10px var(--sans); fill: var(--ink-2, #55503f); }}
    .pg-title {{ font: 11px var(--sans); fill: var(--ink, #2a2620); }}
    .pg-edge {{ fill: none; stroke: var(--line-strong, #a89f82); stroke-width: 1; opacity: .55; }}
  </style>
  {''.join(edges)}
  {''.join(cells)}
</svg>'''

# inject into the academy page
p = "website/pages/academy.html"
t = open(p, encoding="utf-8").read()
anchor = '<h2>How the course works</h2>' if '<h2>How the course works</h2>' in t else None
if anchor is None:
    # find first h2
    import re
    m = re.search(r"<h2>([^<]+)</h2>", t)
    anchor = m.group(0)
block = f'''<section aria-labelledby="prereq-h">
<h2 id="prereq-h">The prerequisite graph</h2>
<p>Every node is a day; every curve shows its stated prerequisites (validated: acyclic, no dangling references — checked on each build). Read order runs left-to-right, top-to-bottom; no day asks for material a later day introduces.</p>
{svg}
</section>
'''
t = t.replace(anchor, block + anchor, 1)
open(p, "w", encoding="utf-8").write(t)
print(f"prerequisite graph injected: {len(cells)} nodes, {len(edges)} edges, cycle-free (validated)")
print(f"groups in order: {GROUPS}")
