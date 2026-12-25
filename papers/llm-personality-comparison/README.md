# A Comparison of LLM Personality Profiles

**Vedang Ratan Vatsa**  
[veda.ng](https://veda.ng)

## Current manuscript, ALL-10

ALL-10 incorporates a six-perspective peer review and aligns the manuscript, typography, tables, and vector figures with the full upstream Zhuang Liu Lab writing and figure guides (`../../WRITING_AND_FIGURE_GUIDE.md`). The ALL-9 version is preserved in `archive/v15_pre_all10/`.

Key upgrades in ALL-10:

- **Reordered structure and concise headings**: Related Work moves after Discussion and before Conclusion (`1. Introduction`, `2. Methods`, `3. Results`, `4. Discussion`, `5. Related Work`, `6. Conclusion`, `Appendix A. Model Coverage`, `Data and Disclosure`, `References`). All section titles are 1 to 4 words.
- **Added methodological and raw-data audits** (`reviewer_upgrades.py` → `results/overall/reviewer_upgrades/`):
  - IPIP-50 domain keying imbalance (E `5+/5-`, A `6+/4-`, C `6+/4-`, ES `2+/8-`, I `7+/3-`).
  - Chance-corrected agreement ($P_e$ and approximate $\kappa$) alongside raw agreement, exposing near-chance noise (`Llama 3.2 1B`, $P_o=25.5\%$, $P_e=25.3\%$, $\kappa=0.003$) and missing-category anomalies (`Gemma 3 4B` zero `5`s across 500 items; `Qwen2.5 7B` zero `1`s).
  - Full 23,000-position missingness decomposition (`17,940` numeric / `78.0%`, `3,160` explicit `null` / `13.7%`, `1,900` API/truncation/invalid failures / `8.3%`).
  - Complete 57-map format-recovery breakdown and strict-parser impact (21 dropped estimates across 5 models).
  - Cohort skew across 10-, 5-, and 3-repeat settings (`19/39`, `3/11`, `0/5` complete profiles; `5.1%`, `22.6%`, `63.6%` zero-SD cells).
- **Five pure-vector PDF figures** (`make_publication_figures.py` → `figures/overall/*.pdf`): `item_nulls_and_bounds.pdf`, `trait_distributions.pdf`, `agreement_vs_chance.pdf`, `stability_vs_gap.pdf`, and `all_model_coverage.pdf`.
- **Clean compilation**: `template.pdf` compiles to **11 pages** (**239 KB**, 0 raster images, 0 Overfull hboxes, 0 missing characters, 13 clickable external links) via `tectonic`. Reference [5] uses the official NeurIPS 2023 proceedings URL.

Core empirical totals remain unchanged from the frozen raw records:

- **55 distinct requested configurations**, 17 developer labels, 58 screened identities.
- 39 configurations with ten attempts, eleven with five, five with three (`460` attempts, `422` usable responses).
- **17,940 numeric ratings**, **3,160 explicit nulls**, **1,481 complete domain scores**.
- **178 eligible trait estimates across 47 configurations**; **22 complete profiles** (`20/22` place A/C/I above E; exceptions `Gemma 3 4B` and `Llama 3.2 1B`).
- **18/22** profiles preserve that pattern under ordinal dominance; **26/55** preserve it under 1 to 5 completion bounds (9 without complete profiles).
- **1,930** within-setting pair comparisons (`1,899` evaluable); 10-repeat 95% stability spans `61.3%` (A) to `74.0%` (ES).

## Key files

- `ipip50_comparison.md`, `template.tex`, `main.tex`, `template.pdf`: current ALL-10 manuscript and vector PDF.
- `make_publication_figures.py`, `figures/overall/*.pdf`: five pure-vector figures.
- `reviewer_upgrades.py`, `test_reviewer_upgrades.py`, `results/overall/reviewer_upgrades/`: chance-corrected agreement, recovery breakdown, missingness partition, and tests.
- `verify_all10.py`, `results/overall/all10_verification.json`: independent ALL-10 verification of text, tables, vector figures, log cleanliness, links, and PDF geometry.
- `build_tex.py`: Tectonic build script with booktabs tables, footnotesize captions below floats, and soft link colors.
- `supplement.html`, `supplement.md`, `results/overall/`: fourteen supplementary tables, full raw-data reconstructions, and request provenance (unchanged from ALL-9; frozen hashes verified).
- `archive/v15_pre_all10/`: preserved ALL-9 manuscript, scripts, and PDF. Historical ALL-9 audit records (`MULTI_PEER_REVIEW.md`, `COPYEDIT_NOTES.md`, `PUBLICATION_FACTCHECK.md`, `release/LLM_Personality_Research_ALL-9.zip`) remain intact.

## Reproduce ALL-10 offline (no API calls)

```bash
python3 -B -m unittest -v test_study test_recovery test_revision test_full_audit test_modern_io test_reader_review test_overall test_deeper_analysis test_completion_pilot test_closing_brace_recovery test_request_provenance test_reviewer_upgrades
python3 -B reviewer_upgrades.py
DYLD_LIBRARY_PATH="/opt/homebrew/opt/expat/lib${DYLD_LIBRARY_PATH:+:$DYLD_LIBRARY_PATH}" python3 -B make_publication_figures.py
python3 -B build_tex.py --compile
python3 -B verify_all10.py
python3 -B inspect_pdf.py
python3 -B verify_deeper_analysis.py
python3 -B verify_request_provenance.py
```

## Separate unfinished instruction pilot

The original 460-attempt comparison has 603 generation-request records and a conservative cost baseline of about **$0.94232365461**. The separate instruction-framing pilot remains at **43 of 45 planned main administrations** (two Step requests, `main-m55-C-03` and `main-m55-B-03`, remain unsent because `.env.router` lacks a working routing credential returning HTTP 401). It is archived separately and excluded from every result reported here. See `results/completion_pilot/progress.json`.
