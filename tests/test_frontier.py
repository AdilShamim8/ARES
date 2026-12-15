#!/usr/bin/env python3
"""Frontier graph validation: referential integrity + structure.
- every node's target file exists on disk
- every edge endpoint is a defined node
- every relation label is non-empty
- node kinds are from the known set
- the graph is weakly connected (one continent, not islands)
Exits nonzero on failure."""
import json, os, sys
from collections import defaultdict

G = json.load(open("research_academy/frontier/graph.json"))
nodes = {n["id"]: n for n in G["nodes"]}
errors = []
KINDS = {"concept", "skill", "lab", "evaluator", "library"}

for n in G["nodes"]:
    if n["kind"] not in KINDS:
        errors.append(f"node {n['id']}: unknown kind {n['kind']}")
    if not os.path.exists(n["target"]):
        errors.append(f"node {n['id']}: target missing on disk: {n['target']}")
    if not n.get("note"):
        errors.append(f"node {n['id']}: missing teaching note")

adj = defaultdict(set)
for e in G["edges"]:
    if e["from"] not in nodes: errors.append(f"edge from unknown node {e['from']}")
    if e["to"] not in nodes: errors.append(f"edge to unknown node {e['to']}")
    if not e.get("relation"): errors.append("edge with empty relation")
    if not e.get("note"): errors.append(f"edge {e['from']}->{e['to']}: missing note")
    adj[e["from"]].add(e["to"]); adj[e["to"]].add(e["from"])

# weak connectivity
if nodes:
    seen = set(); stack = [next(iter(nodes))]
    while stack:
        cur = stack.pop()
        if cur in seen: continue
        seen.add(cur)
        stack.extend(adj[cur] - seen)
    unreachable = set(nodes) - seen
    if unreachable:
        errors.append(f"graph not connected; unreachable nodes: {sorted(unreachable)}")


# inline copy in the page must equal graph.json (generator keeps them in sync)
import re, json as _json
page = open("website/pages/frontier.html", encoding="utf-8").read()
m = re.search(r'var GRAPH = (\{.*?\});\n', page, re.S)
if not m:
    errors.append("frontier.html: inline GRAPH object not found (run scripts/generate_frontier_page.py)")
else:
    inline = _json.loads(m.group(1))
    if inline != G:
        errors.append("frontier.html: inline graph differs from graph.json (run scripts/generate_frontier_page.py)")

print(f"frontier: {len(G['nodes'])} nodes, {len(G['edges'])} edges")
if errors:
    print("FAILURES:")
    for e in errors: print("  -", e)
    sys.exit(1)
print("frontier graph PASS (all targets exist, all edges valid, connected)")
