#!/usr/bin/env python3
"""Repo-wide link checker: every relative link in every .md and every href/src
in every academy page must resolve to an existing file. Exits nonzero on failure."""
import os, re, sys, glob

def md_links():
    checked = broken = 0
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d != ".git"]
        for fn in files:
            if not fn.endswith(".md"):
                continue
            p = os.path.join(root, fn)
            t = open(p, encoding="utf-8", errors="ignore").read()
            for m in re.finditer(r'\]\(([^)#\s]+?)\)', t):
                target = m.group(1).strip()
                checked += 1
                if target.startswith(("http", "mailto")) or not target:
                    continue
                if target.startswith("<"):
                    continue
                full = os.path.normpath(os.path.join(os.path.dirname(p), target))
                if not os.path.exists(full):
                    broken += 1
                    print(f"BROKEN {p} -> {target}")
    return checked, broken

def html_links():
    checked = broken = 0
    for f in ["index.html"] + glob.glob("website/pages/*.html"):
        t = open(f, encoding="utf-8").read()
        base = os.path.dirname(f)
        for m in re.finditer(r'(?:href|src)="([^"#?]+)"', t):
            target = m.group(1)
            if target.startswith(("http", "mailto", "data:")) or target == "":
                continue
            checked += 1
            full = os.path.normpath(os.path.join(base, target))
            if not os.path.exists(full):
                broken += 1
                print(f"BROKEN {f} -> {target}")
    return checked, broken

c1, b1 = md_links()
c2, b2 = html_links()
print(f"markdown links checked: {c1}, broken: {b1}")
print(f"html links checked:     {c2}, broken: {b2}")
sys.exit(1 if (b1 or b2) else 0)
