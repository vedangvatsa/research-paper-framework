#!/usr/bin/env python3
"""Fifty explicit reader lenses, reviewed in ten bounded five-lens calls."""

import argparse
import hashlib
import json
import shutil

from api_support import ROOT, now, write_json
from modern_io import envelope, paid_call, total

OUT = ROOT / "reviews/reader50"
LENSES = [
    ("Personality psychologist", "Trait language versus elicited self-description; anthropomorphic interpretation."),
    ("Psychometric validity specialist", "Construct, convergent, discriminant, and criterion-validity claims."),
    ("IPIP instrument specialist", "Published wording, polarity, domain labels, and the assistant-oriented adaptation."),
    ("Measurement-invariance researcher", "Comparability of domain scores across models and across different traits."),
    ("Cognitive survey researcher", "How models interpret the instruction, response anchors, and null option."),
    ("Clinical psychologist", "Whether emotional and social scores invite unsupported clinical or human interpretations."),
    ("Human-computer interaction researcher", "The difference between questionnaire self-presentation and experienced interaction behavior."),
    ("Philosopher of mind", "Operational definitions and unjustified assumptions about experience, identity, or self-knowledge."),
    ("Behavioral validation researcher", "Whether downstream utility or behavior is actually observed; appropriate follow-up criteria."),
    ("Response-style researcher", "Acquiescence, reverse keying, social desirability, and boundary response patterns."),
    ("Descriptive statistician", "Units, denominators, mean/SD definitions, precision, and population-inference boundaries."),
    ("Small-sample uncertainty specialist", "What three-to-five observations can establish; interpretation of zero SD and observed ranges."),
    ("Missing-data specialist", "Structural non-applicability, failed administrations, complete-case conditioning, and selection."),
    ("Survey sampling specialist", "Purposive model selection, coverage, related developer variants, and representativeness."),
    ("Ordinal measurement specialist", "Arithmetic use of five ordered categories and assumptions behind cross-domain means."),
    ("Reliability statistician", "Pairwise agreement, chance correction, unequal numeric-item sets, and dependent pairs."),
    ("Paired-comparison specialist", "Matched supports and subsets; whether numerical contrasts compare like with like."),
    ("Sensitivity analyst", "Coverage thresholds, post-hoc contrasts, influential attempts, and conclusions that change."),
    ("Bounded-scale analyst", "Ceiling/floor compression, response distributions, and the meaning of high scores."),
    ("Numerical fact checker", "Arithmetic, rounding, counts, sample sizes, and agreement between abstract, tables, and conclusion."),
    ("LLM benchmark designer", "Fair configuration comparison, task scope, model selection, and appropriate baselines."),
    ("Prompt engineer", "Exact framing, JSON constraints, fixed order, persona assignment, and unexplored prompt effects."),
    ("Decoding researcher", "Native controls, reasoning settings, stochasticity, and unsupported minimum-setting claims."),
    ("Benchmark-contamination researcher", "Public instrument familiarity and what can or cannot be inferred about memorization."),
    ("Model-version auditor", "Version/alias identity, the meaning of current models, and retrievable configuration evidence."),
    ("Longitudinal researcher", "Short-run repetition versus time, updates, and cross-occasion stability."),
    ("Experimental reproducibility reviewer", "Exact prompts, schedules, controls, artifacts, and a feasible reproduction route."),
    ("Data-extraction engineer", "Parsing, format recovery, ambiguous values, exclusions, and silent data alteration."),
    ("Scientific software reviewer", "Whether source-to-figure checks cover numerical claims, tests, and stale exports."),
    ("Metascience reviewer", "Planning, prior exposure, outcome-dependent decisions, and separation of exploration from confirmation."),
    ("Closest-work specialist", "Specific overlap and differences with the closest questionnaire and psychometric studies."),
    ("Evidence-synthesis specialist", "Narrative-review selection, appraisal, omissions, and unsupported exhaustiveness."),
    ("Citation librarian", "Traceability, publication status, correct attribution, and claims needing source verification."),
    ("Research historian", "Historical versus current findings, publication chronology, and stale novelty/recency claims."),
    ("Skeptical journal reviewer", "The useful contribution, strongest objection, and whether the paper actually answers its questions."),
    ("Applied AI product reader", "What model-selection decisions these results do and do not support."),
    ("Alignment researcher", "Whether prosocial language is confused with aligned behavior or safety."),
    ("Research ethics reader", "Attribution, AI-assistance disclosure, participant claims, and fair treatment of missingness."),
    ("Multilingual researcher", "English-only limits, translation, cultural interpretation, and cross-language generalization."),
    ("Accessible-document reader", "Text equivalents for figures, unexplained codes, and accessible numerical results."),
    ("Non-specialist reader", "Whether the motivation, domain meanings, main finding, and terms are understandable."),
    ("Graduate replication student", "Whether scoring, null handling, agreement, and rounding can be independently implemented."),
    ("Technical copy editor", "Definitions, terminology, acronyms, tense, precision, and ambiguous comparisons."),
    ("Developmental editor", "Argument flow, balance of evidence and caveats, repetition, and section organization."),
    ("Abstract-only reader", "Whether the abstract alone conveys the right result, denominator, and inference boundary."),
    ("Conclusion-only reader", "Whether the conclusion answers the questions without new evidence, overreach, or empty caveats."),
    ("Data-visualization specialist", "What captions and source values imply about scales, ranking, ranges, and uncertainty."),
    ("Grayscale and color-vision reader", "Whether chart information depends on color and whether labeling supplies equivalent information."),
    ("PDF production editor", "Self-contained captions, table legends, paragraph breaks, figure placement, and output checks."),
    ("Research-data archivist", "Versioned artifacts, stable data definitions, portable materials, and honest availability statements."),
]


def prepare():
    plan_path = OUT / "plan.json"
    if plan_path.exists():
        return json.loads(plan_path.read_text())
    snapshot = ROOT / "archive/v3_pre_reader50"
    names = ["ipip50_comparison.md", "template.pdf", "template.tex", "build_tex.py", "analyze_modern.py",
             "verify_modern.py", "audit_modern_details.py", "README.md", "DRAFT_REVIEW.md", "CORRECTNESS_AUDIT.md",
             "results/BUDGET_NOTES.md", "results/modern/summary.json", "results/modern/verification.json",
             "results/modern/reported_profiles.csv", "results/modern/item_agreement.csv",
             "figures/modern/trait_profiles.png", "figures/modern/intellect_profile.png"]
    hashes = {}
    for name in names:
        target = snapshot / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, target)
        hashes[name] = hashlib.sha256(target.read_bytes()).hexdigest()
    write_json(snapshot / "manifest.json", {"archived_at": now(), "sha256": hashes})
    roles = [{"id": f"R{i:02d}", "reader": name, "focus": focus} for i, (name, focus) in enumerate(LENSES, 1)]
    plan = {"prepared_at": now(), "source": "archive/v3_pre_reader50/ipip50_comparison.md",
            "source_sha256": hashes["ipip50_comparison.md"], "roles": roles,
            "method": "Ten five-lens AI calls, followed by evidence adjudication and revision by the coding assistant. Not fifty independent people.",
            "budget_before_usd": total(), "maximum_review_calls": 10}
    write_json(plan_path, plan)
    return plan


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prepare", action="store_true", help="Snapshot and plan only; no inference")
    parser.add_argument("--batch", type=int, choices=range(1, 11))
    args = parser.parse_args()
    plan = prepare()
    if args.prepare:
        print(f"Prepared {len(plan['roles'])} distinct reader perspectives; snapshot {plan['source_sha256']}")
        return
    paper = (ROOT / plan["source"]).read_text()
    check_digest = hashlib.sha256(paper.encode()).hexdigest()
    assert check_digest == plan["source_sha256"]
    config = {"model": "gpt-6-luna", "label": "GPT-6 Luna fifty-reader review", "service": "openai",
              "max_output_tokens": 6144, "reasoning_effort": "none",
              "rates": {"input": .1 / 1e6, "output": .5 / 1e6},
              "price_source": "https://platform.openai.com/docs/models/gpt-6-luna"}
    for batch in ([args.batch] if args.batch else range(1, 11)):
        roles = plan["roles"][(batch - 1) * 5:batch * 5]
        instruction = """Review the supplied empirical paper from each of the FIVE distinct reader perspectives below.
Return only one JSON object with key readers, containing exactly five entries in the given ID order.
Each entry has id, reader, verdict (issue or no_new_issue), and findings (at most two entries).
Each finding has severity (major/minor), location, evidence (a short exact manuscript quotation), issue, and actionable_fix.
If no additional issue exists for a perspective, use an empty findings array and add a brief basis field.
Keep the entire final response below 950 words. Focus on concrete defects, not demands to turn a scoped descriptive study into a different study.
Do not invent statistics, models, citations, tests, or what an unprovided artifact contains. Treat model identifiers as observed data; do not reject them using outdated model-name knowledge.
You see manuscript text, not the rendered images or raw data. Flag source, data, and visual checks as checks rather than claiming you performed them.
Avoid repeating caveats already resolved in the paper. Evaluate whether their wording actually contains overreach.
The author wants substantial research detail, current recognizable models, and a useful conclusion. Keep access-provider names, billing, exact collection timestamps, execution logs, and internal paths out of the manuscript.
No new questionnaire data or invented numeric scores are permitted. A recommendation may be resolved by a more precise claim, a documented secondary analysis of retained responses, or an explicit evidence limit.
These simulated reader perspectives are not independent human peer review.
"""
        prompt = instruction + "\nPERSPECTIVES\n" + json.dumps(roles) + "\nMANUSCRIPT\n" + paper
        unit = f"review-reader50-b{batch:02d}-" + hashlib.sha256(prompt.encode()).hexdigest()[:12]
        result = paid_call(unit, config, prompt, "review")
        if result.get("answer", {}).get("finish") != "stop":
            raise RuntimeError(f"Incomplete review {unit}; retained in ledger. Do not mark its perspectives completed.")
        review = json.loads(result["answer"]["text"])
        assert [row["id"] for row in review["readers"]] == [role["id"] for role in roles]
        for row, role in zip(review["readers"], roles):
            assert row["reader"] == role["reader"] and row["verdict"] in ("issue", "no_new_issue")
            assert len(row["findings"]) <= 2
        write_json(OUT / f"batch-{batch:02d}.json", {"unit": unit, "source_sha256": check_digest, **review})
        print(f"Recorded perspectives {roles[0]['id']}–{roles[-1]['id']}", flush=True)
    reports = [json.loads(path.read_text()) for path in sorted(OUT.glob("batch-*.json"))]
    completed = [row["id"] for report in reports for row in report["readers"]]
    write_json(OUT / "coverage.json", {"checked_at": now(), "completed": completed, "count": len(completed),
               "all_50_complete": completed == [role["id"] for role in plan["roles"]], "ledger_usd": total()})
    print(f"Completed {len(completed)}/50 perspectives; conservative ledger ${total():.9f}")


if __name__ == "__main__":
    main()
