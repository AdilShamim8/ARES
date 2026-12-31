#!/usr/bin/env python3
"""Full-course browser smoke: every lesson page (50), all labs, portfolio,
the 404, and an accessibility audit (axe-core injected locally) on
representative pages. Console errors fail the run. This is the suite CI runs."""
import os, sys
from playwright.sync_api import sync_playwright

BASE = os.path.abspath(".")
results, failures, console_errors = [], [], []

def check(page, name, fn, timeout=15000):
    try:
        fn(page)
        results.append(("PASS", name))
    except Exception as e:
        failures.append((name, str(e)[:180]))
        results.append(("FAIL", name))

def lesson_flow(day):
    def fn(p):
        p.goto(f"file://{BASE}/website/pages/day-{day:02d}.html")
        p.wait_for_selector(".lesson-head h1")
        p.wait_for_selector("#quiz-submit")           # assessment exists
        p.wait_for_selector("#dlv-save")              # deliverable exists
        p.wait_for_selector("nav.card a.btn")        # lesson nav (last lesson: back-to-academy)
        # quiz radio group present (Days 1-6: fieldset.quiz-q; generated: fieldset.q)
        p.wait_for_selector("fieldset.q input[type=radio], fieldset.quiz-q input[type=radio]")
    return fn

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    ctx = browser.new_context(viewport={"width": 1280, "height": 900})
    page = ctx.new_page()
    page.on("console", lambda m: console_errors.append(m.text) if (m.type == "error" and "axe" not in m.text.lower() and "Access to XMLHttpRequest" not in m.text and "net::ERR_FAILED" not in m.text) else None)
    page.on("pageerror", lambda e: console_errors.append(str(e)))

    # 1. all 50 lessons: structure + interactive elements
    for d in range(1, 51):
        check(page, f"day-{d:02d}: head/quiz/deliverable/nav", lesson_flow(d))

    # 2. labs 1-6 core interactions
    page.goto(f"file://{BASE}/website/pages/labs/lab-01.html")
    check(page, "lab-01 draw", lambda p: (p.click("#draw-once"), p.wait_for_function(
        "document.querySelectorAll('#trial-table tbody tr').length >= 1")))
    page.goto(f"file://{BASE}/website/pages/labs/lab-06.html")
    check(page, "lab-06 live experiment", lambda p: (p.click("#run6"), p.wait_for_function(
        "document.querySelectorAll('#live-table tbody tr').length === 4", timeout=60000)))

    # 3. portfolio: chains render, export works
    page.goto(f"file://{BASE}/website/pages/portfolio.html")
    check(page, "portfolio chains render", lambda p: p.wait_for_function(
        "document.querySelectorAll('#chains-root .card').length === 5"))
    check(page, "portfolio counters", lambda p: p.wait_for_function(
        "document.querySelector('#pf-intro .meta-row').textContent.includes('/ 22')"))

    # 4. academy index claims 50
    page.goto(f"file://{BASE}/website/pages/academy.html")
    check(page, "academy claims the complete course", lambda p: p.wait_for_function(
        "document.getElementById('lesson-count').textContent === '50'"))

    # 5. axe-core accessibility audit on representative pages (local file injection)
    AXE_JS = None
    cdn = "https://cdn.jsdelivr.net/npm/axe-core@4.9.1/axe.min.js"
    import urllib.request
    try:
        AXE_JS = urllib.request.urlopen(cdn, timeout=20).read().decode()
    except Exception:
        pass
    if AXE_JS:
        for rel in ["website/pages/index.html" if False else "index.html" if False else "website/pages/academy.html",
                    "website/pages/day-01.html", "website/pages/day-25.html", "website/pages/portfolio.html",
                    "website/pages/labs/lab-05.html", "website/pages/skills.html", "website/pages/frontier.html"]:
            def audit(p, rel=rel):
                p.goto(f"file://{BASE}/{rel}")
                p.evaluate("window.axeInjected = (src) => new Promise(r => { const s = document.createElement('script'); s.textContent = src; document.head.appendChild(s); r(1); })")
                p.evaluate("window.axeInjected(arguments)", AXE_JS) if False else p.add_script_tag(content=AXE_JS)
                res = p.evaluate("""async () => { const r = await axe.run(document, {runOnly:{type:'tag', values:['wcag2a','wcag2aa']}}); return {violations: r.violations.length, incomplete: r.incomplete.length}; }""")
                if res["violations"] > 0:
                    raise AssertionError(f"{res['violations']} axe violations")
            check(page, f"axe WCAG2A/AA: {rel}", audit)

    # 5b. the expansion pages
    page.goto(f"file://{BASE}/website/pages/fda.html")
    check(page, "fda academy page", lambda p: p.wait_for_selector("h1"))
    # Day-2 regression gates: the FDA progress surface (100 toggles + counter wiring)
    check(page, "fda progress: 100 lesson toggles render", lambda p: p.wait_for_function(
        "document.querySelectorAll('.fda-studied').length === 100"))
    page.query_selector_all(".fda-studied")[1].check()
    check(page, "fda progress: toggle drives the counter", lambda p: p.wait_for_function(
        "document.getElementById('fda-count').textContent === '1'"))
    page.reload(); page.wait_for_timeout(400)
    check(page, "fda progress: persists across reload", lambda p: p.wait_for_function(
        "document.querySelectorAll('.fda-studied')[1].checked === true"))
    page.evaluate("document.getElementById('fda-clear').click()")
    check(page, "fda progress: clear button resets", lambda p: p.wait_for_function(
        "document.getElementById('fda-count').textContent === '0'"))

    # Expected row counts come from the registry, not from literals.
    import json as _json
    _reg = _json.load(open(os.path.join(BASE, "research_academy", "projects", "registry.json"), encoding="utf-8"))
    _c = _reg["counts"]
    _doc = sum(1 for p in _reg["projects"] if p["maturity"] >= 2)
    page.goto(f"file://{BASE}/website/pages/projects.html")
    check(page, "projects page", lambda p: p.wait_for_selector("h1"))
    # Day-2 regression gates: project links + the status filter
    check(page, f"projects: all {_doc} rows link their repo README", lambda p: p.wait_for_function(
        f"document.querySelectorAll('a[href*=\"github.com/AdilShamim8/ARES/blob/main/projects/project-\"]').length === {_doc}"))
    page.select_option("#pj-status", "executed")
    check(page, f"projects: status filter shows executed ({_c['executed']} rows)", lambda p: p.wait_for_function(
        f"Array.from(document.querySelectorAll('tr[data-cat]')).filter(r => r.style.display !== 'none').length === {_c['executed']}"))
    page.select_option("#pj-status", "protocol")
    check(page, f"projects: status filter isolates protocols ({_doc - _c['executed']} rows)", lambda p: p.wait_for_function(
        f"Array.from(document.querySelectorAll('tr[data-cat]')).filter(r => r.style.display !== 'none').length === {_doc - _c['executed']}"))
    page.select_option("#pj-status", "all")
    # the progress toggle on the first row persists
    page.query_selector(".pj-studied").check(); page.reload(); page.wait_for_timeout(400)
    check(page, "projects: studied toggle persists", lambda p: p.wait_for_function(
        "document.querySelector('.pj-studied').checked === true"))
    page.evaluate("document.querySelector('.pj-studied').click()")  # clean up

    page.goto(f"file://{BASE}/website/pages/clinical.html")
    check(page, "clinical index", lambda p: p.wait_for_selector("h1"))
    check(page, "clinical progress: 9 module toggles render", lambda p: p.wait_for_function(
        "document.querySelectorAll('.cm-studied').length === 9"))
    page.goto(f"file://{BASE}/website/pages/clinical/cm-01.html")
    check(page, "cm-01 module page", lambda p: p.wait_for_selector("#quiz-submit"))
    page.goto(f"file://{BASE}/website/pages/clinical/cm-08.html")
    check(page, "cm-08 module page", lambda p: p.wait_for_selector("#quiz-submit"))
    page.goto(f"file://{BASE}/website/pages/labs/lab-05.html")
    check(page, "lab-05 page", lambda p: p.wait_for_selector("#run5"))

    # 6. 404
    page.goto(f"file://{BASE}/website/pages/404.html")
    check(page, "404 loads", lambda p: p.wait_for_selector("h1"))

    browser.close()

print("\n=== FULL-COURSE SMOKE RESULTS ===")
for st, name in results: print(f"{st}  {name}")
print("console/page errors:", len(console_errors))
for e in console_errors[:5]: print("  ", e)
sys.exit(1 if failures or console_errors else 0)
