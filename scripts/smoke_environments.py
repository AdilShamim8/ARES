#!/usr/bin/env python3
"""Browser smoke test for the environments built after the first release:
skills registry, labs 1-4 (interactive flows + verified numbers), frontier
explorer, theme toggle, 404. Screenshots to docs/tests/screenshots/."""
from playwright.sync_api import sync_playwright
import os, sys

BASE = os.path.abspath(".")
results, failures, errors = [], [], []

def check(page, name, fn):
    try:
        fn(page); results.append(("PASS", name))
    except Exception as e:
        failures.append((name, str(e)[:200])); results.append(("FAIL", name + " :: " + str(e)[:150]))

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    ctx = browser.new_context(viewport={"width": 1280, "height": 900})
    page = ctx.new_page()
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))

    # skills registry
    page.goto("file://" + os.path.join(BASE, "website/pages/skills.html"))
    check(page, "skills: 11 rows + gates", lambda p: p.wait_for_function(
        "document.querySelectorAll('#journey tbody tr').length === 11"))

    # lab 01: run 200 studies
    page.goto("file://" + os.path.join(BASE, "website/pages/labs/lab-01.html"))
    check(page, "lab-01 draw one study", lambda p: (
        p.click("#draw-once"),
        p.wait_for_function("document.querySelectorAll('#trial-table tbody tr').length >= 1")))
    check(page, "lab-01 200-study histogram + stats", lambda p: (
        p.click("#draw-200"),
        p.wait_for_function("document.getElementById('cs-sig').textContent.includes('/ 200')"),
        p.wait_for_function("document.querySelectorAll('#cloud-svg rect').length >= 20")))

    # lab 02: peek + verdict
    page.goto("file://" + os.path.join(BASE, "website/pages/labs/lab-02.html"))
    check(page, "lab-02 verdict 1000-run comparison", lambda p: (
        p.click("#verdict-run"),
        p.wait_for_function("document.getElementById('v-peek').textContent.includes('/ 1000')", timeout=60000),
        p.wait_for_function("parseFloat(document.getElementById('v-peekr').textContent) > 10")))

    # lab 03: power curve
    page.goto("file://" + os.path.join(BASE, "website/pages/labs/lab-03.html"))
    check(page, "lab-03 power curve table fills", lambda p: (
        p.click("#curve-run"),
        p.wait_for_function("document.querySelectorAll('#power-table tbody tr').length === 10", timeout=120000)))
    check(page, "lab-03 planner n for 80%", lambda p: (
        p.click("#plan-run"),
        p.wait_for_function("document.getElementById('plan-table').textContent.length > 0", timeout=120000)))

    # lab 04: ghost + simpson
    page.goto("file://" + os.path.join(BASE, "website/pages/labs/lab-04.html"))
    check(page, "lab-04 ghost effect dies on adjustment", lambda p: (
        p.click("#ghost-run"),
        p.wait_for_function("parseFloat(document.getElementById('ghost-badj').textContent) < 0.2"),
        p.wait_for_function("parseFloat(document.getElementById('ghost-b').textContent) > 0.3")))
    check(page, "lab-04 simpson tables", lambda p: (
        p.click("#simp-run"),
        p.wait_for_function("document.querySelectorAll('#simp-strat tbody tr').length === 2")))

    # frontier: explorer + map
    page.goto("file://" + os.path.join(BASE, "website/pages/frontier.html"))
    check(page, "frontier counts 19/19", lambda p: p.wait_for_function(
        "document.getElementById('node-count').textContent === '19' && document.getElementById('edge-count').textContent === '19'"))
    check(page, "frontier neighborhood for contribution", lambda p: p.wait_for_function(
        "document.querySelectorAll('#nd-edges tbody tr').length >= 3"))
    check(page, "frontier map drawn + clickable", lambda p: (
        p.wait_for_function("document.querySelectorAll('#graph-svg [data-node]').length === 19"),
        p.click("#graph-svg [data-node='ethics']"),
        p.wait_for_function("document.getElementById('nd-label').textContent.includes('ethics') || document.getElementById('nd-label').textContent.toLowerCase().includes('ethics')")))

    # theme toggle cycles
    page.goto("file://" + os.path.join(BASE, "website/pages/academy.html"))
    check(page, "theme toggle cycles auto->light->dark", lambda p: (
        p.click("#theme-toggle"),
        p.wait_for_function("document.documentElement.getAttribute('data-theme') === 'light'"),
        p.click("#theme-toggle"),
        p.wait_for_function("document.documentElement.getAttribute('data-theme') === 'dark'"),
        p.click("#theme-toggle"),
        p.wait_for_function("document.documentElement.getAttribute('data-theme') === 'auto'")))

    # 404
    page.goto("file://" + os.path.join(BASE, "website/pages/404.html"))
    check(page, "404 page loads with links", lambda p: p.wait_for_selector("a[href='academy.html']"))

    # screenshots
    for name, rel in [("skills", "website/pages/skills.html"), ("lab-index", "website/pages/labs/lab-index.html"),
                      ("lab-01", "website/pages/labs/lab-01.html"), ("lab-04", "website/pages/labs/lab-04.html"),
                      ("frontier", "website/pages/frontier.html")]:
        page.goto("file://" + os.path.join(BASE, rel))
        page.screenshot(path=f"docs/tests/screenshots/{name}.png", full_page=True)
        print("shot", name)
    browser.close()

print("\n=== EXTENDED SMOKE RESULTS ===")
for st, name in results: print(f"{st}  {name}")
print("console/page errors:", len(errors))
for e in errors[:5]: print("  ", e)
sys.exit(1 if failures or errors else 0)
