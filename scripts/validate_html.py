#!/usr/bin/env python3
"""Tag-balance validator for every page in website/pages/ (and index.html).
Usage: python3 scripts/validate_html.py [files...] — exits nonzero on any error."""
import sys, glob, os
from html.parser import HTMLParser

VOID = {"br","hr","img","input","link","meta","source","wbr","col","embed","track","area","base","param"}

class V(HTMLParser):
    def __init__(self):
        super().__init__(); self.stack=[]; self.errs=[]
    def handle_starttag(self, t, a):
        if t not in VOID: self.stack.append((t, self.getpos()))
    def handle_endtag(self, t):
        if t in VOID: return
        if self.stack and self.stack[-1][0]==t: self.stack.pop()
        else: self.errs.append(f"line {self.getpos()[0]}: </{t}> mismatch (stack top: {self.stack[-1] if self.stack else None})")

def check(path):
    p = V(); p.feed(open(path, encoding="utf-8").read())
    for s in p.stack: p.errs.append(f"unclosed <{s[0]}> from line {s[1][0]}")
    return p.errs

files = sys.argv[1:] or sorted(glob.glob("website/pages/*.html") + glob.glob("website/pages/labs/*.html")) + ["index.html"]
bad = 0
for f in files:
    errs = check(f)
    if errs:
        bad += 1
        print(f"FAIL {f}")
        for e in errs[:5]: print("  ", e)
    else:
        print(f"PASS {f}")
sys.exit(1 if bad else 0)
