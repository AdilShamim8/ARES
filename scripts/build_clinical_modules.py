#!/usr/bin/env python3
"""The clinical knowledge system (mission §9) — module records for the four
domains the audit found absent. Each module is an interactive page with the
mission §6 15-part structure: intuition/technical/research levels, worked
example, executable implementation, interactive experiment, misconceptions,
assignment, retrieval, mastery, application, references. Modules link to
FDA lessons by number and registry sources by ID."""
import json, os

MODULES = [
  {"id": "CM-01", "domain": "Epidemiology", "title": "Incidence, prevalence, and study designs",
   "fda_lessons": ["FDA-73"], "book_sources": ["B01"],
   "concepts": ["incidence", "prevalence", "cohort-studies", "case-control", "cross-sectional", "relative-risk", "odds-ratios"],
   "one_liner": "the population-health measurement system: counts, rates, and the designs that produce them"},
  {"id": "CM-02", "domain": "Epidemiology", "title": "Bias and effect modification",
   "fda_lessons": ["FDA-73"], "book_sources": ["B01", "B03"],
   "concepts": ["selection-bias", "information-bias", "confounding-intro", "effect-modification"],
   "one_liner": "the three systematic-error families and the one phenomenon that is not error at all"},
  {"id": "CM-03", "domain": "Real-world evidence", "title": "RWD cohort construction and exposure/outcome definitions",
   "fda_lessons": ["FDA-37", "FDA-39", "FDA-41", "FDA-42", "FDA-72"],
   "book_sources": ["B01"], "concepts": ["ehr-data", "claims-data", "cohort-construction", "exposure-definition", "outcome-definition", "temporal-validity"],
   "one_liner": "turning records into analyzable cohorts — where most RWD studies are won or lost"},
  {"id": "CM-04", "domain": "Real-world evidence", "title": "Missing data and follow-up in RWD",
   "fda_lessons": ["FDA-72"], "book_sources": ["B02"],
   "concepts": ["missing-clinical-data", "follow-up", "missingness-mechanisms"],
   "one_liner": "why data are missing is the analysis question, not the volume of missingness"},
  {"id": "CM-05", "domain": "Biostatistics", "title": "Estimation and uncertainty (means, proportions, CIs)",
   "fda_lessons": [], "book_sources": ["B08", "B05"],
   "concepts": ["descriptive-statistics", "sampling", "confidence-intervals", "effect-sizes"],
   "one_liner": "the estimation mindset: point, interval, and what the interval does and does not say"},
  {"id": "CM-06", "domain": "Biostatistics", "title": "Testing, regression, and survival analysis",
   "fda_lessons": [], "book_sources": ["B02", "B08"],
   "concepts": ["hypothesis-testing", "regression", "survival-analysis", "multiple-testing", "power"],
   "one_liner": "the analysis toolbox, its honest uses, and its inflation traps"},
  {"id": "CM-07", "domain": "Causal inference", "title": "Potential outcomes and the identification problem",
   "fda_lessons": [], "book_sources": ["B03"],
   "concepts": ["potential-outcomes", "counterfactual-reasoning", "exchangeability", "consistency", "positivity"],
   "one_liner": "why causation is a missing-data problem and what must hold to solve it"},
  {"id": "CM-08", "domain": "Causal inference", "title": "Causal graphs, confounders, mediators, colliders",
   "fda_lessons": ["FDA-73"], "book_sources": ["B03"],
   "concepts": ["dags", "confounders", "mediators", "colliders", "identification"],
   "one_liner": "the diagram discipline that replaces adjustment-by-convention"},
  {"id": "CM-09", "domain": "Causal inference", "title": "Propensity scores, matching, weighting, and doubly robust estimation",
   "fda_lessons": ["FDA-73"], "book_sources": ["B03", "B01"],
   "concepts": ["propensity-scores", "matching", "weighting", "standardization", "doubly-robust", "sensitivity-analysis-unmeasured"],
   "one_liner": "the estimation machinery for observational causal effects — and its honest limits"},
]

os.makedirs("research_academy/clinical/modules", exist_ok=True)
json.dump({"version": "1.0.0", "review_date": "2026-12-17", "domains": ["Epidemiology", "Real-world evidence", "Biostatistics", "Causal inference"], "modules": MODULES},
          open("research_academy/clinical/modules/modules.json", "w"), indent=2, ensure_ascii=False)
print("clinical module records:", len(MODULES), "across", len(set(m['domain'] for m in MODULES)), "domains")
for m in MODULES:
    print(" ", m["id"], m["domain"], "—", m["title"][:60])
