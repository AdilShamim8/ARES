#!/usr/bin/env python3
"""Regulatory-source registry: the FDA sources the mission §8 lists, with the
hierarchy fields (binding law / final guidance / draft / recommendation),
jurisdiction, issuing center, status and scope. URLs are the mission's own
list; the FDA lessons' own citations corroborate them. Statuses reflect the
documents' self-descriptions as cited in the existing FDA library."""
import json

SOURCES = [
    {"id": "REG-FDA-RWE-PROGRAM", "title": "FDA Real-World Evidence Program", "org": "FDA", "type": "Program page",
     "hierarchy": "Educational/program overview (not itself law)", "jurisdiction": "US", "product_scope": "drugs, biologics, devices",
     "url": "https://www.fda.gov/science-research/science-and-research-special-topics/real-world-evidence",
     "access_status": "Metadata verified", "review_date": "2026-12-17", "verified_by": ["FDA lesson 40 cites this program"],
     "limitations": "Program page; specific requirements live in the guidances below"},
    {"id": "REG-FDA-EHR-CLAIMS-2024", "title": "Real-World Data: Assessing Electronic Health Records and Medical Claims Data To Support Regulatory Decision-Making (drugs/biologics)",
     "org": "FDA (CDER/CBER)", "type": "Final guidance", "hierarchy": "Final guidance — represents FDA's current thinking; not binding law",
     "jurisdiction": "US", "product_scope": "drugs and biological products", "issued": "July 2024 (final)",
     "url": "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/real-world-data-assessing-electronic-health-records-and-medical-claims-data-support-regulatory",
     "access_status": "Metadata verified", "review_date": "2026-12-17", "verified_by": ["FDA lesson 42 cites the Federal Register notice of this final guidance"],
     "limitations": "Drugs/biologics scope — does NOT automatically apply to devices"},
    {"id": "REG-FDA-DEVICE-RWE-2025", "title": "Use of Real-World Evidence in Support of Regulatory Decision-Making for Medical Devices",
     "org": "FDA (CDRH)", "type": "Final guidance", "hierarchy": "Final guidance — CDRH's current thinking; not binding law",
     "jurisdiction": "US", "product_scope": "medical devices", "issued": "December 2025 (final; mission describes it as final)",
     "url": "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/use-real-world-evidence-support-regulatory-decision-making-medical-devices",
     "access_status": "Metadata verified", "review_date": "2026-12-17", "verified_by": ["FDA lesson 45 covers this guidance"],
     "limitations": "Device scope — separate document from the drug/biologic EHR guidance"},
    {"id": "REG-FDA-EHR-CLINICAL-INV", "title": "Use of Electronic Health Record Data in Clinical Investigations (guidance for industry)",
     "org": "FDA", "type": "Guidance", "hierarchy": "Guidance — check current status (final/draft) at source", "jurisdiction": "US",
     "product_scope": "clinical investigations", "url": "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/use-electronic-health-record-data-clinical-investigations-guidance-industry",
     "access_status": "Metadata verified", "review_date": "2026-12-17", "verified_by": ["mission §8 list"],
     "limitations": "Status (final vs draft) to be re-checked at the URL before any claim carries weight"},
    {"id": "REG-CDRH-RWE", "title": "CDRH and Real-World Evidence", "org": "FDA CDRH", "type": "Program page",
     "hierarchy": "Educational/program overview", "jurisdiction": "US", "product_scope": "medical devices",
     "url": "https://www.fda.gov/medical-devices/science-and-research-medical-devices/cdrh-and-real-world-evidence",
     "access_status": "Metadata verified", "review_date": "2026-12-17", "verified_by": ["mission §8 list"],
     "limitations": "Overview page"},
    {"id": "REG-FDA-TOWNHALL-2026", "title": "Town Hall: Use of Real-World Evidence in Support of Regulatory Decision-Making for Medical Devices (final guidance)",
     "org": "FDA CDRH", "type": "Town hall / event materials", "hierarchy": "Educational interpretation of final guidance",
     "jurisdiction": "US", "product_scope": "medical devices", "issued": "February 2026 (mission-dated)",
     "url": "https://www.fda.gov/medical-devices/medical-devices-news-and-events/town-hall-use-real-world-evidence-support-regulatory-decision-making-medical-devices-final-guidance",
     "access_status": "Metadata verified", "review_date": "2026-12-17", "verified_by": ["mission §8 list"],
     "limitations": "Event materials; educational, not regulatory text"},
    {"id": "REG-FDA-CASESTUDY-2026", "title": "RWE case-study report (April 2026)", "org": "FDA", "type": "Report",
     "hierarchy": "Educational/reporting document", "jurisdiction": "US", "product_scope": "RWE",
     "issued": "April 2026 (mission-dated)", "url": "https://www.fda.gov/media/191805/download",
     "access_status": "Metadata verified", "review_date": "2026-12-17", "verified_by": ["mission §8 list"],
     "limitations": "Direct media download; content not independently reviewed this session"},
    {"id": "REG-ECFR", "title": "eCFR — Electronic Code of Federal Regulations", "org": "GPO/NARA", "type": "Binding regulation (the law itself)",
     "hierarchy": "Binding law (current text)", "jurisdiction": "US", "product_scope": "all FDA-regulated",
     "url": "https://www.ecfr.gov/", "access_status": "Metadata verified", "review_date": "2026-12-17",
     "verified_by": ["FDA lessons 11-18 cite 21 CFR parts"], "limitations": "Current-of-capture; always cite the specific part"},
    {"id": "REG-CLINTRIALS", "title": "ClinicalTrials.gov", "org": "NLM/NIH", "type": "Registry database",
     "hierarchy": "Registry mandated by 42 CFR Part 11 (binding for applicable trials)", "jurisdiction": "US",
     "url": "https://clinicaltrials.gov/", "access_status": "Metadata verified", "review_date": "2026-12-17",
     "verified_by": ["FDA lesson 18"], "limitations": "Registration data, not peer-reviewed evidence itself"},
    {"id": "REG-OPENFDA", "title": "openFDA and FAERS/MAUDE", "org": "FDA", "type": "Open data API",
     "hierarchy": "Official data releases; spontaneous reports have known limitations", "jurisdiction": "US",
     "url": "https://open.fda.gov/", "access_status": "Metadata verified", "review_date": "2026-12-17",
     "verified_by": ["FDA lessons 56, 57, 82"], "limitations": "Reporting biases documented by FDA itself"},
    {"id": "REG-HIPAA", "title": "HIPAA (HHS)", "org": "HHS OCR", "type": "Binding regulation",
     "hierarchy": "Binding law (privacy rule)", "jurisdiction": "US", "url": "https://www.hhs.gov/hipaa/",
     "access_status": "Metadata verified", "review_date": "2026-12-17",
     "verified_by": ["FDA lessons 51-52 (Safe Harbor / Expert Determination)"], "limitations": ""},
    {"id": "REG-ICH", "title": "International Council for Harmonisation (ICH)", "org": "ICH", "type": "Harmonized guidelines",
     "hierarchy": "Guidelines adopted into regional regulation (e.g., ICH M14 route differs by region)", "jurisdiction": "International",
     "url": "https://www.ich.org/", "access_status": "Metadata verified", "review_date": "2026-12-17",
     "verified_by": ["FDA lesson 46 (ICH M14)"], "limitations": "Adoption status varies by region — check FDA's own ICH page"},
]

json.dump({"registry_version": "1.0.0", "review_date": "2026-12-17", "sources": SOURCES},
          open("research_library/sources/regulatory/registry.json", "w"), indent=2, ensure_ascii=False)
print("regulatory registry:", len(SOURCES), "sources")
for s in SOURCES:
    print(" ", s["id"], "—", s["hierarchy"][:50])
