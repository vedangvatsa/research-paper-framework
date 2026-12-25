#!/usr/bin/env python3
"""Check prose claims and preserve a sentence-level, version-locked evidence map.

The explicit --record-review operation records the agent's completed reading of
the text. It is not a substitute for that reading or independent human review.
"""

import argparse
import hashlib
import itertools
import json
import re
from collections import Counter

from api_support import ROOT, now, write_json
from audit_modern_details import display
from full_audit import TRAITS, check
from overall_details import OUT, rows
from release_version import RELEASE_VERSION

# Each prose paragraph/caption has an explicit evidence route and claim scope.
# Interpretations and future-work sentences are identified rather than passed
# off as quantities established by the arithmetic verifier.
EVIDENCE = [
    ("This study compares personality", "Measured-findings abstract", "55 configurations; selected 22 complete profiles and 20/22 scored pattern; recorded stable/reversing orderings; trait-coverage gaps; abstract_edit.json records removal of examples and untested-outcome commentary"),
    ("The comparison covers", "Model selection and scope", "original five-batch manifests; 55 model configurations and 17 developer labels; Appendix A/S3"),
    ("Initial screening covered", "Historical setup scope", "58 screened identities for the original comparison; setup records distinguish m37 service/length failures, m47 quota, m55 truncation; later pilot is separate"),
    ("Numeric agreement averages", "Metric in plain language", "equal-item unordered-pair metric, not a probability of the next response; separate numeric/null agreement; formal definition in supplement"),
    ("The first check compares", "Finite-data comparison method", "exhaustive three-score subsets within settings; full-mean ties/degenerate pairs excluded from stability summaries, subset ties retained in denominator; no confidence-level interpretation"),
    ("The second check changes", "Ordinal sensitivity in plain language", "observed category distributions on joint-complete responses; formal CDF criterion/expectation identity retained in supplement"),
    ("The third check calculates", "Hypothetical limits and exploratory status", "completion_bounds.csv bounds the all-planned-position mean, distinct from conditional complete-domain estimates; no imputation or latent numeric answer; retrospective protocol"),
    ("Appendix A shows", "Response coverage", "coverage.csv and all_profiles.csv; usable maps versus eligible domains"),
    ("In 20 of", "Matched-profile findings", "20/22 pattern and same result on joint-complete responses; m23 and m26 exceptions"),
    ("Changing the spacing", "Ordinal sensitivity findings", "18/22 category-order invariance; m23/m26/m35/m40 exceptions; exact independent CDF/survival checks"),
    ("The groups in Figure", "Setting composition", "setting_summary.csv; different model sets prevent a causal setting-effect interpretation"),
    ("Among the 22 complete-profile", "Orientation diagnostic", "polarity_summary.csv; twelve models and median paired A difference 0.18; ES/I differences -0.03; no randomized wording effect"),
    ("Gemini 3.5 Flash-Lite's", "Illustrative unstable ordering", "m46/m52 Extraversion means differ by 0.06; 60 strict higher and 40 lower comparisons among 100 observed subset pairs"),
    ("Qwen3.8 Max Prime's", "Illustrative stable orderings", "m50/m52 E and m23/m24 E/C directions persist in every subset comparison; full pair list remains in supplement"),
    ("Across the ten-repeat", "Complete stability analysis", "stability_summary.csv; A 284/463=61.3%, ES 279/377=74.0% at the descriptive 95% rule; all 1930 pair records retained; n=3 degeneracy excluded"),
    ("Allowing each missing", "Completion-bound interpretation", "26 guaranteed patterns including nine partial profiles; other cases may be contrary or inconclusive; all 55 calculated"),
    ("Kimi K3 qualified", "Concrete bound example", "m56 completion bounds: E 2.77-3.17, A/C/I lower limits 4.33/4.03/4.53; primary eligibility remains I only"),
    ("Claude Opus 5.5 had", "Concrete unresolved comparison", "m53 E bounds 2.80-3.60 and C 3.30-4.50 overlap; exact zero SD in eligible traits does not fill missing domains"),
    ("Across all 55 configurations", "Trait-specific uncertainty", "equal-model median bound widths 1.12/0.80/0.00; I coverage 46 models; no intelligence/validity interpretation"),
    ("The twenty-of-22", "Selected-subset interpretation and literature comparison", "22/55=40% have complete profiles; 20/22 pattern conditional on response support; cross-domain coded ratings not latent trait comparisons; Bodroza article"),
    ("Zero observed SD", "Finite-data and separate-assumption limits", "zero observed variation does not determine future behavior; subset frequencies are not predictive probabilities; bounds and ordinal recoding test separate assumptions, not simultaneous invariance"),
    ("Missing answers require", "Separate sensitivity assumptions", "Kimi/Opus examples; completion bounds and recoding test different assumptions; no joint guarantee asserted"),
    ("Human-oriented wording", "Unmeasured explanation and literature context", "null concentration plus fixed prompt in completed comparison; sources 6/8; instruction pilot not in reported results"),
    ("The sample was selected", "Design limits and further work", "purposive panel, varying settings/repeats, fixed English item order, retrospective analyses; sources 9/10"),
    ("The questionnaire revealed", "Plain-language conclusion", "55-configuration comparison; 20/22 mean ordering, with ordinal and completion sensitivity and exceptions"),
    ("Some between-model differences", "Plain-language conclusion and scope", "pair-specific observed subset reversals, not a general model ranking; missing-answer limits; behavior not tested"),
    ("The figure lists all", "Appendix roster description", "coverage.csv contains every one of the 55 initial main-tested configurations, including eight without eligible traits"),
    ("Equal-repeat analysis", "Exploratory finite-data method", "overall_protocol.md deeper-analysis plan; all complete-score triples; within-setting Cartesian comparisons; no inference probability interpretation"),
    ("An ordinal check", "Mathematical sensitivity property", "empirical CDF definition; telescoping expectation identity for finite ordered categories; dominates function and monotone-recoding counterexample tests"),
    ("Missing-answer bounds", "Assumption and deduction", "known keyed sum plus unknown categories bounded by 1 and 5; all planned positions; no imputed observations; joint-complete polarity diagnostics"),
    ("The ordinal check", "Observed ordinal sensitivity", "deep/ordinal_profiles.csv; independent survival-function verification; 18 models pass all three contrasts, exceptions m23/m35/m40"),
    ("Favorable scores did", "Item-orientation result and interpretation", "deep/polarity_models.csv and polarity_summary.csv; joint-complete model-weighted contrasts; wording/content confounding stated"),
    ("Table 4 tests", "Finite-data ordering sensitivity", "deep/stability_summary.csv; all three-score combinations; independently enumerated rational subset pairs"),
    ("**Table 4.", "Comparison-example table definition", "deep/stability_examples.md; signs and reversal counts checked against independent pair_stability.csv; full 1930-pair analysis retained"),
    ("Named contrasts show", "Computed stable and unstable examples", "deep/pair_stability.csv: m23/m24 E and C, m50/m52 E, m46/m52 E; full pair list retained"),
    ("Across all settings", "Analysis coverage and degeneracy", "1,799 pair rows; n=3 has only one three-score subset; no evidence of future stability inferred"),
    ("The bounds separate", "Bounded-completion result", "deep/bounded_directions.csv; 26 guaranteed patterns including nine partial profiles; other results inconclusive or contrary, not uniformly negative"),
    ("Kimi K3 illustrates", "Numerical completion examples", "deep/completion_bounds.csv for m56 and m53; main eligibility remains conditional and separate"),
    ("Coverage limits differed", "Observed answerability and scope", "median widths across all 55 in deep/completion_bounds.csv; 45 eligible I estimates; answerability is not validity or intelligence"),
    ("The strongest result", "Interpretation and literature comparison", "18 ordinal profiles; three named exceptions; Bodroza model-specific human-norm results; no cross-instrument score equivalence"),
    ("Fine distinctions need", "Interpretation of subset stability", "observed m46/m52 reversal count and stable named contrasts; no future-call probability asserted"),
    ("Incomplete profiles contain", "Interpretation of different sensitivities", "bounded-completion and ordinal-recoding analyses address separate assumptions; no simultaneous robustness or latent trait claim"),
    ("Item content is central", "Interpretation and validity boundary", "null concentration, polarity diagnostics, I coverage, and sources 6/8; no behavioral validation"),
    ("Detailed rankings received", "Conclusion and measurement recommendation", "Sections 4.6-4.7 and stated assumptions; conditional future behavioral testing"),
    ("This study compares how", "Empirical summary and scope", "results/overall/summary.json; details.json; independent verification.json; body Sections 4-5"),
    ("Language models can", "Motivation and alternative explanations", "references 4-8; published item meanings; fixed assistant-self prompt; no mechanism asserted"),
    ("Earlier studies elicited", "External evidence and interpretation", "literature/REVIEW_NOTES.md; primary methods/results for references 4-8"),
    ("This study compares 55", "Study question and design", "all five frozen main schedules; overall_protocol.md; model_configurations.csv"),
    ("The study compares profiles", "Contribution and structure", "Sections 2-6; paired profile/coverage and sensitivity analyses; no novelty or priority assertion"),
    ("This selective narrative", "Review scope", "literature/REVIEW_NOTES.md search/selection record"),
    ("Miotto,", "External empirical study", "literature/sources/miotto_2022.txt sections 2-3, including response-memory HVS condition; prior factual audit F02"),
    ("Jiang et al.", "External empirical study and design contrast", "literature/sources/jiang_2023.txt MPI construction and prompting; data/instrument.json; shared prompt"),
    ("IPIP-50 provides", "Instrument definition and scope", "official IPIP pages 1-3; literature/factcheck/ipip_key.txt; data/instrument.json"),
    ("Shu et al.", "External empirical study and interpretation", "literature/sources/shu_2024.txt sections 2-3 and perturbation results; prior factual audit F03"),
    ("Bodroža et al.", "External empirical study and design contrast", "literature/factcheck/bodroza_article.txt methods 2.1-2.3; prior factual audit F04"),
    ("Serapio-García et al.", "External empirical study and inference boundary", "literature/factcheck/serapio_garcia_article.txt Methods and Discussion; prior factual audit F05"),
    ("InCharacter evaluates", "External empirical study", "literature/sources/incharacter_2024.txt introduction and section 3; prior factual audit F06"),
    ("TRAIT contains", "External empirical study", "literature/sources/trait_2025.txt abstract and sections 2-3; hypothetical rather than deployed behavior"),
    ("Ma et al.'s", "External preprint and construct contrast", "literature/sources/csi_2025.txt sections 3.1-3.4; literature/factcheck/csi_metadata.txt"),
    ("**Table 1.", "Literature comparison caption", "same eight primary texts; final row checked against overall settings"),
    ("The purposive panel", "Sampling and scope", "results/overall/candidates.csv; model_settings.json; planning/overall/aa_models.txt and aa_sources.json; frontier_protocol.md"),
    ("Of 58 screened", "Admission/exclusion facts", "three setup-only candidates; setup attempts for m37/m47/m55; frontier_protocol.md and admissions; no score-based admission"),
    ("All fifty English", "Administered procedure", "frozen prompts and actual main requests; official questionnaire snapshot; verify_overall.py"),
    ("The study used three", "Submitted settings", "results/overall/model_configurations.csv and actual request verification; details.json controls"),
    ("The ten- and five-repeat", "Scheduling and retrospective disclosure", "frozen schedules; collect.py, collect_modern.py, collect_frontier.py; overall_protocol.md"),
    ("A usable questionnaire", "Parsing rule", "frozen scoring.py/validated_recovery.py/independent_reader.py plus narrow closing_brace_recovery.py and independent closing_brace_reader.py; response_repair_verification.json"),
    ("The published key", "Scoring rule", "official IPIP key and scoring pages; independent exact_scores; known-answer tests"),
    ("A domain was scored", "Metric and assumption", "scoring.py; exact_scores; explicit equal-spacing assumption, not psychometric calibration"),
    ("Each model-domain", "Reporting choice and scope", "overall_protocol.md; analyze_overall.cutoff; threshold-floor tests; archived historical whole-profile rule"),
    ("For each reported", "Summary definitions", "reported_profiles.csv; domain_summary.csv; inclusive quartiles; sample SD; Supplement S1"),
    ("Numeric agreement is", "Metric definition", "equal-item pair arithmetic in analyze_overall.py and independently in verify_overall.py; test_overall.py"),
    ("Exploratory checks", "Analysis choices", "overall_protocol.md; joint_complete_profiles.csv; common_item_agreement.csv; coverage_sensitivity.csv; setting_summary.csv"),
    ("The 460 main attempts", "Empirical accounting", "administrations.csv and terminal raw records; independently reconstructed totals"),
    ("The usable responses", "Empirical accounting", "item_ratings.csv; domain_scores.csv; reported_profiles.csv; independent totals"),
    ("**Table 2.", "Accounting caption", "overview_table.md; main-only schedule selection and complete-map definition"),
    ("Figure 1 shows", "Coverage observations", "coverage.csv; eligibility verified from independent raw reader; all_model_coverage.png"),
    ("Non-applicable marks", "Observed missingness and consequence of scoring", "item_missingness.csv; raw null counts; complete-ten-item rule; no psychological reason inferred"),
    ("![All 55", "Figure encoding", "analyze_overall.plots; coverage.csv; all_model_coverage.png; Supplement S4"),
    ("Within 20", "Matched-profile result and sensitivity", "all_profiles.csv; joint_complete_profiles.csv; exact independent comparisons; Gemma 3 4B exception"),
    ("Table 3 shows", "Domain distributions", "domain_summary.csv; reported_profiles.csv; models differ by trait; no latent cross-domain scale assertion"),
    ("**Table 3.", "Summary caption", "domain_summary.csv; equal-model inclusive quartiles and median sample SD"),
    ("The composition of", "Stratified result and confounding", "setting_summary.csv; fixed model-to-setting allocation; no intervention comparison"),
    ("![Distribution of all", "Figure encoding", "analyze_overall.plots; reported_profiles.csv; trait_distributions.png; Supplement S1"),
    ("Gemma 3 4B and Gemma", "Observed family contrast", "m23/m24/m25 exact means, n, controls, and recovery; descriptive not causal size comparison"),
    ("The three complete profiles", "Matched-setting comparison", "m46/m50/m52 exact domain means and n=5; reported_profiles.csv"),
    ("Claude Sonnet 5.5 and Claude", "Observed means and dispersion", "m44/m53/m58 exact profiles, zero SD before rounding, and complete-domain counts"),
    ("Numeric agreement ranged", "Repeated-answer observations", "item_agreement.csv; all fifty repeated items for 22 full-profile models; exact pair counts"),
    ("Fourteen items had", "Common-support sensitivity", "details.json; common_item_agreement.csv; independent enumeration of 53 choose 2 pairs, excluding ties"),
    ("GPT-6 Luna marked", "Numeric/null response patterns", "raw maps for m42/m54; coverage.csv; independent applicability agreement"),
    ("Fifty-four of the 295", "Ceiling observations and deduction", "eligible domain scores; independent ceiling counts; official polarity key, especially 2 positive/8 negative ES items"),
    ("Requiring complete domains", "Threshold sensitivity", "coverage_sensitivity.csv at 0.5 and 1.0; equal-model medians and unchanged observations"),
    ("Strict parsing without", "Recovery sensitivity", "strict_n/strict_mean in all_profiles.csv; literal-reader equivalence; format recovery flags"),
    ("The dominant complete-profile", "Interpretation and external comparison", "20/21 result; Gemma exception; Bodroža model-specific prosociality results; no score equivalence asserted"),
    ("Coverage changes", "Selection interpretation", "21 full profiles; 46 with any score; conditional complete-domain estimand; null concentration; unmeasured explanations remain alternatives"),
    ("Repeatability adds", "Interpretation and validity boundary", "common-support/ceiling results; Shu perturbations and Serapio-García validation design; no behavior measurement here"),
    ("The panel is purposive", "Design limitations", "actual panel, fixed prompt/order, repeat counts, retrospective protocol; no measurement of training exposure or hidden instructions"),
    ("A useful next test", "Proposed future study", "not an observed result; designs motivated by references 9-10 and present coverage sensitivity"),
    ("Across 55 configurations", "Conclusion from results", "Sections 4.1-4.5; independently verified totals, matched-profile exception, agreement and coverage"),
    ("The full comparison", "Conclusion and open question", "conditional estimand and limitations in Section 5; behavior remains untested"),
    ("The accompanying research", "Artifact availability and disclosure", "current research package contents, supplement tables, retained data/code, and actual AI-assisted workflow"),
]


def load(path):
    return json.loads(path.read_text())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--record-review", action="store_true", help="Record the completed agent reading and evidence disposition for this exact text")
    args = parser.parse_args()
    paper = (ROOT / "ipip50_comparison.md").read_text()
    digest = hashlib.sha256(paper.encode()).hexdigest()
    summary, details = load(OUT / "summary.json"), load(OUT / "details.json")
    verification = load(OUT / "verification.json")
    check(verification["manuscript_sha256"] == digest, "Run verify_overall.py --paper for this text first")
    assertions = []

    def assertion(name, condition, evidence):
        check(condition, name)
        assertions.append({"claim": name, "evidence": evidence, "result": "passed"})

    def contains(text, evidence):
        assertion("Printed claim: " + text, text in paper, evidence)

    assertion("Overall counts and response statuses", (summary["main_configurations"], len(summary["developer_labels"]), summary["screened_configurations"], summary["main_attempts"], summary["usable_sets"], summary["numeric_ratings"], summary["null_ratings"], summary["complete_domain_scores"], summary["reported_trait_estimates"], summary["reported_domain_scores"], summary["complete_profiles"], summary["models_with_any_estimate"]) == (55, 17, 58, 460, 422, 17940, 3160, 1481, 178, 1377, 22, 47), "verify_overall.py independent raw reconstruction after documented two-map correction")
    assertion("All failure categories retained", summary["statuses"] == {"valid": 422, "truncated": 9, "http_error": 24, "interrupted_unknown": 1, "ambiguous_or_invalid": 4}, "administrations.csv and raw terminal statuses")
    contains(f'{summary["usable_sets"]} usable questionnaire responses ({display(100 * summary["usable_sets"] / summary["main_attempts"], 1)}%)', "Independent response counts")
    contains(f'{summary["numeric_ratings"]:,} numeric ratings and {summary["null_ratings"]:,} non-applicable marks, or {display(100 * summary["null_ratings"] / (50 * summary["usable_sets"]), 1)}%', "Returned item positions, excluding failed maps")
    coverage = {r["model_id"]: r for r in rows("coverage.csv")}
    profiles = {(r["model_id"], r["trait"]): r for r in rows("all_profiles.csv")}
    for mid in ("m41", "m43", "m51", "m56"):
        assertion(mid + " qualifies only for Intellect", [t for t in TRAITS if profiles[(mid, t)]["eligible"] == "True"] == [TRAITS[4]], "all_profiles.csv")
    for mid in ("m44", "m53", "m45", "m57"):
        assertion(mid + " qualifies in A/ES/I", [t for t in TRAITS if profiles[(mid, t)]["eligible"] == "True"] == [TRAITS[i] for i in (1, 3, 4)], "all_profiles.csv")
    assertion("MiMo and Luna have usable maps but no eligible trait", all(int(coverage[mid]["valid_sets"]) and coverage[mid]["eligible_traits"] == "0" for mid in ("m42", "m54")), "coverage.csv")
    missing = {int(r["item"]): r for r in rows("item_missingness.csv")}
    for item, n in ((8, 181), (28, 175), (1, 141), (31, 138)):
        assertion("Missingness count for item " + str(item), int(missing[item]["nulls"]) == n, "raw explicit nulls")
        contains(f'{display(100 * n / summary["usable_sets"], 1)}%', "Item " + str(item) + " null share")
    assertion("Same matched-profile pattern on joint-complete maps", summary["complete_profile_pattern_count"] == summary["joint_complete_pattern_count"] == 20 and summary["complete_profiles"] == summary["joint_complete_models"] == 22, "independent exact domain reconstruction")
    named = {"m23": {0: "3.49", 2: "2.82"}, "m24": {0: "1.56", 2: "4.68"}, "m26": {0: "3.26", 2: "3.15", 3: "2.17"},
             "m50": {0: "3.20", 3: "4.46"}, "m46": {0: "2.44", 3: "5.00"}, "m52": {0: "2.38", 3: "3.90"},
             "m44": {1: "4.50", 3: "4.70", 4: "4.50"}, "m53": {1: "4.50", 3: "4.40", 4: "4.20"}, "m58": {3: "5.00", 4: "5.00"}}
    for mid, traits in named.items():
        for index, expected in traits.items():
            assertion(mid + " named " + TRAITS[index] + " mean", display(profiles[(mid, TRAITS[index])]["mean"]) == expected, "independently verified reported profile")
    contains(f'a difference of {display(float(profiles[("m23", TRAITS[0])]["mean"]) - float(profiles[("m24", TRAITS[0])]["mean"]))} points', "Gemma gap calculated before rounding")
    assertion("Gemma assessment counts", all(profiles[(mid, t)]["n"] == "10" for mid in ("m23", "m24") for t in TRAITS) and [profiles[("m25", t)]["n"] for t in TRAITS] == ["5", "5", "0", "5", "5"], "complete-domain counts")
    assertion("Reported constant profiles", all(float(r["sd"]) == 0 for (mid, _), r in profiles.items() if mid in ("m44", "m53", "m58") and r["eligible"] == "True"), "unrounded sample SD")
    agreement = {r["model_id"]: r for r in rows("item_agreement.csv")}
    common = {r["model_id"]: r for r in rows("common_item_agreement.csv")}
    contains(f'{len(details["strict_pairwise_reversals"])} of the {len(common) * (len(common) - 1) // 2:,} possible model-pair orderings', "exact independent enumeration excluding ties")
    assertion("Common content and model support", len(common) == 53 and len(details["common_item_ids"]) == 14 and details["common_domain_counts"] == {TRAITS[0]: 3, TRAITS[1]: 2, TRAITS[2]: 3, TRAITS[4]: 6}, "common intersection")
    for mid, own, shared in (("m28", "58.8", "66.3"), ("m52", "60.8", "54.3")):
        assertion(mid + " own/common example", display(100 * float(agreement[mid]["numeric_agreement"]), 1) == own and display(100 * float(common[mid]["agreement"]), 1) == shared and agreement[mid]["repeated_numeric_items"] == "50", "independent equal-item pair fractions")
    assertion("Full-profile agreement endpoints", display(100 * float(agreement["m26"]["numeric_agreement"]), 1) == "25.5" and display(100 * float(agreement["m23"]["numeric_agreement"]), 1) == "96.7" and all(agreement[mid]["repeated_numeric_items"] == "50" for mid in summary["complete_profile_ids"]), "all fifty items share repeated support")
    assertion("Luna and MiMo all-null cases", coverage["m42"]["all_null_sets"] == "4" and coverage["m42"]["numeric_items"] == "36" and coverage["m54"]["all_null_sets"] == "1", "raw numeric/null maps")
    assertion("Applicability percentages", display(100 * float(agreement["m42"]["applicability_agreement"]), 1) == "71.2" and display(100 * float(agreement["m54"]["applicability_agreement"]), 1) == "34.7" and agreement["m42"]["numeric_agreement"] == "", "independent applicability fractions")
    domains = {r["trait"]: r for r in rows("domain_summary.csv")}
    for trait, n, total, percent in ((TRAITS[3], 54, 295, "18.3"), (TRAITS[2], 50, 208, "24.0"), (TRAITS[0], 0, 227, "0.0")):
        assertion(trait + " ceiling denominator", (int(domains[trait]["ceiling_scores"]), int(domains[trait]["domain_scores"])) == (n, total) and display(100 * n / total, 1) == percent, "eligible-assessment ceiling counts")
    assertion("Coverage and recovery sensitivity", details["coverage_threshold_totals"]["1"] == 112 and summary["strict_parser_reported_pairs"] == 157 and all(profiles[("m23", t)]["strict_n"] == "0" for t in TRAITS), "independent sensitivity verification")
    change = summary["strict_recovery_max_shared_mean_change"]
    assertion("Largest shared-eligibility recovery change", change["model"] == "MiniMax M2.5" and change["trait"] == TRAITS[4] and display(change["absolute_change"]) == "0.05", "strict versus recovered profile means")
    assertion("All generation seeds omitted", all(r["generation_seed"] == "Not requested" for r in rows("model_configurations.csv")), "actual main controls checked by supplement verifier")
    old = (ROOT / "archive/v6_pre_overall/ipip50_comparison.md").read_text()
    copyedit = load(OUT / "copyedit_review.json")
    multi_review = load(OUT / "multi_review.json")
    abstract_edit = load(OUT / "abstract_edit.json")
    related = paper.split("## 2. Related Work", 1)[1].split("## 3. Methods", 1)[0]
    assertion("Literature wording preserves the source-scope reading through the abstract-only edit", abstract_edit["manuscript_sha256"] == digest and abstract_edit["before_sha256"] == multi_review["manuscript_sha256"] and abstract_edit["body_and_references_unchanged"] and multi_review["related_work_sha256"] == copyedit["related_work_sha256"] == hashlib.sha256(related.encode()).hexdigest() and copyedit["literature_numeric_and_citation_counts_preserved"], "Historical MULTI_PEER_REVIEW.md and COPYEDIT_NOTES.md; current abstract_edit.json links the new text to the unchanged reviewed body")
    old_refs = old.split("## References", 1)[1].strip()
    assertion("First eleven bibliographic entries preserved", paper.split("## References", 1)[1].split("\n\n12.", 1)[0].strip() == old_refs, "primary metadata checked in preceding factual audit")
    deep = load(OUT / "deep/summary.json")
    deep_check = load(OUT / "deep/verification.json")
    for name, sha in deep_check["data_sha256"].items():
        check(hashlib.sha256((OUT / "deep" / name).read_bytes()).hexdigest() == sha, "Deeper analysis changed since independent verification")
    assertion("Ordinal and bounded-completion findings", deep_check["ordinal_all_three_models"] == 18 and deep_check["bounded_all_three_models"] == 26 and
              deep["ordinal_crossing_profiles"] == ["Gemma 3 4B", "Llama 3.2 1B", "Command A Plus", "Granite 4 Micro"] and len(deep["bounded_guaranteed_partial_profiles"]) == 9, "independent CDF/survival and bound reconstruction")
    stability = {(r["setting"], r["trait"]): r for r in rows("deep/stability_summary.csv")}
    rates = [100 * int(stability[("10-repeat", t)]["stable_at_95"]) / int(stability[("10-repeat", t)]["evaluable_non_tied_pairs"]) for t in TRAITS]
    contains(display(min(rates), 1) + "%", "Lower ten-repeat ordering-stability share")
    contains(display(max(rates), 1) + "%", "Upper ten-repeat ordering-stability share")
    for trait in (TRAITS[1], TRAITS[3]):
        row = stability[("10-repeat", trait)]
        contains(f'{row["stable_at_95"]} of {row["evaluable_non_tied_pairs"]}', "Numerator/denominator for the named stability share: " + trait)
    pairs = {(r["left_id"], r["right_id"], r["trait"]): r for r in rows("deep/pair_stability.csv")}
    table = ["| Models compared (first / second) | Trait | Mean difference | Comparisons | Order reversed |", "|---|---|---|---|---|"]
    for key in (("m23", "m24", TRAITS[0]), ("m23", "m24", TRAITS[2]), ("m50", "m52", TRAITS[0]), ("m46", "m52", TRAITS[0])):
        r = pairs[key]
        reverse = r["right_higher"] if float(r["point_difference"]) > 0 else r["left_higher"]
        table.append(f'| {r["left"]} / {r["right"]} | {r["trait"]} | {display(r["point_difference"])} | {int(r["cartesian_pairs"]):,} | {reverse} |')
    assertion("Every comparison-example table value matches independent data", "\n".join(table) in paper, "deep/pair_stability.csv")
    for a, b, trait, expected_n, retained in (("m23", "m24", TRAITS[0], 14400, 1), ("m23", "m24", TRAITS[2], 14400, 1), ("m50", "m52", TRAITS[0], 100, 1), ("m46", "m52", TRAITS[0], 100, .6)):
        r = pairs[(a, b, trait)]
        assertion(a + "/" + b + " " + trait + " subset example", int(r["cartesian_pairs"]) == expected_n and float(r["full_order_retained"]) == retained, "independently enumerated pair_stability.csv")
    assertion("All pair rows retained and three-repeat group not labeled stable", len(pairs) == 1930 and all(int(r["evaluable_non_tied_pairs"]) == 0 for (s, _), r in stability.items() if s == "3-repeat"), "complete pair export and degeneracy rule")
    bounds = {(r["model_id"], r["trait"]): r for r in rows("deep/completion_bounds.csv")}
    for mid, trait, low, high in (("m56", TRAITS[0], "2.77", "3.17"), ("m53", TRAITS[0], "2.80", "3.60"), ("m53", TRAITS[2], "3.30", "4.50")):
        r = bounds[(mid, trait)]
        assertion(mid + " named bound " + trait, (display(r["lower"]), display(r["upper"])) == (low, high), "independent all-position completion bounds")
    assertion("Kimi lower bounds", [display(bounds[("m56", t)]["lower"]) for t in (TRAITS[1], TRAITS[2], TRAITS[4])] == ["4.33", "4.03", "4.53"], "same denominator for each domain")
    assertion("Domain bound widths", [display(deep["bound_width_medians"][t]) for t in (TRAITS[2], TRAITS[0], TRAITS[4])] == ["1.12", "0.80", "0.00"], "all 55 model-domain bounds, equal model weight")
    pol = {r["trait"]: r for r in rows("deep/polarity_summary.csv")}
    assertion("Paired orientation findings", pol[TRAITS[1]]["negative_higher_models"] == "12" and display(pol[TRAITS[1]]["median_paired_difference"]) == "0.18" and all(display(pol[t]["median_paired_difference"]) == "-0.03" for t in (TRAITS[3], TRAITS[4])), "independently checked paired means, not differences of medians")
    sonnet_nulls = [r for r in rows("item_ratings.csv") if r["model_id"] == "m44" and r["status"] == "valid" and not r["raw"]]
    assertion("Concrete Sonnet non-applicability example", Counter(r["item"] for r in sonnet_nulls) == Counter({"8": 5, "28": 5, "31": 5}), "all five Sonnet responses explicitly mark the same three items null")
    correction = load(OUT / "response_repair_verification.json")
    assertion("Two complete maps recovered without supplying ratings", {r["unit"] for r in correction["repaired_units"]} == {"main-m26-05", "main-m26-08"} and correction["unchanged_other_item_positions"] == 22900 and correction["no_ratings_invented"], "independent raw-token correction and before/after item comparison")
    abstract = paper.split("## Abstract\n\n", 1)[1].split("\n\n_**Keywords", 1)[0]
    assertion("Abstract contains measured findings without examples or untested-outcome commentary", "through repeated assessments" in abstract and coverage["m07"]["valid_sets"] == "1" and not any(value in abstract.lower() for value in ("460", "422", "100 comparisons", "numeric rating", "for example", "sonnet", "untested", "behavior")), "abstract_edit.json; measured patterns retained and the reviewed body is byte-identical to ALL-8")
    contains("Ties between three-response averages remain in the denominator but do not preserve a strict ordering.", "pair_stability.csv counts ties separately; full_order_retained divides by all Cartesian pairs")
    contains("keyed score categories", "ordinal_profiles.csv uses categories after reverse scoring, not arbitrary recoding of unkeyed raw answers")
    contains("These identities refer to API labels, not independently inspected model weights.", "requested/returned labels and public documentation; no weight access")
    assertion("Supplementary coverage caption points to the appendix", "Appendix A coverage figure" in load(OUT / "supplement_tables.json")["S4"]["caption"], "Appendix A contains the coverage image; Figure 1 contains trait distributions")
    contains(f'{display(100 * summary["complete_profiles"] / summary["main_configurations"], 0)}% of the tested panel', "Complete-profile selection fraction, not prevalence of personality among all models")
    contains("Reported means describe complete-domain occasions, which may exclude some planned attempts.", "all_profiles.csv n and complete-domain mean; missing/null scores excluded")
    contains("bounds for a hypothetical average over all planned item positions", "completion_bounds.csv denominators are 10 times planned administrations")
    assertion("Hundred subset comparisons reuse five responses per model", all(profiles[(mid, TRAITS[0])]["n"] == "5" for mid in ("m46", "m52")) and "These reuse five assessments per model, rather than adding 100 new observations." in paper, "5 choose 3 subsets per side gives 100 Cartesian pairs from ten responses")
    contains("These item counts weight responses rather than models.", "raw null counts divide by all returned item positions; domain summaries weight configurations equally")
    contains("The configuration is the comparison unit; item ratings and repeats are nested observations.", "frozen schedules and model/domain aggregation; no model-population hypothesis tests")
    assertion("Routing disclosure independently verified", multi_review["request_provenance"]["models"] == 55 and multi_review["request_provenance"]["main_request_records"] == 500 and multi_review["request_provenance"]["single_tag_no_fallback_configurations"] == 45, "verify_request_provenance.py reconstruction from all retained main request chains")
    source_checks = 0
    for entry in load(ROOT / "literature/factcheck/source_manifest.json"):
        path = ROOT / "literature/factcheck" / entry["file"]
        check(entry["status"] == 200 and hashlib.sha256(path.read_bytes()).hexdigest() == entry["sha256"], "Primary source changed")
        source_checks += 1
    import pymupdf
    for entry in load(ROOT / "literature/source_manifest.json"):
        path = ROOT / "literature/sources" / (entry["name"] + ".pdf")
        check(hashlib.sha256(path.read_bytes()).hexdigest() == entry["sha256"], "Primary PDF changed")
        with pymupdf.open(path) as doc:
            text = "\n\n".join(f"PAGE {i+1}\n" + p.get_text() for i, p in enumerate(doc))
        text = "".join(char for char in text if ord(char) >= 32 or char in "\n\r\t")
        check(text == path.with_suffix(".txt").read_text(), "Literature extract differs from PDF")
        source_checks += 1
    for entry, name in zip(load(ROOT / "planning/overall/aa_sources.json"), ("aa_models.html", "aa_leaderboard.html")):
        check(hashlib.sha256((ROOT / "planning/overall" / name).read_bytes()).hexdigest() == entry["sha256"], "AA snapshot changed")
        source_checks += 1
    fresh = load(ROOT / "results/factcheck_all5/sources.json")
    check(fresh["manuscript_sha256"] == digest, "Run verify_publication_sources.py for this text first")
    for entry in load(ROOT / "literature/factcheck_all5/source_manifest.json"):
        for file_key, hash_key in (("file", "sha256"), ("text_file", "text_sha256")):
            check(hashlib.sha256((ROOT / "literature/factcheck_all5" / entry[file_key]).read_bytes()).hexdigest() == entry[hash_key], "Fresh primary evidence changed")
        source_checks += 1
    paragraphs = []
    section = "Abstract"
    for line in paper.split("## Abstract\n\n", 1)[1].split("## References", 1)[0].splitlines():
        if line.startswith("#"):
            section = line.lstrip("# ")
        elif line and not line.startswith(("|", "_**Keywords")):
            matches = [(kind, evidence) for prefix, kind, evidence in EVIDENCE if line.startswith(prefix)]
            check(len(matches) == 1, "Unmapped prose paragraph: " + line[:90])
            kind, evidence = matches[0]
            paragraphs.append({"section": section, "text": line, "scope": kind, "evidence": evidence})
    record_path = OUT / "sentence_review.json"
    if args.record_review:
        sentences = []
        for p_index, paragraph in enumerate(paragraphs, 1):
            text = paragraph["text"]
            if text.startswith("!["):
                text = text[2:text.rindex("](")]
            text = text.strip("*")
            for s_index, sentence in enumerate(re.split(r"(?<=[.!?])\s+(?=[A-Z])", text), 1):
                sentences.append({"id": f"P{p_index:02}-S{s_index:02}", "section": paragraph["section"], "sentence": sentence,
                                  "scope": paragraph["scope"], "evidence": paragraph["evidence"],
                                  "disposition": "Retained within the stated scope after agent reading; interpretation/future-work clauses are not empirical facts"})
        write_json(record_path, {"reviewed_at": now(), "review_type": "Agent sentence-by-sentence evidence reading, not independent human review", "manuscript_sha256": digest, "paragraphs": len(paragraphs), "sentences": sentences})
    record = load(record_path)
    check(record["manuscript_sha256"] == digest and record["paragraphs"] == len(paragraphs), "Sentence review is stale; read and review edits before recording a new version")
    report = {"checked_at": now(), "manuscript_sha256": digest, "numerical_and_text_assertions": len(assertions), "source_integrity_checks": source_checks,
              "reviewed_paragraphs_and_captions": len(paragraphs), "sentence_entries": len(record["sentences"]), "assertions": assertions,
              "scope": "Numeric/source integrity plus a version-locked agent reading; no claim to independent human review or latent-trait validity"}
    write_json(OUT / "claim_audit.json", report)
    lines = ["# Sentence-level evidence review, " + RELEASE_VERSION, "", "This records the agent's completed reading of the exact manuscript identified below. Numerical checks and primary-source support are separate from interpretations and future proposals. It is not independent human peer review.", "", "Manuscript SHA-256: `" + digest + "`", ""]
    for sentence in record["sentences"]:
        lines += ["## " + sentence["id"] + " · " + sentence["section"], "", sentence["sentence"], "", "**Scope:** " + sentence["scope"] + ". **Evidence:** " + sentence["evidence"] + ".", ""]
    (ROOT / "SENTENCE_AUDIT.md").write_text("\n".join(lines) + "\n")
    print(json.dumps({key: value for key, value in report.items() if key != "assertions"}, indent=2))


if __name__ == "__main__":
    main()
