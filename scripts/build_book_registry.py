#!/usr/bin/env python3
"""Builds research_library/sources/books/registry.json — the 11 books with
VERIFIED metadata (each record's verification_url is the page the facts came
from) and honest access statuses. The workspace has no O'Reilly authentication,
so no book is marked beyond metadata/ToC-level review."""
import json

BOOKS = [
    {
        "id": "B01", "title": "Real World Health Care Data Analysis: Causal Methods and Implementation Using SAS",
        "authors": ["Douglas Faries", "Xiang Zhang", "Zbigniew Kadziola", "Uwe Siebert", "Felicitas Kuehne", "Robert L. Obenchain", "Josep Maria Haro"],
        "publisher": "SAS Press", "edition": "1st", "pub_date": "2020 (SAS Press listing)",
        "isbn": "9781642957983 (print) / 9781642958003 (ebook)",
        "url": "https://www.oreilly.com/library/view/real-world-health/9781642958003/",
        "verification_urls": ["https://www.oreilly.com/library/view/real-world-health/9781642958003"],
        "access_status": "Metadata verified", "inspected_sections": ["title/authors via O'Reilly search snippet", "SAS Press excerpt PDF located"],
        "review_date": "2026-12-17",
        "concepts": ["observational-study-design", "real-world-evidence", "comparative-effectiveness", "selection-bias", "information-bias", "confounding", "causal-estimands", "propensity-scores", "sensitivity-analysis"],
        "lesson_ids": ["FDA-37", "FDA-39", "FDA-72", "FDA-73"], "project_ids": ["P-012", "P-014", "P-015"],
        "license": "Commercial book; not redistributable. Topic areas only; original Python examples are ARES-authored.",
        "verification_status": "verified-metadata", "limitations": "Full text not accessible in this workspace; SAS implementations exist — ARES examples are independent Python, never presented as the book's code."
    },
    {
        "id": "B02", "title": "Biostatistics with Python: Apply Python for biostatistics with hands-on biomedical and biotechnology projects",
        "authors": ["Darko Medin"], "publisher": "Packt Publishing", "edition": "1st", "pub_date": "November 2024; 374 pages",
        "isbn": "9781837630967", "url": "https://www.oreilly.com/library/view/biostatistics-with-python/9781837630967/",
        "verification_urls": ["https://www.oreilly.com/library/view/biostatistics-with-python/9781837630967/B19642_01.xhtml"],
        "access_status": "Table of contents reviewed (chapter 1 page public)",
        "inspected_sections": ["Chapter 1 title page (public O'Reilly preview)"],
        "review_date": "2026-12-17",
        "concepts": ["biomedical-research-questions", "python-for-life-sciences", "exploratory-data-analysis", "data-cleaning", "hypothesis-testing", "regression", "survival-analysis", "statistical-research-frameworks", "biomedical-interpretation"],
        "lesson_ids": ["FDA-72"], "project_ids": ["P-002", "P-005", "P-011"],
        "license": "Commercial book; not redistributable.", "verification_status": "verified-metadata+ToC",
        "limitations": "No full-text access; concepts attributed from the book's public description and ToC."
    },
    {
        "id": "B03", "title": "Causal Inference for Data Science",
        "authors": ["Aleix Ruiz de Villa"], "publisher": "Manning Publications", "edition": "1st", "pub_date": "2024",
        "isbn": "9781633439658", "url": "https://www.oreilly.com/library/view/causal-inference-for/9781633439658/",
        "verification_urls": ["https://www.manning.com/books/causal-inference-for-data-science", "https://www.amazon.com/Causal-Inference-Data-Science-Villa/dp/1633439658"],
        "access_status": "Metadata verified", "inspected_sections": ["publisher + retailer descriptions"],
        "review_date": "2026-12-17",
        "concepts": ["prediction-vs-causation", "experimental-vs-observational", "confounding", "dags", "identification-assumptions", "positivity", "propensity-scores", "direct-indirect-effects", "double-machine-learning", "doubly-robust-estimation"],
        "lesson_ids": [], "project_ids": ["P-013", "P-014", "P-015"],
        "license": "Commercial book; not redistributable.", "verification_status": "verified-metadata",
        "limitations": "No full-text access; the ARES causal modules teach the same mathematical territory independently."
    },
    {
        "id": "B04", "title": "Practical Data Privacy: Enhancing Privacy and Security in Data",
        "authors": ["Katharine Jarmul"], "publisher": "O'Reilly Media", "edition": "1st", "pub_date": "2023",
        "isbn": "9781098129453", "url": "https://www.oreilly.com/library/view/practical-data-privacy/9781098129453/",
        "verification_urls": ["https://www.thoughtworks.com/content/dam/thoughtworks/documents/books/pdp_ch1.pdf"],
        "access_status": "Public preview reviewed (chapter 1 PDF located)",
        "inspected_sections": ["publisher description; chapter-1 public PDF located (ThoughtWorks)"],
        "review_date": "2026-12-17",
        "concepts": ["data-protection", "privacy-threat-modeling", "de-identification", "privacy-preserving-computation", "differential-privacy", "federated-learning", "research-data-governance"],
        "lesson_ids": ["FDA-51", "FDA-52", "FDA-74"], "project_ids": ["P-016"],
        "license": "Commercial book; chapter-1 PDF is publisher-authorized public preview.", "verification_status": "verified-metadata+preview-located",
        "limitations": "Full text not accessed; only the publisher's public chapter-1 preview exists in the wild."
    },
    {
        "id": "B05", "title": "Biostatistics For Dummies, 2nd Edition",
        "authors": ["Monika Wahi", "John C. Pezzullo"], "publisher": "Wiley (For Dummies)", "edition": "2nd", "pub_date": "2024",
        "isbn": "9781394251469", "url": "https://learning.oreilly.com/library/view/~/9781394251469/",
        "verification_urls": ["https://www.wiley.com/en-us/shop/general-introductory-statistics/biostatistics-for-dummies-2nd-editi"],
        "access_status": "Metadata verified", "inspected_sections": ["Wiley product page"],
        "review_date": "2026-12-17",
        "concepts": ["statistical-intuition", "clinical-statistics", "interpretation", "prerequisite-knowledge"],
        "lesson_ids": [], "project_ids": ["P-002", "P-006"],
        "license": "Commercial book; not redistributable.", "verification_status": "verified-metadata",
        "limitations": "Beginner-supplementary reference only; facts attributed to its product-page description."
    },
    {
        "id": "B06", "title": "Research and Technical Writing for Science and Engineering",
        "authors": ["Meikang Qiu", "Han Qiu", "Yi Zeng"], "publisher": "CRC Press (Taylor & Francis)", "edition": "1st", "pub_date": "2022",
        "isbn": "9781000541298", "url": "https://www.oreilly.com/library/view/research-and-technical/9781000541298/",
        "verification_urls": ["https://search.lib.uconn.edu/discovery/fulldisplay/alma99429777350602432/01UCT_STORRS:01UCT", "https://www.ebooks.com/en-cd/book/210427628/"],
        "access_status": "Metadata verified", "inspected_sections": ["library-catalog + retailer descriptions"],
        "review_date": "2026-12-17",
        "concepts": ["scientific-communication", "manuscript-organization", "technical-argumentation", "evidence-presentation", "research-writing"],
        "lesson_ids": [], "project_ids": ["P-020"],
        "license": "Commercial book; not redistributable.", "verification_status": "verified-metadata",
        "limitations": "No full-text access."
    },
    {
        "id": "B07", "title": "AI for Scientific Discovery",
        "authors": ["Janna Hastings"], "publisher": "CRC Press (Taylor & Francis)", "edition": "1st", "pub_date": "2023",
        "isbn": "9781000885163", "url": "https://www.oreilly.com/library/view/ai-for-scientific/9781000885163/",
        "verification_urls": ["https://www.oreilly.com/library/view/ai-for-scientific/9781000885163", "https://www.findbookprices.com/isbn/9781000885163"],
        "access_status": "Metadata verified", "inspected_sections": ["publisher description"],
        "review_date": "2026-12-17",
        "concepts": ["ai-assisted-discovery", "computational-experimentation", "scientific-ai-applications"],
        "lesson_ids": [], "project_ids": ["P-018", "P-019"],
        "license": "Commercial book; not redistributable.", "verification_status": "verified-metadata",
        "limitations": "No full-text access."
    },
    {
        "id": "B08", "title": "Practical Statistics for Data Scientists, 2nd Edition: 50+ Essential Concepts Using R and Python",
        "authors": ["Peter Bruce", "Andrew Bruce"], "publisher": "O'Reilly Media", "edition": "2nd", "pub_date": "2020",
        "isbn": "9781492072935", "url": "https://www.oreilly.com/library/view/practical-statistics-for/9781492072935/",
        "verification_urls": ["https://www.oreilly.com/library/view/practical-statistics-for/9781492072935"],
        "access_status": "Metadata verified", "inspected_sections": ["publisher description"],
        "review_date": "2026-12-17",
        "concepts": ["exploratory-analysis", "sampling", "statistical-inference", "experimental-design", "regression", "statistical-learning"],
        "lesson_ids": [], "project_ids": ["P-005", "P-006", "P-007"],
        "license": "Commercial book; not redistributable.", "verification_status": "verified-metadata",
        "limitations": "No full-text access."
    },
    {
        "id": "B09", "title": "Build a Large Language Model (From Scratch)",
        "authors": ["Sebastian Raschka"], "publisher": "Manning Publications", "edition": "1st", "pub_date": "2024",
        "isbn": "9781633437166", "url": "https://www.oreilly.com/library/view/build-a-large/9781633437166/",
        "verification_urls": ["https://www.manning.com/books/build-a-large-language-model-from-scratch", "https://sebastianraschka.com/llms-from-scratch"],
        "access_status": "Metadata verified (companion site public)",
        "inspected_sections": ["publisher + author-companion descriptions"],
        "review_date": "2026-12-17",
        "concepts": ["tokenization", "attention", "transformer-architecture", "pretraining", "evaluation", "fine-tuning"],
        "lesson_ids": [], "project_ids": ["P-018"],
        "license": "Commercial book; not redistributable. ARES P-018 is an original small-scale implementation, not the book's code.",
        "verification_status": "verified-metadata", "limitations": "No full-text access."
    },
    {
        "id": "B10", "title": "Agent Skills: Designing for the Context Window",
        "authors": ["Lucas Soares"], "publisher": "O'Reilly Media (early-release)", "edition": "Early release", "pub_date": "2025 (early release)",
        "isbn": "0642572327590", "url": "https://www.oreilly.com/library/view/agent-skills/0642572327590/",
        "verification_urls": ["https://www.oreilly.com/library/view/skills-for-ai/0642572327590/ch02.html"],
        "access_status": "Metadata verified", "inspected_sections": ["chapter-2 page title (public)"],
        "review_date": "2026-12-17",
        "concepts": ["reusable-agent-capabilities", "instruction-design", "skill-interfaces", "tool-integration", "reliability"],
        "lesson_ids": [], "project_ids": ["P-019"],
        "license": "Commercial early-release book; not redistributable.", "verification_status": "verified-metadata",
        "limitations": "Early-release status — contents may change; mission §4 flagged verifying this book's metadata (done: author Lucas Soares, subtitle from its own chapter page)."
    },
    {
        "id": "B11", "title": "Evals for AI Engineers",
        "authors": ["Shreya Shankar", "Hamel Husain"], "publisher": "O'Reilly Media", "edition": "1st", "pub_date": "2025 (per publisher pages)",
        "isbn": "9798341660717", "url": "https://www.oreilly.com/library/view/evals-for-ai/9798341660717/",
        "verification_urls": ["https://www.oreilly.com/library/view/evals-for-ai/9798341660717", "https://ai-evals.com"],
        "access_status": "Metadata verified", "inspected_sections": ["publisher description; authors' companion site"],
        "review_date": "2026-12-17",
        "concepts": ["evaluation-design", "evaluation-datasets", "scoring", "failure-analysis", "regression-testing", "evaluator-reliability"],
        "lesson_ids": [], "project_ids": ["P-019"],
        "license": "Commercial book; not redistributable.", "verification_status": "verified-metadata",
        "limitations": "No full-text access; mission §4 flagged verifying this book's metadata (done: Shankar & Husain confirmed by publisher and their own ai-evals.com)."
    },
]

json.dump({"registry_version": "1.0.0", "review_date": "2026-12-17", "books": BOOKS},
          open("research_library/sources/books/registry.json", "w"), indent=2, ensure_ascii=False)
print("book registry written:", len(BOOKS), "books")
for b in BOOKS:
    print(f"  {b['id']}: {b['title'][:60]} — {b['access_status']}")
