#!/usr/bin/env python3
"""Dataset registry — mission §10: the datasets the FDA lessons 55-69 already
document, encoded as registry records with access tiers. Access conditions are
stated per the FDA library's own lesson text (verified 2026-12-11 by that
wave; statuses re-checked against lesson content this session)."""
import json

DS = [
    {"id": "DS-SYNTHEA", "name": "Synthea", "owner": "MITRE (open-source synthetic patient generator)", "url": "https://github.com/synthetichealth/synthea",
     "access_tier": "unrestricted-synthetic", "license": "Apache 2.0 (open source)", "population": "synthetic US patients",
     "appropriate": ["educational EHR analysis", "pipeline development", "methodology teaching"],
     "inappropriate": ["real-world evidence claims", "regulatory submissions as RWD"], "lesson": "FDA lessons reference synthetic-first workflow (74); ARES default laboratory data is synthetic",
     "limitations": "Synthetic — by design not real patients; never presented as RWD"},
    {"id": "DS-CLINTRIALS", "name": "ClinicalTrials.gov", "owner": "NLM/NIH", "url": "https://clinicaltrials.gov/",
     "access_tier": "unrestricted-public", "license": "US Government work (public domain)", "population": "registered trials",
     "appropriate": ["trial metadata analysis", "registration compliance studies", "study-design surveys"],
     "inappropriate": ["outcome evidence beyond posted results"], "lesson": "FDA-55", "limitations": "Registration data, not results-quality data"},
    {"id": "DS-OPENFDA", "name": "openFDA (FAERS, MAUDE, device recalls)", "owner": "FDA", "url": "https://open.fda.gov/",
     "access_tier": "unrestricted-public", "license": "US Government work (public domain)", "population": "adverse-event reports",
     "appropriate": ["signal detection teaching", "pharmacovigilance methods"],
     "inappropriate": ["causal claims from spontaneous reports (reporting bias documented by FDA)"], "lesson": "FDA-56, FDA-57", "limitations": "Spontaneous reporting biases; duplicates; numerator-only without denominators"},
    {"id": "DS-CDC", "name": "CDC data portal / WONDER", "owner": "CDC", "url": "https://wonder.cdc.gov/",
     "access_tier": "unrestricted-public", "license": "US Government work (public domain)", "population": "public-health statistics",
     "appropriate": ["epidemiology teaching", "population denominators"], "inappropriate": ["individual-level inference"], "lesson": "FDA-58", "limitations": "Aggregated data"},
    {"id": "DS-RESDAC-CMS", "name": "CMS claims via ResDAC", "owner": "CMS / ResDAC", "url": "https://resdac.org/",
     "access_tier": "registered (data use agreement)", "license": "DUA-governed", "population": "Medicare/Medicaid claims",
     "appropriate": ["claims-based RWD research education"], "inappropriate": ["casual analysis without DUA", "re-identification attempts"], "lesson": "FDA-59", "limitations": "Claims data = billing events, not clinical truth; coding lag"},
    {"id": "DS-HCUP", "name": "HCUP (NIS, SEDD, SID)", "owner": "AHRQ", "url": "https://hcup-us.ahrq.gov/",
     "access_tier": "purchased license (state/hospital data)", "license": "AHRQ HCUP data use agreement", "population": "hospital discharges",
     "appropriate": ["inpatient/ED utilization research education"], "inappropriate": ["redistribution", "hospital identification"], "lesson": "FDA-60", "limitations": "De-identified but state-specific; synthetic examples only in ARES teaching"},
    {"id": "DS-SEER", "name": "SEER", "owner": "NCI", "url": "https://seer.cancer.gov/",
     "access_tier": "unrestricted public use (request-based download)", "license": "US Government work; SEER research data agreement", "population": "cancer incidence and survival (US registries)",
     "appropriate": ["cancer epidemiology teaching", "survival-analysis education"], "inappropriate": ["survival claims without population denominators"], "lesson": "FDA-61", "limitations": "Registry data; staging/coding changes over time"},
    {"id": "DS-MIMIC-PHYSIONET", "name": "MIMIC-IV and PhysioNet", "owner": "MIT-LCP / PhysioNet", "url": "https://physionet.org/",
     "access_tier": "CREDENTIALED (PhysioNet credentialed access + DUA + training)", "license": "restricted research license",
     "population": "critical care (MIMIC-IV: BIDMC ICU stays)", "appropriate": ["critical-care method teaching (with credentialing)"],
     "inappropriate": ["unrestricted redistribution", "re-identification attempts", "treatment as fully de-identified public data"],
     "lesson": "FDA-62", "limitations": "MISSION RULE ENFORCED: credentialed dataset — never treated as unrestricted download; ARES labs use synthetic stand-ins unless the learner holds credentials"},
    {"id": "DS-UKBIOBANK", "name": "UK Biobank", "owner": "UK Biobank charity", "url": "https://www.ukbiobank.ac.uk/",
     "access_tier": "approved researchers (application-based)", "license": "UKB material transfer/data access agreement",
     "population": "deep-phenotype UK cohort (~500k)", "appropriate": ["cohort study design teaching"], "inappropriate": ["access without approval"], "lesson": "FDA-63", "limitations": "Volunteer cohort (healthy-volunteer bias documented)"},
    {"id": "DS-UKDS", "name": "UK Data Service", "owner": "UKDS (ESRC)", "url": "https://ukdataservice.ac.uk/",
     "access_tier": "varies (open/ safeguarded / controlled)", "license": "per-study licenses", "population": "social-archive datasets",
     "appropriate": ["data-governance teaching across access tiers"], "inappropriate": ["bulk redistribution"], "lesson": "FDA-64", "limitations": "Tier heterogeneity is the teaching point"},
    {"id": "DS-DBGAP", "name": "dbGaP", "owner": "NIH", "url": "https://www.ncbi.nlm.nih.gov/gap/",
     "access_tier": "authorized-access (dbGaP request + IRB/DUA)", "license": "restricted genomic data licenses", "population": "genotype+phenotype studies",
     "appropriate": ["genomics research governance teaching"], "inappropriate": ["open redistribution"], "lesson": "FDA-65", "limitations": "Genomic data re-identification risk is the canonical example — 'removing names ≠ anonymous' (mission §10)"},
    {"id": "DS-BIOLINCC", "name": "BioLINCC", "owner": "NHLBI", "url": "https://biolincc.nhlbi.nih.gov/",
     "access_tier": "registered request (proposal-based)", "license": "NHLBI data distribution agreements", "population": "NHLBI cohort datasets",
     "appropriate": ["cardiovascular-epidemiology teaching"], "inappropriate": ["unapproved bulk use"], "lesson": "FDA-66", "limitations": "Proposal-gated"},
    {"id": "DS-N3C", "name": "N3C", "owner": "NCATS", "url": "https://covid.cd.cdc.gov/",
     "access_tier": "enclave (analysis inside the enclave only)", "license": "enclave governance", "population": "COVID-era EHR federated data",
     "appropriate": ["enclave-model teaching"], "inappropriate": ["data exfiltration — none leaves the enclave"], "lesson": "FDA-67", "limitations": "The enclave IS the lesson: privacy-preserving analysis"},
    {"id": "DS-ALLOFUS", "name": "All of Us (Research Workbench)", "owner": "NIH", "url": "https://www.researchallofus.org/",
     "access_tier": "registered workbench researchers (tiered)", "license": "AoU data use policies", "population": "diverse US longitudinal cohort",
     "appropriate": ["precision-medicine cohort teaching"], "inappropriate": ["unapproved extraction"], "lesson": "FDA-68", "limitations": "Workbench analysis environment"},
    {"id": "DS-WHO-GHO", "name": "WHO Global Health Observatory", "owner": "WHO", "url": "https://www.who.int/data/gho",
     "access_tier": "unrestricted-public", "license": "WHO open data terms", "population": "country-level health indicators",
     "appropriate": ["global-health statistics teaching"], "inappropriate": ["individual-level claims"], "lesson": "FDA-69", "limitations": "Aggregated; country-level"},
    {"id": "DS-NHANES", "name": "NHANES", "owner": "CDC NCHS", "url": "https://wwwn.cdc.gov/nchs/nhanes/",
     "access_tier": "unrestricted public use", "license": "US Government work (public domain)", "population": "US health-examination survey",
     "appropriate": ["survey-weighted analysis teaching", "descriptive epidemiology"],
     "inappropriate": ["ignoring the complex survey design (weights/strata/PSUs)"], "lesson": "mission §10 list; not yet an FDA lesson", "limitations": "Survey weights mandatory; release cycles"},
    {"id": "DS-MEPS", "name": "MEPS public-use files", "owner": "AHRQ", "url": "https://meps.ahrq.gov/",
     "access_tier": "unrestricted public use", "license": "US Government work (public domain)", "population": "US medical expenditure panel",
     "appropriate": ["health-economics teaching", "expenditure modeling"], "inappropriate": ["individual-level inference beyond design"], "lesson": "mission §10 list", "limitations": "Panel attrition; weights"},
]

json.dump({"registry_version": "1.0.0", "review_date": "2026-12-17", "datasets": DS},
          open("research_library/sources/datasets/registry.json", "w"), indent=2, ensure_ascii=False)
tiers = {}
for d in DS:
    tiers[d["access_tier"].split(" (")[0].split(" ")[0]] = tiers.get(d["access_tier"].split(" (")[0].split(" ")[0], 0) + 1
print("dataset registry:", len(DS), "records | tiers:", tiers)
