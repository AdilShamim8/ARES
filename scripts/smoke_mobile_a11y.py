#!/usr/bin/env python3
"""Mobile + accessibility sweep over EVERY site page.

The full-course smoke suite audits seven representative pages at desktop
width. This sweep closes the gap the year-end mission identified (H-01):
nothing checked the other 69 pages, and nothing checked any page at phone
width. For each page (index + everything under website/pages/):

  * horizontal overflow at a 375 x 812 viewport — scrollWidth must not
    exceed the viewport; the first offending element is recorded;
  * axe-core WCAG 2A/AA violations at the same viewport (axe injected
    locally from a pinned CDN copy when reachable; otherwise skipped and
    reported as such — never silently passed).

Results are written to docs/tests/MOBILE_A11Y_SWEEP.json. Exit 1 on any
overflow or violation.

Usage: python3 scripts/smoke_mobile_a11y.py [--only-overflow]
"""
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
BASE = str(ROOT)
OUT = ROOT / "docs" / "tests" / "MOBILE_A11Y_SWEEP.json"
VIEWPORT = {"width": 375, "height": 812}
CDN = "https://cdn.jsdelivr.net/npm/axe-core@4.9.1/axe.min.js"


def pages():
    found = [ROOT / "index.html"]
    found += sorted((ROOT / "website" / "pages").rglob("*.html"))
    return [str(p.relative_to(ROOT)) for p in found]


def main():
    only_overflow = "--only-overflow" in sys.argv
    axe_js = None
    try:
        axe_js = urllib.request.urlopen(CDN, timeout=20).read().decode()
    except Exception:
        pass
    report = {"viewport": VIEWPORT, "axe_source": CDN if axe_js else None,
              "axe_available": bool(axe_js), "recorded": time.strftime("%Y-%m-%d"),
              "pages": {}, "overflow_failures": [], "axe_failures": []}
    fails = 0
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(viewport=VIEWPORT, device_scale_factor=2, is_mobile=True, has_touch=True)
        page = ctx.new_page()
        for rel in pages():
            page.goto(f"file://{BASE}/{rel}")
            page.wait_for_load_state("load")
            ov = page.evaluate("""() => {
                const w = window.innerWidth, sw = document.documentElement.scrollWidth;
                let offender = null;
                if (sw > w + 1) {
                    for (const el of document.querySelectorAll('body *')) {
                        const r = el.getBoundingClientRect();
                        if (r.right > w + 1 && r.width > 0) { offender = (el.tagName + (el.className ? '.' + String(el.className).split(' ')[0] : '') + ' right=' + Math.round(r.right)); break; }
                    }
                }
                return {scrollWidth: sw, innerWidth: w, overflowPx: Math.max(0, sw - w), offender};
            }""")
            entry = {"overflow_px": ov["overflowPx"], "offender": ov["offender"]}
            if ov["overflowPx"] > 0:
                report["overflow_failures"].append({"page": rel, **entry}); fails += 1
            if axe_js and not only_overflow:
                page.add_script_tag(content=axe_js)
                res = page.evaluate("async () => { const r = await axe.run(document, {runOnly:{type:'tag', values:['wcag2a','wcag2aa']}}); return r.violations.map(v => ({id: v.id, impact: v.impact, nodes: v.nodes.length, help: v.help})); }")
                entry["axe_violations"] = res
                if res:
                    report["axe_failures"].append({"page": rel, "violations": res}); fails += len(res)
            report["pages"][rel] = entry
            status = "OK " if (entry["overflow_px"] == 0 and not entry.get("axe_violations")) else "FAIL"
            print(f"{status} {rel}" + (f"  overflow {entry['overflow_px']}px ({entry['offender']})" if entry["overflow_px"] else "")
                  + (f"  axe: {[v['id'] for v in entry['axe_violations']]}" if entry.get("axe_violations") else ""))
        browser.close()
    report["summary"] = {"pages": len(report["pages"]), "overflow_failures": len(report["overflow_failures"]),
                         "axe_failures": len(report["axe_failures"]), "axe_pages_audited": (len(report["pages"]) if (axe_js and not only_overflow) else 0)}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report["summary"]))
    if not axe_js and not only_overflow:
        print("NOTE: axe-core could not be fetched; accessibility not audited in this run (recorded as such)")
    if fails:
        print(f"mobile/a11y sweep: {fails} failure(s)")
        sys.exit(1)
    print("mobile/a11y sweep PASS: no horizontal overflow at 375px on any page")


if __name__ == "__main__":
    main()
