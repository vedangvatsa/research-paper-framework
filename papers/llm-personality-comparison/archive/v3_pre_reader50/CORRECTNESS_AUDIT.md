# Current-model correctness audit

## Result and scope

The independent computational audit reproduces the modern cohort's **151 complete domain assessments and 31 reported model-trait estimates**. It found no numerical corrections needed to those estimates. Literature and prose review strengthened the interpretation of missingness, item keying, and study comparability. A successful audit establishes consistency within the checked records and calculations, not construct validity or human peer-review approval.

## Evidence chain

1. The stored fifty-item instrument matches the cached official-source extraction in `results/final_audit/official_questionnaire.html`, including wording, order, trait assignments, and polarity.
2. The modern frozen manifest and its eight collection/source/protocol hashes match. All 55 scheduled main units exist, with five attempts per configuration and one unit per model per block.
3. All 75 modern-phase attempt records are linked or explicitly classified as review calls. Identities, payload hashes, chronology, retry eligibility, and unchanged main configurations are checked. Setup and review responses never enter personality estimates.
4. A separate literal reader agrees with all 54 valid main responses. It preserves 2,035 numeric ratings and 665 nulls; it does not execute model output or infer missing answers.
5. A separately transcribed scoring key and exact fractions reproduce complete-domain scores, means, and sample SDs. All reported traits satisfy the frozen minimum of three complete assessments.
6. Independent checks reproduce coverage, observed ranges, complete item patterns, conditional numeric/applicability agreement, positive/negative-key diagnostics, item missingness, panel medians/quartiles, ceiling counts, threshold rosters, and item decomposition.
7. Both quantitative manuscript tables match checked calculations. The PDF audit verifies 55 coverage values plus 35 panel-summary values, both embedded images against source pixels, all eleven reference links, and page boundaries.
8. Decimal arithmetic reconstructs request reservations, token/rate valuations, reported receipts, justified quota adjustments, and cumulative totals. The matching Desktop PDF is verified by SHA-256.

The executable entry point is `python3 -B verify_modern.py --pdf`. Its full report is `results/modern/verification.json`; financial detail is in `results/modern/budget_verification.json`. Publication aliases are checked with `python3 -B publish_modern.py --verify`.

## Verified current quantities

| Quantity | Value |
|---|---:|
| Screened configurations | 12 |
| Main-tested configurations / developers | 11 / 8 |
| Main questionnaire outcomes | 55 |
| Interpretable response sets | 54 |
| Numeric ratings / explicit nulls | 2,035 / 665 |
| Complete domain assessments, including below-threshold traits | 151 |
| Reported trait estimates | 31 |
| Models with all five reported traits | 3 |
| Modern-phase request records | 75 |
| Main / setup / review request records | 58 / 13 / 4 |
| Final PDF pages / tables / figures | 11 / 3 / 2 |
| Cumulative unreconciled conservative ledger | $0.82372948881 |
| Cumulative account-reconciled valuation | $0.78537865 |

The eleven-page PDF hash is `0bf9390b34c25e8d326760a83725aa0d4ccb9496dce8fdda123d59bcfa949dae`. The verified manuscript hash is `a32ceb784bfabbacef398f444b987b861e36e60b4a2552943cdab2af589bfa2f`.

## Preservation and remaining limits

The old eighteen-model report is in `archive/v2/publication_exports/CORRECTNESS_AUDIT.md`. `full_audit.py --pdf` now targets the archived revision-v2 manuscript/PDF and archived aliases. Its independent historical audit still reproduces 390 main outcomes and 1,274 domain assessments. Modern and historical results are not pooled.

Thirty-nine tests pass, including known-answer scoring, corrupted values, duplicate IDs, nested alternatives, truncation, null/boolean separation, budget reservations, idempotent resumption, final-answer extraction, and Google token accounting. Source content notes and the A-J review appear in `literature/REVIEW_NOTES.md` and `DRAFT_REVIEW.md`.

The study cannot establish missing counterfactual ratings, prompt-invariant personality, temporal reliability, human psychological properties, causal training effects, or downstream task usefulness. Direct-provider invoices and hidden generation behavior are not independently verified. Reproduction of arithmetic does not resolve those measurement and design limits.
