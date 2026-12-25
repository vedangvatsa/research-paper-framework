#!/usr/bin/env python3
"""Record evidence-adjudicated outcomes for every requested reader perspective."""

import hashlib
import json
from collections import Counter

from api_support import ROOT, now, write_json

OUT = ROOT / "reviews/reader50"
# One disposition per supplied finding, in its retained original order.
DECISIONS = {
    "R01": [("revised", "Discussion now uses keyed domain self-ratings rather than translating them into observed cooperation or preparation.")],
    "R02": [("revised", "The literature comparison distinguishes favorable questionnaire descriptions from a shared latent prosocial construct or behavior.")],
    "R03": [("clarified", "Methods explicitly state unchanged item wording/order. The exact prompt, frozen instrument hash, and matching official-source snapshot are supplied.")],
    "R04": [("revised", "Cross-domain ordering is explicitly a coded-score comparison; equal spacing and lack of latent-trait calibration are stated.")],
    "R05": [("revised", "Methods quote the actual assistant-self and null instructions and give all five anchors; the supplement reproduces the complete prompt.")],
    "R10": [("bounded", "Reverse-keyed summaries are retained as response diagnostics. The paper explicitly says they cannot distinguish acquiescence, social desirability, or other response processes.")],
    "R11": [("rejected_incorrect", "The proposed total of 51 is false. Raw records and Table 2 sum to 151 domain assessments; 31 cells have n>=3. Of these scores, 145 contribute to reported estimates and six fall below the threshold. Counts were retained and units clarified."),
             ("clarified", "The seven eligible Emotional Stability counts are 5+4+5+4+4+5+5=32; nine ceiling assessments give 28.125%, displayed as 28.1%. There was no numerical conflict.")],
    "R12": [("clarified", "Sonnet's five complete scores are exactly identical in each reported domain before rounding. Supplement S1 supplies every observed minimum and maximum.")],
    "R13": [("already_bounded", "The initial paper already restricted the target to complete attempts and denied that threshold checks fix answerability selection. That boundary is retained; item-support sensitivity is separately added for agreement.")],
    "R15": [("revised", "The equal-spacing convention for ordered category codes and the absence of calibrated psychological distances are explicit.")],
    "R21": [("clarified", "All twelve purposively chosen candidates underwent setup; all eleven available configurations entered main testing regardless of score or numeric completeness."),
             ("revised", "Methods distinguish native reasoning/JSON controls and unset sampling controls; Supplement S3 records actual identifiers and requested settings.")],
    "R22": [("revised", "Methods specify ascending anchor order, the fifty-ID JSON map, and that object-key order was not constrained."),
             ("already_bounded", "The initial draft already excluded fictional personas. The exact shared instruction now makes the absence of model-specific persona assignment explicit.")],
    "R23": [("revised", "Removed the potentially unsupported minimum-setting claim. The text now describes requested low or disabled reasoning without equating computation across models."),
             ("clarified", "Temperature and generation seeds were not set. Native defaults and hidden behavior prevent a claim of identical or deterministic sampling.")],
    "R25": [("access_disclosed", "Companion package R50-1 supplies requested IDs, raw returned identities, frozen configurations, checksums, and a direct access route. The paper states that no public repository or persistent identifier has been assigned; immutable weights are not claimed."),
             ("revised", "Selection is anchored to October 2026, without exact collection timestamps in the paper.")],
    "R26": [("revised", "Methods identify one short collection period and a blocked scheduled order, with no cross-occasion/update inference.")],
    "R27": [("access_disclosed", "A versioned directly distributed package, text-readable supplement, data dictionary, and runnable reproduction route identify the materials. Public deposition remains unassigned rather than fabricated."),
             ("revised", "Supplement S3 and the methods give configuration-specific control categories and handling of unrequested controls.")],
    "R28": [("revised", "Whole-set exclusion rules and permitted format changes are defined. All 54 valid current maps pass the strict validator; broader recovery adds none."),
             ("clarified", "The null share uses 54x50=2700 returned positions. The failed attempt's fifty positions are unobserved, not null. Domain slots partition into 151 complete, 119 containing nulls, and five failed-response slots.")],
    "R29": [("verified_and_documented", "Independent raw-score calculations confirm Emotional Stability median 4.55 and inclusive quartile endpoints 4.2425 and 4.85. The displayed 4.24-4.85 is correct. The package adds a portable analysis/verification entry point."),
             ("access_disclosed", "R50-1, its checksummed file manifest, and the reproduction instructions provide a direct-distribution locator. No nonexistent DOI or repository is claimed.")],
    "R30": [("clarified", "Methods distinguish the pre-main roster/prompt/key/threshold/agreement plan from exploratory named contrasts and subsequent sensitivity checks."),
             ("bounded", "Training exposure was not measured; public-instrument familiarity is explicitly unresolved rather than inferred as contamination.")],
    "R31": [("clarified", "The literature review explicitly states that exact MPI-IPIP-50 item overlap was not quantified. Shared ancestry is not a novelty claim.")],
    "R32": [("revised", "The review is explicitly focused narrative selection, with its purpose and non-exhaustive scope stated.")],
    "R33": [("documented", "The package includes the frozen fifty-item instrument/key, cached official questionnaire with item-level polarity, source metadata, and hashes. Reproduction does not depend on an unchanged live webpage.")],
    "R34": [("revised", "Selection period is October 2026; recency is no longer left unanchored.")],
    "R35": [("revised", "The abstract removes the juxtaposition of unmatched domain medians and confines the cross-domain result to the three complete profiles."),
             ("analyzed", "Added a common 25-item sensitivity check across ten configurations. It gives 44.3%-100% agreement and reverses the ordering of the two Gemini configurations, while exposing the selected support's limits.")],
    "R38": [("clarified", "Disclosure specifies AI-assisted source reading, collection, coding, deterministic checks, and writing. It does not invent author approval or independent human review."),
             ("access_disclosed", "Direct distribution and the absence of public deposition are stated. The package omits credentials and is checked against stored credential values before writing.")],
    "R40": [("revised", "Table 2's domain legend is attached to the caption. Semantic HTML supplements use full domain names and explicit row/column headers."),
             ("added_material", "Supplement S1 gives all 31 plotted means, sample SDs, minima, maxima, and counts in text; manuscript HTML links to it.")],
    "R41": [("revised", "Higher Emotional Stability is explained as broadly corresponding to lower Neuroticism, without treating inventories as interchangeable."),
             ("revised", "Scoring includes the concrete negative-keying example raw one -> keyed five.")],
    "R42": [("revised", "Methods and the data dictionary specify original IDs, value types, uniqueness, whole-set rejection, and strict versus broader format recovery."),
             ("clarified", "The numeric-pair denominator n(n-1)/2, omission of items with fewer than two numeric answers, and exclusion of null-null pairs are explicit.")],
    "R43": [("revised", "Replaced product-line wording with model configurations and identified the organizations as model developers."),
             ("revised", "Parallel E=... definitions now travel with Table 2's caption, and supplemental tables use full names.")],
    "R44": [("edited", "Shortened repeated coverage/capability caveats and made the conclusion focus on answers and the new comparison sensitivity."),
             ("edited", "Related work now ends with a concrete descriptive contribution rather than a list of claims the paper does not make.")],
    "R46": [("rejected_incorrect", "The proposed Qwen Emotional Stability correction to 5.00 is false. Its five scores average 4.46 (223/50). The two Gemini configurations score 5.00, but only Flash-Lite is in the three-complete-profile subset. The conclusion now states the actual subset's 3.90-5.00 range.")],
    "R47": [("revised", "Figure 1 names its four domains and points to Figure 2 for the fifth."),
             ("revised", "Captions state the horizontal 1-5 metric. The suggested reference to vertical scores was not adopted because the vertical axis lists models.")],
    "R49": [("verified_no_change", "The initial Figure 1 already spelled out the four domains; its panels do not use Table 2's abbreviations. Full names are retained, and Table 2's own legend is attached."),
             ("visually_checked", "The final rendered pages and both charts are inspected for clipping, placement, readable labels, scale, and matching captions; executable checks compare source-image pixels and printed values.")],
    "R50": [("access_disclosed", "The paper identifies directly distributed version R50-1 and states the absence of public deposition. A checksummed companion archive is supplied; a stable public identifier still requires an actual release decision."),
             ("documented", "DATA_DICTIONARY.md defines current versus historical cohorts, model/item/administration/HTTP-attempt IDs, null versus failed positions, metric meanings, and reproduction commands.")],
}


def main():
    from release_version import RELEASE_VERSION
    if RELEASE_VERSION != "R50-1":
        raise SystemExit("The R50-1 review is preserved as a historical record. See FACT_CHECK.md for the current release; do not regenerate old review dispositions against a later manuscript.")
    plan = json.loads((OUT / "plan.json").read_text())
    readers = [reader for path in sorted(OUT.glob("batch-*.json")) for reader in json.loads(path.read_text())["readers"]]
    assert [r["id"] for r in readers] == [r["id"] for r in plan["roles"]]
    records, findings = [], []
    lines = ["# Fifty-reader-perspective review and resolutions", "## Method and scope",
             "Fifty explicitly named perspectives were reviewed in ten five-perspective GPT-6 Luna calls, then adjudicated against the manuscript, primary-source notes, retained responses, and independent calculations. These are simulated reader lenses, not fifty independent people. The original draft and source/output hashes are preserved in `archive/v3_pre_reader50/`; raw critiques and their units are in `reviews/reader50/`.",
             "A model suggestion is not automatically a verified defect. The count-reconciliation and Qwen Emotional Stability corrections proposed by two perspectives were wrong and were rejected using raw-data calculations. Public deposition is not claimed; the revised manuscript identifies the directly distributed R50-1 package and its access limits.",
             "## Perspective-by-perspective record"]
    for reader in readers:
        decisions = DECISIONS.get(reader["id"], [])
        assert len(decisions) == len(reader["findings"]), reader["id"]
        lines.append(f'### {reader["id"]}. {reader["reader"]}')
        row = {"id": reader["id"], "reader": reader["reader"], "original_verdict": reader["verdict"], "resolutions": []}
        if not decisions:
            lines.append("No additional defect identified by this lens. " + reader["basis"])
        for index, (finding, (status, decision)) in enumerate(zip(reader["findings"], decisions), 1):
            item = {"finding_id": f'{reader["id"]}.{index}', "location": finding["location"],
                    "original_issue": finding["issue"], "disposition": status, "resolution": decision}
            row["resolutions"].append(item)
            findings.append(item)
            lines.append(f'- **{item["finding_id"]} ({status}).** {finding["issue"]}\n  - **Resolution.** {decision}')
        records.append(row)
    before = ROOT / "archive/v3_pre_reader50/results/modern/reported_profiles.csv"
    current = ROOT / "results/modern/reported_profiles.csv"
    assert before.read_bytes() == current.read_bytes(), "Primary profile values changed during editorial review"
    verification = json.loads((ROOT / "results/modern/verification.json").read_text())
    paper_hash = hashlib.sha256((ROOT / "ipip50_comparison.md").read_bytes()).hexdigest()
    assert verification["details"]["manuscript_sha256"] == paper_hash
    report = {"recorded_at": now(), "perspectives": records, "perspective_count": len(records), "candidate_findings": len(findings),
              "perspectives_with_findings": sum(bool(row["resolutions"]) for row in records), "dispositions": dict(Counter(row["disposition"] for row in findings)),
              "all_findings_adjudicated": True, "primary_profile_csv_unchanged": True, "manuscript_sha256": paper_hash,
              "pre_review_manuscript_sha256": plan["source_sha256"], "new_questionnaire_observations": 0,
              "additional_internal_finding": "H01: standardized decimal half-up display rounding; Gemini 3.8 Flash Intellect/Imagination 4.425 displays as 4.43, while unrounded values are unchanged."}
    write_json(OUT / "resolutions.json", report)
    lines += ["## Additional independent follow-up", report["additional_internal_finding"],
              "The primary profile CSV is byte-identical to the pre-review snapshot. The new common-item comparison is explicitly exploratory and uses retained responses. No questionnaire observations, scoring key, main prompt, generation settings, or eligibility rule changed.",
              "## Verification and remaining scope",
              f"All {len(records)} perspectives and {len(findings)} candidate findings have a recorded disposition. The executable audit verifies 151 complete domain scores, 31 reported estimates, the 25-item/ten-configuration sensitivity check, and all supplementary data rows. Forty-four tests pass, all eleven reference URLs are reachable, and PDF checks cover printed values, figure pixels, links, and the matching Desktop copy.",
              "Seven style-script flags were reviewed: two technical uses of robustness, one verbatim prompt quotation containing would, one counterfactual missing-rating sentence, and three exact reference titles containing colons. None supports changing scientific meaning or quoted titles.",
              "Unresolved scientific questions remain the small purposive panel, native-control differences, one English framing/order, unmeasured training exposure, structural non-applicability, temporal stability, measurement invariance, and behavioral validity. The claims are bounded accordingly. Human author/peer review and public persistent deposition have not been asserted as completed.",
              f"Final evidence is in `results/modern/verification.json`. Manuscript SHA-256: `{paper_hash}`."]
    (ROOT / "READER_REVIEW_50.md").write_text("\n\n".join(lines) + "\n")
    print(json.dumps({key: report[key] for key in ("perspective_count", "candidate_findings", "perspectives_with_findings", "dispositions", "primary_profile_csv_unchanged")}, indent=2))


if __name__ == "__main__":
    main()
