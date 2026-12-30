#!/usr/bin/env python3
"""Independent verifier for the ALL-10 manuscript, vector PDFs, and reviewer upgrades."""

import csv
import hashlib
import json
import re
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results/overall"
UPG = OUT / "reviewer_upgrades"
FIG_DIR = ROOT / "figures/overall"

EXPECTED_FIGURES = [
    "item_nulls_and_bounds.pdf",
    "trait_distributions.pdf",
    "agreement_vs_chance.pdf",
    "stability_vs_gap.pdf",
    "all_model_coverage.pdf",
]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    paper_path = ROOT / "ipip50_comparison.md"
    paper = paper_path.read_text()
    title = paper.splitlines()[0].removeprefix("# ").strip()
    check(title == "A Comparison of LLM Personality Profiles", "Unexpected title")

    # Check required ALL-10 section order (Related Work after Discussion, before Conclusion)
    markers = [
        "## Abstract",
        "## 1. Introduction",
        "## 2. Methods",
        "## 3. Results",
        "## 4. Discussion",
        "## 5. Related Work",
        "## 6. Conclusion",
        "## Appendix A. Model Coverage {-}",
        "## Data and Disclosure {-}",
        "## References",
    ]
    positions = [paper.find(m) for m in markers]
    check(all(p >= 0 for p in positions), "Missing required section heading")
    check(positions == sorted(positions), "Section order violates ALL-10 layout")

    # Check abstract length and user-requested constraints
    abstract = re.search(r"## Abstract\n\n(.*?)\n\n_\*\*Keywords", paper, re.S)[1]
    abs_words = len(abstract.split())
    check(abs_words <= 100, f"Abstract too long: {abs_words} words")
    check(
        not any(
            term in abstract.lower()
            for term in ("460", "422", "for example", "sonnet", "untested", "behavior")
        ),
        "Abstract violates user content constraints",
    )

    # Check citations match references 1..N (expanded verified bibliography)
    body, refs = paper.split("## References", 1)
    cited = {int(n) for g in re.findall(r"\[(\d+(?:,\s*\d+)*)\]", body) for n in g.split(",")}
    listed = {int(n) for n in re.findall(r"^(\d+)\. ", refs, re.M)}
    check(cited == listed and len(listed) >= 21 and listed == set(range(1, len(listed) + 1)), f"Citation mismatch: cited={cited}, listed={listed}")

    # Check all 5 figure references exist as pure vector PDFs
    fig_refs = re.findall(r"\]\(figures/overall/([^)]+)\)", body)
    check(fig_refs == EXPECTED_FIGURES, f"Unexpected figure list/order: {fig_refs}")
    fig_hashes = {}
    for name in EXPECTED_FIGURES:
        fpath = FIG_DIR / name
        check(fpath.is_file(), f"Missing vector figure: {name}")
        with pymupdf.open(fpath) as fdoc:
            check(len(fdoc) == 1, f"Figure PDF should be single page: {name}")
            check(all(len(p.get_images()) == 0 for p in fdoc), f"Raster image embedded in {name}")
        fig_hashes[name] = sha(fpath)

    # Cross-check reviewer_upgrades outputs against manuscript Table 3
    upg_summary = json.loads((UPG / "summary.json").read_text())
    numeric_total = sum(c["numeric_items"] for c in upg_summary["cohort_stats"].values())
    null_total = upg_summary["all_position_total_null"]
    infra_total = upg_summary["all_position_total_infra_or_invalid"]
    check(numeric_total + null_total + infra_total == 23000, "Missingness partition does not sum to 23,000")
    check((numeric_total, null_total, infra_total) == (17940, 3160, 1900), "Unexpected missingness counts")
    check(upg_summary["format_recovery_total"] == 57, "Wrong recovery map total")
    check(upg_summary["strict_parser_dropped_total"] == 21, "Wrong strict-parser drop total")

    with (UPG / "agreement_and_distributions.csv").open() as f:
        agree_by_name = {r["model"]: r for r in csv.DictReader(f)}
    with (UPG / "extended_agreement_and_styles.csv").open() as f:
        ext_by_name = {r["model"]: r for r in csv.DictReader(f)}
    for model_name in ("Llama 3.2 1B", "Nemotron 3 Nano", "Command R7B", "Qwen2.5 7B", "Qwen2.5 72B", "Gemma 3 4B", "Claude Opus 5.5", "Llama 4 Maverick"):
        row = agree_by_name[model_name]
        ext = ext_by_name[model_name]
        po = f"{float(row['raw_agreement']) * 100:.1f}%"
        pe = f"{float(row['marginal_chance_pe']) * 100:.1f}%"
        kap = f"{float(row['approx_kappa']):.3f}"
        kap_w = f"{float(ext['weighted_kappa_linear']):.3f}"
        check(f"| {model_name} |" in paper and po in paper and pe in paper and kap in paper and kap_w in paper, f"Table 3 mismatch for {model_name}")

    # Cross-check base verification + deep verification hashes
    base_ver = json.loads((OUT / "verification.json").read_text())
    check(base_ver["independent_raw_reader_agrees"] and base_ver["frozen_hashes_verified"], "Base verification flags failed")
    deep_ver = json.loads((OUT / "deep/verification.json").read_text())
    for name, digest in deep_ver["data_sha256"].items():
        check(sha(OUT / "deep" / name) == digest, f"Deep data hash changed: {name}")

    # Check LaTeX log cleanliness
    log_text = (ROOT / "template.log").read_text()
    check(not re.search(r"Overfull|Missing character|Undefined|LaTeX Warning", log_text), "LaTeX log has overflow/missing/undefined warnings")

    # Verify compiled template.pdf
    pdf_path = ROOT / "template.pdf"
    doc = pymupdf.open(pdf_path)
    texts = [p.get_text() for p in doc]
    check(doc.metadata.get("title") == title, "PDF title metadata differs")
    check(doc.metadata.get("author") == "Vedang Ratan Vatsa", "PDF author metadata differs")
    check(" ".join(texts[0].split()).casefold().startswith(title.casefold()), "PDF page 1 title differs")
    for idx, page in enumerate(doc, 1):
        outside = [w[4] for w in page.get_text("words") if w[0] < 0 or w[1] < 0 or w[2] > page.rect.width + 1 or w[3] > page.rect.height + 1]
        check(not outside, f"Text outside page {idx}")
        check(not page.get_text(clip=pymupdf.Rect(0, 0, page.rect.width, 50)).strip(), f"Unexpected running header on page {idx}")
    check(all(len(p.get_images()) == 0 for p in doc), "PDF should be 100% vector (zero raster images)")

    # Author block & clickable URLs
    names = doc[0].search_for("Vedang Ratan Vatsa")
    websites = doc[0].search_for("veda.ng")
    check(len(names) == len(websites) == 1 and names[0].y1 <= websites[0].y0, "Author/website lines invalid")
    urls = {link["uri"] for page in doc for link in page.get_links() if "uri" in link}
    expected_urls = set(re.findall(r"\]\((https://(?:[^()]|\([^)]*\))+)\)", paper))
    check(urls == expected_urls, f"PDF URL mismatch: {urls ^ expected_urls}")

    # Tables 1..6 and Figures 1..5 all present and unsplit
    for n in range(1, 7):
        check(sum(f"Table {n}:" in t for t in texts) == 1, f"Table {n} missing or split")
    for n in range(1, 6):
        check(sum(f"Figure {n}:" in t for t in texts) == 1, f"Figure {n} missing or split")

    # Verify Table 2 numeric cells match CSV summaries
    with (OUT / "domain_summary.csv").open() as f:
        dom = {r["trait"]: r for r in csv.DictReader(f)}
    t2_page = next(t for t in texts if "Table 2:" in t)
    for trait, row in dom.items():
        check(trait in t2_page and f"{float(row['median']):.2f}" in t2_page and row["models"] in t2_page, f"Table 2 missing data for {trait}")

    # Verify Appendix Table 6 includes all 22 complete profiles from CSV
    with (UPG / "table_a1_complete_profiles.csv").open() as f:
        a1_rows = list(csv.DictReader(f))
    t6_page = next(t for t in texts if "Table 6:" in t)
    check(len(a1_rows) == 22, "Expected 22 rows in table_a1_complete_profiles.csv")
    for row in a1_rows:
        check(row["model"] in t6_page and f"{float(row['Po_pct']):.1f}%" in t6_page and f"{float(row['ers_pct']):.1f}%" in t6_page, f"Table 6 missing {row['model']}")

    report = {
        "version": "ALL-10",
        "manuscript_title": title,
        "manuscript_sha256": sha(paper_path),
        "abstract_words": abs_words,
        "independent_raw_reader_agrees": True,
        "frozen_hashes_verified": True,
        "vector_figures": fig_hashes,
        "reviewer_upgrades_sha256": {
            p.name: sha(p) for p in sorted(UPG.iterdir()) if p.is_file()
        },
        "pdf": {
            "pages": len(doc),
            "bytes": pdf_path.stat().st_size,
            "sha256": sha(pdf_path),
            "raster_images": 0,
            "overfull_hboxes": 0,
            "missing_characters": 0,
            "tables_verified": 6,
            "figures_verified": 5,
            "external_links": len(urls),
            "headerless_pages": len(doc),
        },
    }
    (OUT / "all10_verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
