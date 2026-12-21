#!/usr/bin/env python3
"""D2-G7 — progress tracking for the FDA Academy page: loads progress.js,
adds a studied-toggle checkbox to each of the 100 lesson <li>s, a summary
counter, and an export/clear row — the same device-local pattern the
Academy uses (same localStorage key, same 'studied' flag, lesson ids
namespaced fda-001..fda-100 so the Academy's day-* ids never collide)."""
import re

p = "website/pages/fda.html"
t = open(p, encoding="utf-8").read()

# 1. load progress.js alongside theme.js
old = '<script src="../components/theme.js" defer></script>'
new = old + '\n<script src="../components/progress.js" defer></script>'
assert old in t and 'progress.js' not in t
t = t.replace(old, new, 1)

# 2. summary counter row after the meta-row
old2 = '<p class="meta-row"><span><b>100</b> lessons · <b>10</b> topic blocks</span><span>Practice blocks on every lesson</span><span>Sources verified 2026-12-11</span></p>'
new2 = old2 + '''
<p class="meta-row" id="fda-progress-row"><span>Your progress (device-local, never uploaded): <b id="fda-count">0</b>/100 lessons marked studied</span><span><button class="btn" id="fda-export" aria-label="Export your FDA progress as JSON">Export</button> <button class="btn" id="fda-clear" aria-label="Clear your FDA progress on this device">Clear FDA marks</button></span></p>'''
assert old2 in t
t = t.replace(old2, new2, 1)

# 3. add the checkbox + aria to each lesson li (001-100 pattern)
def add_toggle(m):
    li, num, title = m.group(1), m.group(2), m.group(3)
    lid = f"fda-{int(num):03d}"
    return f'{li}<input type="checkbox" class="fda-studied" data-fda-lesson="{lid}" aria-label="Mark lesson {num} as studied"> <a href="'
t = re.sub(r'(<li>)(?:<a href="[^"]*">)(\d{3}) · ', None, t) if False else t
# simpler: transform <li><a href="...">NNN · Title</a></li>
t = re.sub(
    r'<li><a href="([^"]+)">(\d{3}) · ([^<]+)</a></li>',
    r'<li><input type="checkbox" class="fda-studied" data-fda-lesson="fda-\2" aria-label="Mark lesson \2 as studied"\n            onchange="ARESProgress.setFlag(\'fda-\2\',\'studied\',this.checked); fdaRefresh()">\n        <a href="\1">\2 · \3</a></li>',
    t)

# 4. the wiring script before </body>
old4 = "</body>"
new4 = '''<script>
function fdaRefresh() {
  var d = window.ARESProgress.get();
  var n = Object.keys(d.lessons || {}).filter(function (id) {
    return id.indexOf("fda-") === 0 && d.lessons[id].studied;
  }).length;
  document.getElementById("fda-count").textContent = String(n);
  document.getElementById("fda-clear").disabled = n === 0;
}
document.addEventListener("DOMContentLoaded", function () {
  // initial state from storage
  var d = window.ARESProgress.get();
  document.querySelectorAll(".fda-studied").forEach(function (cb) {
    var id = cb.getAttribute("data-fda-lesson");
    cb.checked = !!(d.lessons[id] && d.lessons[id].studied);
  });
  fdaRefresh();
  document.getElementById("fda-export").addEventListener("click", function () {
    var blob = new Blob([window.ARESProgress.exportJSON()], { type: "application/json" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob); a.download = "ares-fda-progress.json"; a.click();
    URL.revokeObjectURL(a.href);
  });
  document.getElementById("fda-clear").addEventListener("click", function () {
    var d2 = window.ARESProgress.get();
    Object.keys(d2.lessons).forEach(function (id) {
      if (id.indexOf("fda-") === 0) delete d2.lessons[id];
    });
    localStorage.setItem("aiResearchUniverse.progress.v1", JSON.stringify(d2));
    document.querySelectorAll(".fda-studied").forEach(function (cb) { cb.checked = false; });
    fdaRefresh();
  });
});
</script>
</body>'''
t = t.replace(old4, new4, 1)

open(p, "w", encoding="utf-8").write(t)
n = t.count('class="fda-studied"')
print(f"FDA progress tracking added: {n} lesson toggles + counter + export/clear")
