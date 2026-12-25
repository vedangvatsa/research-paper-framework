#!/usr/bin/env python3
"""A bounded external-model editorial/methodological critique, outside the dataset."""

import argparse
import hashlib
import json

from api_support import ROOT, write_json
from modern_io import paid_call


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", default="initial")
    parser.add_argument("--service", choices=("openai", "gemini"), default="openai")
    args = parser.parse_args()
    paper = (ROOT / "ipip50_comparison.md").read_text()
    instruction = """Review this descriptive empirical paper critically and constructively. Focus on whether the literature review positions the study against the closest work, whether the analysis explains rather than lists scores, whether selection/missingness/prompt effects undermine claims, and whether the conclusion answers the research question. Do not invent references or data. Give actionable improvements without requiring a descriptive paper to invent an algorithm. The author wants recent, recognizable models and substantive research detail, but not API-provider names, billing, execution logs, or exact collection times in the manuscript. Return only a JSON object with keys summary, major_issues, literature_gaps, analysis_improvements, conclusion_improvements, and claims_to_narrow. An automated assessment is not human peer review or publication certification."""
    instruction += " Keep the entire review under 500 words. Give at most three major issues and at most two entries in each other array. Prioritize unresolved issues over repeating caveats already present."
    prompt = instruction + "\n\nMANUSCRIPT\n" + paper
    config = {"model": "gpt-6-luna", "label": "GPT-6 Luna critique", "service": "openai",
              "max_output_tokens": 3072, "reasoning_effort": "none",
              "rates": {"input": .1 / 1e6, "output": .5 / 1e6},
              "price_source": "https://platform.openai.com/docs/models/gpt-6-luna"}
    if args.service == "gemini":
        config = {"model": "gemini-3.8-flash", "label": "Gemini 3.8 Flash critique", "service": "gemini",
                  "max_output_tokens": 4096, "thinking_config": {"thinkingLevel": "LOW", "includeThoughts": False},
                  "rates": {"input": .75 / 1e6, "output": 3.75 / 1e6}, "price_source": "Recorded public model-catalog rates"}
    unit = "review-" + args.stage + "-" + args.service + "-" + hashlib.sha256(paper.encode()).hexdigest()[:12]
    result = paid_call(unit, config, prompt, "review")
    if result.get("answer", {}).get("finish") != "stop":
        raise RuntimeError("Review did not return a complete response; inspect the retained attempt " + unit)
    critique = json.loads(result["answer"]["text"])
    write_json(ROOT / "reviews" / (unit + ".json"), critique)
    print(json.dumps(critique, indent=2))


if __name__ == "__main__":
    main()
