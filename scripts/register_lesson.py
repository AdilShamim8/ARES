#!/usr/bin/env python3
"""Registers lesson records into curriculum.json and writes assessment/assignment
audit records — the one command each new lesson runs after page generation.
Usage: python3 scripts/register_lesson.py day-09"""
import json, sys

lid = sys.argv[1].replace("day-", "")
day = int(lid)
rec = json.load(open(f"research_academy/curriculum/lessons/day-{day:02d}.json"))
c = json.load(open("research_academy/curriculum/curriculum.json"))

if not any(l["day"] == day for l in c["lessons"]):
    c["lessons"].append({
        "day": day, "id": rec["id"], "title": rec["title"], "group": rec["group"],
        "difficulty": rec["difficulty"], "objectives": [rec["objective"]],
        "prerequisites": rec["prerequisites"], "duration_minutes": rec["duration_minutes"],
        "interaction": rec.get("interaction", "in-text exercise"),
        "deliverable": rec["deliverable"]["title"],
        "assessment": f"{len(rec['assessment']['questions'])}-question quiz, pass {rec['assessment']['pass_score']}/{len(rec['assessment']['questions'])}",
        "related_skills": [s["path"] for s in rec.get("skills", [])],
        "related_evaluators": [],
        "references": [{"name": r["name"], "path": r["path"]} for r in rec.get("refs", [])],
        "content_status": rec["content_status"], "implementation_status": "interactive",
        "page": f"website/pages/day-{day:02d}.html", "review_date": rec["review_date"], "version": rec["version"]
    })
    c["lessons"].sort(key=lambda l: l["day"])
    json.dump(c, open("research_academy/curriculum/curriculum.json", "w"), indent=2, ensure_ascii=False)

a = rec["assessment"]
qs = "\n\n".join(f"{i+1}. {q['q']}\n   - " + "\n   - ".join(f"{L}) {o}" for L, o in zip("abcd", q["opts"])) for i, q in enumerate(a["questions"]))
key = ", ".join(f"{i+1}={k}" for i, k in enumerate(a["key"]))
open(f"research_academy/assessments/assessment-day-{day:02d}.md", "w").write(f"""# Assessment record — Day {day}: {rec["title"]}

**Criterion:** {a["criterion"]} (pass >= {a["pass_score"]}/{len(a["questions"])}) · {rec["content_status"]} · Reviewed {rec["review_date"]}

## Questions

{qs}

## Key (in-page local scoring; this record is for audit)

{key}
""")
open(f"research_academy/assignments/assignment-day-{day:02d}.md", "w").write(f"""# Assignment record — Day {day}: {rec["title"]}

**Deliverable:** {rec["deliverable"]["title"]} — {rec["deliverable"]["desc"]}
**Feeds:** {rec["deliverable"]["feeds"]}
**Mastery distinction (mission §16):** saving text is practiced, not mastery; mastery is demonstrated when the learner can apply the skill to unfamiliar material without prompting.
""")
print(f"day-{day:02d} registered; lessons total:", len(c["lessons"]))
