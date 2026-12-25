# Reproducing the retained-data results

Run commands from `papers/llm-personality-comparison/` in the extracted package. No API credentials or generation calls are needed for the retained-data route.

## Tested environment

| Component | Tested version |
|---|---|
| Python | 3.14.6 |
| NumPy | 2.4.4 |
| Matplotlib | 3.10.9 |
| PyMuPDF | 1.27.2.3 |
| Pillow | 12.2.0 |
| Pandoc | 3.9.0.2 |
| Tectonic | 0.16.9 |

The checks ran on macOS. `requirements-reproduce.txt` pins the direct Python libraries; it is not a complete operating-system or transitive-dependency lock. Pandoc generates HTML and LaTeX. Tectonic builds the PDF and may need network access on its first run to cache TeX/font assets. The package includes the sibling ICLR style file.

## Install dependencies

Use Python 3.14.6 for the closest match to the tested environment. In a new virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-reproduce.txt
```

Install the listed Pandoc and Tectonic versions separately and make their commands available on `PATH`. Dependency installation may use the network. No collector or paid-review command is part of reproduction.

## Verify and regenerate

The README gives the ordered full pipeline, including independent raw-data reconstruction, the three-score/ordinal/bound checks, the request-provenance table, supplement generation, and PDF verification. A shorter check of the distributed data and build is:

```bash
python3 -B verify_deeper_analysis.py
python3 -B verify_response_repair.py
python3 -B verify_request_provenance.py
python3 -B verify_publication_sources.py
python3 -B audit_multi_review.py --manuscript archive/v14_pre_abstract_edit/ipip50_comparison.md
python3 -B audit_abstract_edit.py
python3 -B verify_overall.py --pdf
python3 -B audit_overall_paper.py
```

To rebuild figures in the tested Homebrew environment, the README supplies the Expat library-path override used here. It is environment-specific; other installations may not require it. Figure and PDF rendering can depend on native libraries and fonts. A different environment should compare the numerical CSVs and inspect rendering rather than assume a byte-identical PDF.

The package smoke test extracts a fresh copy, removes credentials from its environment, blocks Python network access, and regenerates the analysis and supplement. It compares regenerated data/HTML bytes and verifies the distributed PDF. This tests reproduction with the installed dependencies; it is not a completed clean-machine installation test. Full installation and a fresh TeX build are separate steps.

`audit_copyedit.py --manuscript archive/v13_pre_multi_review/ipip50_comparison.md` checks the historical ALL-7 copyedit. `audit_multi_review.py --manuscript archive/v14_pre_abstract_edit/ipip50_comparison.md` checks ALL-8. `audit_abstract_edit.py` checks the current abstract-only revision and its unchanged manuscript body. Each reading remains tied to its own text hash.
