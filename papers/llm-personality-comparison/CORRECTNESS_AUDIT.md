# Computational and publication audit, ALL-9

ALL-9 changes only the manuscript's abstract. `audit_abstract_edit.py` verifies the retained headline findings, removal of the named example and untested-outcome sentence, and byte-identical body/references against archived ALL-8. Earlier reviewer records remain tied to their original versions.

ALL-8 adds raw-request provenance disclosure and its independently implemented verifier. The 55-row Table S14 covers 500 main request records, including retries. Synthetic tests check timezone normalization/order, missing provider labels, and rejection of a falsely fixed routing claim. The existing numerical analyses remain the reference for scores and sensitivity results. `audit_multi_review.py` binds the current review to its exact text; the historical copyedit check runs against the archived ALL-7 manuscript. The package includes direct-library pins and tested tool versions, with installation/reproduction scope stated in `REPRODUCING.md`.

ALL-7 is a prose revision. `audit_copyedit.py` binds the completed copyedit to the archived baseline and current manuscript hashes, records word counts, and checks table/bibliographic/figure-path and numeric conservation. Independent raw-data verification remains the basis for quantitative claims. `COPYEDIT_NOTES.md` records what was removed and the retained source scope.

ALL-6 updates the title and interpretation in response to reviewer findings, without changing scientific CSVs, figures, raw records, or scoring. The paper auditor checks the newly explicit selection and stability denominators. Publication verification checks the exact requested title in the manuscript, README, HTML pages, PDF title page, and PDF metadata. `REVIEWER_REPORT.md` records the review's scope and open questions.

## Current data chain

The main verification route is `analyze_overall.py`, `overall_details.py`, `deeper_analysis.py`, `verify_deeper_analysis.py`, `verify_response_repair.py`, `audit_unusable_responses.py`, `generate_overall_supplement.py`, `verify_overall.py`, and `audit_overall_paper.py`. The README gives the ordered commands. No inference is purchased by that route.

ALL-5 adds `verify_publication_sources.py` for fresh source/extract, official instrument, and bibliography checks, and `audit_pilot_integrity.py` for the unfinished pilot's retained records. `audit_publication_provenance.py` separately verified all 2,030 manifest entries in the preserved ALL-4 export and all 55 requested model labels against a fresh catalog. These checks support the content review in `PUBLICATION_FACTCHECK.md`. Scientific quantities are unchanged from ALL-4.

The correction adds exactly two complete literal maps with one missing final brace. It preserves all 100 explicitly supplied ratings, checks original text against the pre-correction audit, and confirms all 22,900 other scheduled item records are unchanged. Frozen raw collection records, `scoring.py`, `recovery.py`, `validated_recovery.py`, and `independent_reader.py` remain untouched. The new production wrapper and independent streaming reader are separate modules.

Independent reconstruction now checks 422 usable outcomes, 23,000 scheduled item positions, 2,300 domain slots, 1,481 complete scores, all 275 diagnostic cells, and 178 eligible estimates. It checks exact means, sample SDs, coverage, extrema, inclusive quartiles, shared support, strict-reader sensitivity, and all displayed values. The deeper verifier checks 275 bounds, 66 ordinal contrasts, 110 polarity cells, and 1,930 model/domain pair comparisons. Polarity medians retain exact fractions before serialization.

## Historical and current cost scope

Original comparison accounting covers its 603 setup/main/retry/editorial request records exactly once and yields approximately $0.94232365461. The later instruction pilot has 51 additional records and a conservative ledger of $0.285703614425, including the reserved unknown network failure. Its two remaining requests were stopped before sending. The current cumulative ledger is about $1.228027269035 under the later additional-dollar authorization. Direct invoices are not verified, and unknown costs remain reserved.

## Paper, copy, and reproduction checks

The current manuscript hash is linked to a sentence-level evidence review. Named empirical claims and source integrity are checked separately. Main tables/figures and the supplement are regenerated from the corrected data. The author name and linked `veda.ng` must be on separate lines in the PDF; the old email must be absent. The PDF also checks signed numeric table values, both current image pixel maps, twelve reference URLs, the author URL, page boundaries, no header text/rule, and no overflow or missing glyphs.

The package excludes private credential files and scans every payload for local credential values. A fresh extraction without credentials and with Python networking disabled reproduces the analyses and supplement and compares generated bytes. The publication-folder exporter verifies file hashes after extraction, adds clear top-level PDF/supplement copies, scans the copy again, and records an export manifest. It refuses to overwrite an existing version folder.

The unfinished pilot's retained source hashes, requests, literal readings, retry/schedule, and accounting passed an independent integrity audit. It has not received a final condition-effect analysis. Nothing in these checks establishes hidden model weights, behavioral validity, representative sampling, human percentiles, calibrated latent traits, or independent human peer review. Earlier versions retain their historical results and checks in the archive.
