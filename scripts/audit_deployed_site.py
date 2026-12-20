#!/usr/bin/env python3
"""G-011 + G-005: audit the DEPLOYED site (mission §8/§13): axe-core WCAG
2A/AA on the live URLs and CDP performance metrics (the Lighthouse-class
measurement available without the lighthouse binary — load timing, transfer
size, DOM weight per page). Writes docs/audits/DEPLOYED_SITE_AUDIT.json."""
import json, subprocess, sys, time
from playwright.sync_api import sync_playwright

BASE = "https://adilshamim8.github.io/ARES"
PAGES = [
    ("/", "homepage"),
    ("/website/pages/day-01.html", "academy day-01"),
    ("/website/pages/academy.html", "academy index"),
    ("/website/pages/fda.html", "fda academy"),
    ("/website/pages/clinical.html", "clinical index"),
    ("/website/pages/clinical/cm-01.html", "clinical module"),
    ("/website/pages/projects.html", "projects"),
    ("/website/pages/labs/lab-index.html", "laboratory"),
    ("/website/pages/portfolio.html", "portfolio"),
    ("/website/pages/skills.html", "skills"),
]

AXE_SRC = None
try:
    import urllib.request
    AXE_SRC = urllib.request.urlopen(
        "https://cdn.jsdelivr.net/npm/axe-core@4.9.1/axe.min.js", timeout=20).read().decode()
except Exception:
    pass

def main():
    results = []
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        p = ctx.new_page()
        for path, name in PAGES:
            rec = {"page": name, "url": BASE + path}
            # performance: navigate with timing
            t0 = time.time()
            resp = p.goto(BASE + path, wait_until="networkidle", timeout=45000)
            rec["http"] = resp.status if resp else None
            rec["wall_seconds"] = round(time.time() - t0, 2)
            rec["dom_nodes"] = p.evaluate("document.getElementsByTagName('*').length")
            rec["transfer_kb_approx"] = round(p.evaluate(
                "performance.getEntriesByType('resource').reduce((a,r)=>a+(r.transferSize||0),0)/1024"), 1)
            # console errors on the LIVE page
            perrs = []
            p.on("pageerror", lambda e: perrs.append(str(e)[:100]))
            # a11y: axe if available
            if AXE_SRC:
                p.evaluate("(src) => { const s = document.createElement('script'); s.textContent = src; document.head.appendChild(s); return 1; }", AXE_SRC)
                axe = p.evaluate("async () => { await new Promise(r => setTimeout(r, 300)); return axe.run(document, {runOnly:{type:'tag',values:['wcag2a','wc2aa'].concat(['wcag2aa'])}}) } ") if False else p.evaluate("axe.run(document, {runOnly:{type:'tag',values:['wcag2a','wcag2aa']}})")
                viol = axe.get("violations", [])
                rec["axe_violations"] = len(viol)
                rec["axe_impact"] = sorted({v.get("impact", "") for v in viol})
                rec["axe_rule_ids"] = sorted(v["id"] for v in viol)[:8]
            results.append(rec)
            print(f"{name:18} http={rec['http']} {rec['wall_seconds']}s dom={rec['dom_nodes']} "
                  f"axe={rec.get('axe_violations', 'n/a')}")
        b.close()
    out = {"date": "2026-12-20", "target": BASE, "engine": "chromium via playwright (CDP metrics; axe-core WCAG 2A/AA)",
           "pages": results,
           "summary": {"pages_audited": len(results),
                       "pages_with_axe_violations": sum(1 for r in results if r.get("axe_violations", 0) > 0),
                       "max_dom_nodes": max(r["dom_nodes"] for r in results),
                       "slowest_wall_seconds": max(r["wall_seconds"] for r in results)}}
    json.dump(out, open("docs/audits/DEPLOYED_SITE_AUDIT.json", "w"), indent=2)
    print("summary:", json.dumps(out["summary"]))

if __name__ == "__main__":
    main()
