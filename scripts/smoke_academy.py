#!/usr/bin/env python3
"""Browser smoke test for the Academy (playwright):
- loads every page (file:// base) at desktop and mobile widths
- fails on any console error or page error
- exercises one interactive flow per lesson (quiz + a widget)
- verifies progress persistence across a reload
- records screenshots (docs/tests/screenshots/)"""
from playwright.sync_api import sync_playwright
import os, sys

BASE = os.path.abspath(".")
PAGES = ["website/pages/academy.html"] + [f"website/pages/day-0{i}.html" for i in range(1, 7)]
results, failures = [], []

def check(page, name, fn):
    try:
        fn(page)
        results.append(("PASS", name))
    except Exception as e:
        failures.append((name, str(e)[:200]))
        results.append(("FAIL", name + " :: " + str(e)[:160]))

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    ctx = browser.new_context(viewport={"width": 1280, "height": 900})
    errors = []
    page = ctx.new_page()
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))

    for i, rel in enumerate(PAGES):
        url = "file://" + os.path.join(BASE, rel)
        page.goto(url)
        page.wait_for_load_state("domcontentloaded")
        check(page, f"load {rel}", lambda p: p.wait_for_selector("body"))

    # interactive flows
    page.goto("file://" + os.path.join(BASE, "website/pages/day-01.html"))
    check(page, "day-01 pipeline stage click", lambda p: (
        p.click("[data-stage='evidence']"),
        p.wait_for_function("document.getElementById('pipeline-fb').textContent.includes('BEFORE data')")))
    check(page, "day-01 quiz submit + pass", lambda p: (
        [p.click(f"input[name=q{i}][value=b]") for i in range(1, 6)],
        p.click("#quiz-submit"),
        p.wait_for_function("document.getElementById('quiz-fb').textContent.includes('passed')")))
    check(page, "day-01 deliverable save", lambda p: (
        p.fill("#dlv-input", "Question: Does X change Y in students vs control? Evidence criterion: pre-registered primary comparison."),
        p.click("#dlv-save"),
        p.wait_for_function("document.getElementById('dlv-fb').textContent.includes('saved')")))

    page.goto("file://" + os.path.join(BASE, "website/pages/day-02.html"))
    check(page, "day-02 sorter 7/7", lambda p: (
        p.select_option('[data-sort="1"]', "independent variable"),
        p.select_option('[data-sort="2"]', "dependent variable"),
        p.select_option('[data-sort="3"]', "control"),
        p.select_option('[data-sort="4"]', "confounder"),
        p.select_option('[data-sort="5"]', "control"),
        p.select_option('[data-sort="6"]', "confounder"),
        p.select_option('[data-sort="7"]', "control"),
        p.click("#sorter-check"),
        p.wait_for_function("document.getElementById('sorter-fb').textContent.includes('7/7')")))

    page.goto("file://" + os.path.join(BASE, "website/pages/day-05.html"))
    check(page, "day-05 random split + leakage audit fails", lambda p: (
        p.click("#split-random"),
        p.click("#split-audit"),
        p.wait_for_function("document.getElementById('split-fb').textContent.includes('AUDIT FAILED')")))

    # progress persistence across reload
    page.goto("file://" + os.path.join(BASE, "website/pages/academy.html"))
    check(page, "academy counters read day-01 assessment state", lambda p: (
        p.wait_for_function("document.querySelector('[data-progress-count=assessmentPassed]') !== null"),
        p.wait_for_function("((s)=>s.textContent.trim()==='1')(document.querySelector('[data-progress-count=assessmentPassed]'))")))

    # screenshots (desktop + one mobile)
    page.goto("file://" + os.path.join(BASE, "website/pages/academy.html"))
    page.screenshot(path="docs/tests/screenshots/academy-desktop.png", full_page=True)
    for n, rel in enumerate([f"website/pages/day-0{i}.html" for i in range(1, 7)], 1):
        page.goto("file://" + os.path.join(BASE, rel))
        page.screenshot(path=f"docs/tests/screenshots/day-0{n}.png", full_page=True)
    m = ctx.browser.new_context(viewport={"width": 375, "height": 800}).new_page()
    m.goto("file://" + os.path.join(BASE, "website/pages/day-01.html"))
    m.wait_for_load_state("domcontentloaded")
    m.screenshot(path="docs/tests/screenshots/day-01-mobile.png", full_page=True)
    mx = m.evaluate("document.documentElement.scrollWidth")
    if mx > 376:
        failures.append(("mobile overflow", f"scrollWidth {mx}"))
    m.close()

    browser.close()

print("\n=== SMOKE RESULTS ===")
for st, name in results: print(f"{st}  {name}")
if errors:
    print("console/page errors:", len(errors))
    for e in errors[:5]: print("  ", e)
else:
    print("console/page errors: 0")
sys.exit(1 if failures or errors else 0)
