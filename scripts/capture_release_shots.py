#!/usr/bin/env python3
"""Release screenshots: desktop (1280x900) and mobile (375x812) for the
homepage, Academy, a lesson, each environment page, and the labs. Saved to
docs/tests/screenshots/release/."""
import os
from playwright.sync_api import sync_playwright

BASE = os.path.abspath(".")
OUT = "docs/tests/screenshots/release"
os.makedirs(OUT, exist_ok=True)

PAGES = [
    ("homepage", "index.html"),
    ("academy", "website/pages/academy.html"),
    ("day-01", "website/pages/day-01.html"),
    ("day-25", "website/pages/day-25.html"),
    ("day-50", "website/pages/day-50.html"),
    ("skills", "website/pages/skills.html"),
    ("frontier", "website/pages/frontier.html"),
    ("portfolio", "website/pages/portfolio.html"),
    ("lab-index", "website/pages/labs/lab-index.html"),
    ("lab-01", "website/pages/labs/lab-01.html"),
    ("lab-06", "website/pages/labs/lab-06.html"),
]

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for label, rel in PAGES:
        for kind, vp in [("desktop", {"width": 1280, "height": 900}), ("mobile", {"width": 375, "height": 812})]:
            ctx = browser.new_context(viewport=vp, device_scale_factor=1)
            p = ctx.new_page()
            p.goto(f"file://{BASE}/{rel}")
            p.wait_for_timeout(400)
            p.screenshot(path=f"{OUT}/{label}-{kind}.png", full_page=False)
            ctx.close()
            print(f"shot {label}-{kind}.png")
    browser.close()
print("done ->", OUT)
