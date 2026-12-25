# A Comparison of LLM Personality Profiles

**Vedang Ratan Vatsa**  
[veda.ng](https://veda.ng)

## Current publication, ALL-8

This version incorporates five simulated peer-review perspectives covering measurement, statistics, experimental design, reproducibility, and writing. `MULTI_PEER_REVIEW.md` records the findings, revisions, and open questions. Methods now states the comparison unit, weighting, applicability-agreement definition, and resource-based repeat allocation more precisely. New Table S14 discloses recorded API services, routing, service-tier requests, and collection windows. The abstract stays focused on findings.

`REPRODUCING.md` and `requirements-reproduce.txt` give the tested environment and installation route. The preceding filler edit and its exact word counts remain documented in `COPYEDIT_NOTES.md` and tied to the archived ALL-7 text.

The numerical findings are unchanged. The preceding source audit checked all fifty items against the official questionnaire/key and all 55 requested identities against the public catalog. `PUBLICATION_FACTCHECK.md` preserves that ALL-5 audit; its source snapshot is reverified for the current manuscript.

The ALL-4 parsing correction is retained. Two normally finished Llama 3.2 1B replies contained all fifty original item IDs and ratings but lacked the final closing brace. A narrow offline wrapper and an independent raw-token reader recover those complete values without supplying an answer. The corrected count remains **422 usable responses from 460 planned attempts**, rather than 420. See `RESPONSE_CORRECTION.md` for the complete before/after record.

- **55 distinct requested configurations**, 17 developer labels, 58 screened identities.
- 39 configurations with ten attempts, eleven with five, five with three.
- **17,940 numeric ratings**, 3,160 explicit nulls, and **1,481 complete domain scores**.
- **178 eligible trait estimates across 47 configurations**; **22 complete profiles**.
- Twenty complete profiles have A/C/I means above E. Gemma 3 4B and Llama 3.2 1B are the exceptions.
- Eighteen of 22 profiles preserve that pattern under every increasing recoding of the observed keyed categories.
- Fourteen shared items across 53 configurations; 186 strict agreement-order reversals relative to own-item support.
- 1,930 within-setting three-score pair comparisons. The ten-repeat group's 95% stability shares range from 61.3% to 74.0%; these are finite-data frequencies, not confidence levels.
- Twenty-six configurations preserve the broad direction under hypothetical 1-5 completion bounds, including nine without complete profiles.

The remaining 38 excluded outcomes are 23 rate-limit responses, one service-unavailable error, nine token-limited outputs, three replies missing item 2, one reply containing out-of-range ratings, and one interrupted request without a saved response. These remain in the denominator. A usable map may contain explicit nulls; it need not yield all five numeric trait scores.

The paper uses plain-language explanations and concrete examples. Its author block has the name and clickable website on separate lines. The running header and rule are absent. The full 55-model chart is in Appendix A, and mathematical sensitivity definitions remain in the supplement.

## Read and publish

- `ipip50_comparison.md`, `template.pdf`, `manuscript.html`: current manuscript.
- `supplement.html`, `supplement.md`: fourteen tables, every eligible score, full roster/settings, request provenance, exact prompt, and formal sensitivity methods.
- `results/overall/`: canonical corrected analysis; `results/current_manifest.json` hashes the top-level aliases.
- `results/overall/exclusion_audit/`, `response_repair_verification.json`, `RESPONSE_CORRECTION.md`: individual exclusion reasons and the two recovered maps.
- `MULTI_PEER_REVIEW.md`, `FACT_CHECK.md`, `SENTENCE_AUDIT.md`, `DRAFT_REVIEW.md`, `CORRECTNESS_AUDIT.md`: current evidence and review scope. `COPYEDIT_NOTES.md`, `REVIEWER_REPORT.md`, and `PUBLICATION_FACTCHECK.md` preserve earlier reviews.
- `request_provenance.csv`, `request_provenance_summary.json`, `request_provenance_verification.json` under `results/overall/`: all 500 main request records, including retries, summarized over 55 configurations and independently checked.
- `results/factcheck_all5/`, `literature/factcheck_all5/`: fresh primary evidence, metadata/instrument checks, API-label provenance, and independent partial-pilot integrity audit.
- `DATA_DICTIONARY.md`, `overall_protocol.md`, `closing_brace_recovery_protocol.md`: definitions, reporting choices, and retrospective correction policy.
- `release/LLM_Personality_Research_ALL-8.zip`: checked companion package, without credentials.

The publication export in `Downloads/Paper to publish/LLM_Personality_Research_ALL-8/` includes the PDF, supplement, latest multi-perspective review, copyedit notes, and preceding reviewer report at the top level, with the source tree underneath `papers/llm-personality-comparison/`. `README_PUBLISH.md` explains its contents. Earlier publication folders remain separate. A public persistent repository identifier has not been assigned.

## Reproduce without inference purchases

Install the tested dependencies as described in `REPRODUCING.md`, then run from this paper directory:

```bash
python3 -B -m unittest -v test_study test_recovery test_revision test_full_audit test_modern_io test_reader_review test_overall test_deeper_analysis test_completion_pilot test_closing_brace_recovery test_request_provenance
DYLD_LIBRARY_PATH="/opt/homebrew/opt/expat/lib${DYLD_LIBRARY_PATH:+:$DYLD_LIBRARY_PATH}" python3 -B analyze_overall.py --figure
python3 -B overall_details.py
python3 -B request_provenance.py
python3 -B verify_request_provenance.py
python3 -B audit_test_participation.py
python3 -B deeper_analysis.py
python3 -B verify_deeper_analysis.py
python3 -B verify_response_repair.py
python3 -B audit_unusable_responses.py --quiet
python3 -B prepare_reader_edit.py
python3 -B completion_progress.py
python3 -B audit_pilot_integrity.py
python3 -B verify_publication_sources.py
python3 -B generate_overall_supplement.py
python3 -B audit_copyedit.py --manuscript archive/v13_pre_multi_review/ipip50_comparison.md
python3 -B audit_multi_review.py
python3 -B verify_overall.py --paper
python3 -B audit_overall_paper.py
python3 -B build_tex.py --compile
python3 -B inspect_pdf.py
python3 -B verify_overall.py --pdf
python3 -B publish_overall.py
python3 -B publish_overall.py --verify
python3 -B build_research_package.py --smoke-test
```

Other environments may omit the Expat library override. Python 3, Pandoc, and PyMuPDF support analysis/HTML/PDF verification; NumPy and Matplotlib regenerate charts; Tectonic and the included sibling ICLR style rebuild the PDF. Do not run collection scripts as part of reproduction. `--record-review` on the prose auditor records an actual completed reading after edits; it is not needed for ordinary reproduction.

The independent verifiers reconstruct raw literal values, exact rational scores, coverage, support analyses, all displayed tables, and current image pixels. The publication checks also match the requested title across current Markdown/README/HTML and the PDF title page/metadata, plus the author website, separate author lines, absent email, thirteen external links including twelve references, and page geometry. The package test extracts into a fresh directory without credentials, disables Python networking, reproduces the data, source checks, pilot integrity checks, and supplement, and compares regenerated bytes.

To create a new publication folder, add `--export-parent "/Users/vedang/Downloads/Paper to publish"` to the package command. The exporter refuses to overwrite an existing version folder. The Desktop PDF could not be updated because macOS denied access; it is not the current verified publication copy. The separate `audit_publication_provenance.py --export PATH` command checks an existing export against its own manifest and records which version was inspected. Its default remains the preserved ALL-4 folder audited before this revision.

## Separate unfinished instruction pilot

The original 460-attempt comparison has 603 generation-request records and a conservative cost baseline of about **$0.94232365461**. The user subsequently authorized **up to $1 additional** inference, giving a cumulative ceiling of about **$1.94232365461**.

The separate pilot has **43 of 45 planned main administrations recorded**, including one network-failed outcome. Two Step requests remain unsent because the current routing key returns HTTP 401. All three initially setup-only candidates passed the pilot's setup and entered its main schedule, but the pilot is not finished or included in this manuscript's findings. Its 51 request records currently account for **$0.285703614425** conservatively, or about **$1.228027269035 cumulative**. See `results/completion_pilot/progress.json`. Unknown costs retain reservations; invoices are not verified.

## History and credentials

Earlier source/results are preserved in `archive/v1/` through `archive/v13_pre_multi_review/`; previous ZIPs remain separate. The original raw records and frozen collection/parser code were not edited. Current analysis adds `closing_brace_recovery.py` and an independent reader rather than altering historical modules. Historical checks retain their former scope, title, and numbers; current reproduction uses the commands above.

The earlier fifty simulated reader perspectives are recorded in `READER_REVIEW_50.md` and `reviews/reader50/`. They are not independent human reviews of ALL-8. The five current perspectives are also simulated and applied by one agent. The private owner-only `.env` and `.env.router` files are excluded from packages and publication exports, whose payloads are scanned for local credential values.
