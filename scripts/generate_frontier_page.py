#!/usr/bin/env python3
"""Injects the live graph.json into website/pages/frontier.html's placeholder.
The page ships the graph inline (file:// in some browsers blocks fetch), and this
generator + the test's inline-copy check keep the inline copy identical to the JSON."""
import json

G = json.load(open("research_academy/frontier/graph.json"))
page = open("website/pages/frontier.html", encoding="utf-8").read()
needle = '{"__GRAPH_PLACEHOLDER__"}'
if needle not in page:
    # already injected: replace the existing inline object between markers
    import re
    m = re.search(r'var GRAPH = (\{.*?\});\n', page, re.S)
    if not m:
        raise SystemExit("no placeholder and no existing GRAPH object found")
    page = page[:m.start(1)] + json.dumps(G, ensure_ascii=False) + page[m.end(1):]
else:
    page = page.replace(needle, json.dumps(G, ensure_ascii=False))
open("website/pages/frontier.html", "w", encoding="utf-8").write(page)
print("injected", len(G["nodes"]), "nodes,", len(G["edges"]), "edges into frontier.html")
