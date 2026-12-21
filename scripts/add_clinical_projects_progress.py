#!/usr/bin/env python3
"""D2-G7 (clinical + projects) + G8 (project links) + G9 (filter) — one pass:
  1. clinical.html: 9 module rows get studied-toggles + counter (cm-01..09 ids)
  2. projects.html: loads progress.js, 34 rows get studied-toggles + counter,
     EVERY row's project title becomes a link to its repo README on GitHub
     (G8), and a category+status filter control (G9) that works by
     hiding/showing rows client-side."""
import re

GH = "https://github.com/AdilShamim8/ARES/blob/main/projects/project-{num}/README.md"

# ---------- clinical ----------
p = "website/pages/clinical.html"
t = open(p, encoding="utf-8").read()
old = '<script src="../components/theme.js" defer></script>'
assert old in t and "progress.js" not in t
t = t.replace(old, old + '\n<script src="../components/progress.js" defer></script>', 1)

# add a column to the modules table + toggle per row
t = t.replace("<th>Module</th>", "<th>Done</th><th>Module</th>") if "<th>Module</th>" in t else t
# find the header row of the modules table
t = re.sub(r"<tr><th>Module</th>", "<tr><th>Done</th><th>Module</th>", t, count=1)
t = re.sub(r"<tr><th>CM</th>", "<tr><th>Done</th><th>CM</th>", t, count=1)
# toggle in each row
def cm_row(m):
    num = m.group(1)
    return (f'<tr><td><input type="checkbox" class="cm-studied" data-cm-lesson="cm-{num}" '
            f'aria-label="Mark module CM-{num} as studied" '
            f'onchange="ARESProgress.setFlag(\'cm-{num}\',\'studied\',this.checked); cmRefresh()"></td><td>CM-{num}</td>')
t = re.sub(r"<tr><td>CM-(\d+)</td>", cm_row, t)

# counter row after the h1's meta
t = t.replace("</header>", "</header>")  # no-op guard
m = re.search(r'(<h1>[^<]*</h1>)', t)
t = t.replace(m.group(1), m.group(1) + f'''
<p class="meta-row" id="cm-progress-row"><span>Your progress (device-local): <b id="cm-count">0</b>/9 modules studied</span></p>''', 1)

# wiring before </body>
t = t.replace("</body>", '''<script>
function cmRefresh() {
  var d = window.ARESProgress.get();
  var n = Object.keys(d.lessons || {}).filter(function (id) {
    return id.indexOf("cm-") === 0 && d.lessons[id].studied;
  }).length;
  document.getElementById("cm-count").textContent = String(n);
}
document.addEventListener("DOMContentLoaded", function () {
  var d = window.ARESProgress.get();
  document.querySelectorAll(".cm-studied").forEach(function (cb) {
    var id = cb.getAttribute("data-cm-lesson");
    cb.checked = !!(d.lessons[id] && d.lessons[id].studied);
  });
  cmRefresh();
});
</script>
</body>''', 1)
open(p, "w", encoding="utf-8").write(t)
print("clinical.html:", t.count("cm-studied"), "toggles")

# ---------- projects ----------
p = "website/pages/projects.html"
t = open(p, encoding="utf-8").read()
old = '<script src="../components/theme.js" defer></script>'
if "progress.js" not in t:
    t = t.replace(old, old + '\n<script src="../components/progress.js" defer></script>', 1)

# G8: title -> GitHub README link; the title cell is the 3rd <td> in each row
def proj_row(m):
    num3, cat, title, status, one = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
    gh = GH.format(num=int(num3))
    toggle = (f'<input type="checkbox" class="pj-studied" data-pj-lesson="P-{int(num3):03d}" '
              f'aria-label="Mark project P-{num3} as studied" '
              f'onchange="ARESProgress.setFlag(\'P-{int(num3):03d}\',\'studied\',this.checked); pjRefresh()">')
    return (f'<tr data-cat="{cat}" data-status="{"executed" if "executed" in status else "protocol"}">'
            f'<td>{toggle}</td><td>{num3}</td><td>{cat}</td>'
            f'<td><a href="{gh}" target="_blank" rel="noopener">{title}</a></td>'
            f'<td>{status}</td><td>{one}</td></tr>')

t = re.sub(
    r"<tr><td>(\d{3})</td><td>([a-z-]+)</td><td>([^<]+)</td><td>(<b[^>]*>[^<]+</b>)</td><td>(.*?)</td></tr>",
    proj_row, t)

# header row: add Done column
t = t.replace("<thead><tr><th>#</th><th>Category</th>",
              "<thead><tr><th>Done</th><th>#</th><th>Category</th>", 1)

# G9: filter controls + counter before the table
m = re.search(r'<div class="tbl-scroll">', t)
t = t.replace(m.group(0), '''<p class="meta-row" id="pj-filter-row">
  <span>Filter:
    <label for="pj-cat">category</label>
    <select id="pj-cat"><option value="all">all</option></select>
    <label for="pj-status">status</label>
    <select id="pj-status"><option value="all">all</option><option value="executed">executed &amp; verified</option><option value="protocol">learner-executed protocol</option></select>
  </span>
  <span>Your progress (device-local): <b id="pj-count">0</b> projects studied</span>
</p>
<div class="tbl-scroll">''', 1)

t = t.replace("</body>", '''<script>
function pjRefresh() {
  var d = window.ARESProgress.get();
  var n = Object.keys(d.lessons || {}).filter(function (id) {
    return id.indexOf("P-") === 0 && d.lessons[id].studied;
  }).length;
  document.getElementById("pj-count").textContent = String(n);
}
document.addEventListener("DOMContentLoaded", function () {
  var d = window.ARESProgress.get();
  document.querySelectorAll(".pj-studied").forEach(function (cb) {
    var id = cb.getAttribute("data-pj-lesson");
    cb.checked = !!(d.lessons[id] && d.lessons[id].studied);
  });
  pjRefresh();
  // build the category filter's options from the rows themselves
  var cats = {};
  document.querySelectorAll("tr[data-cat]").forEach(function (r) { cats[r.getAttribute("data-cat")] = 1; });
  var sel = document.getElementById("pj-cat");
  Object.keys(cats).sort().forEach(function (c) {
    var o = document.createElement("option"); o.value = c; o.textContent = c; sel.appendChild(o);
  });
  function apply() {
    var cat = sel.value, st = document.getElementById("pj-status").value;
    var shown = 0;
    document.querySelectorAll("tr[data-cat]").forEach(function (r) {
      var ok = (cat === "all" || r.getAttribute("data-cat") === cat) && (st === "all" || r.getAttribute("data-status") === st);
      r.style.display = ok ? "" : "none"; if (ok) shown++;
    });
  }
  sel.addEventListener("change", apply);
  document.getElementById("pj-status").addEventListener("change", apply);
  apply();
});
</script>
</body>''', 1)
open(p, "w", encoding="utf-8").write(t)
print("projects.html:", t.count("pj-studied"), "toggles,", t.count('target="_blank"'), "repo links")
