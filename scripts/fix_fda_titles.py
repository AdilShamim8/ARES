#!/usr/bin/env python3
"""D2-G7b — fixes the discovered empty-title defect on the FDA page: 75 of
100 lesson links read "NNN · " with NO title (the page generator lost them);
this backfills every title from the lesson file's H1 and completes the
progress-toggle wiring for all 100 in the same pass."""
import re, os

p = "website/pages/fda.html"
t = open(p, encoding="utf-8").read()

def title_for(href):
    # href is ../../research_paper_writing/10_FDA_REGULATORY/26_fast_track.md
    rel = href.replace("../../", "")
    if not os.path.exists(rel):
        return None
    m = re.search(r"^#\s+(.+)$", open(rel, encoding="utf-8").read(), re.M)
    return m.group(1).strip() if m else None

# pass 1: the 25 already-toggled links are fine. pass 2: the 75 empty-title
# anchors — add toggle AND backfill title from the lesson's H1.
def repl(m):
    href, num = m.group(1), m.group(2)
    title = title_for(href) or f"Lesson {num}"
    return (f'<li><input type="checkbox" class="fda-studied" data-fda-lesson="fda-{num}" '
            f'aria-label="Mark lesson {num} as studied"\n'
            f'            onchange="ARESProgress.setFlag(\'fda-{num}\',\'studied\',this.checked); fdaRefresh()">\n'
            f'        <a href="{href}">{num} · {title}</a></li>')

t = re.sub(r'<li><a href="([^"]+)">(\d{3}) · \s*</a></li>', repl, t)

open(p, "w", encoding="utf-8").write(t)
n_toggle = t.count('class="fda-studied"')
n_empty = len(re.findall(r'>\d{3} · \s*<', t))
print(f"toggles: {n_toggle}/100 | empty titles remaining: {n_empty}")
