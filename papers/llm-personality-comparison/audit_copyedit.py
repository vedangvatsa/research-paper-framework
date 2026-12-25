#!/usr/bin/env python3
"""Version-lock the completed copyedit reading and check content conservation.

The --record-review flag records a completed agent reading, not an automatic
determination that shorter prose is better or scientifically valid.
"""

import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

from api_support import ROOT, now, write_json
from full_audit import check

BASE = ROOT / "archive/v12_pre_filler_edit"
OUT = ROOT / "results/overall/copyedit_review.json"


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def section(text, heading, next_heading):
    return text.split(heading, 1)[1].split(next_heading, 1)[0]


def prose_counts(text):
    counts, current = {}, None
    for line in text.split("## References", 1)[0].splitlines():
        if line.startswith("## "):
            current = line[3:]
            counts[current] = 0
        elif current and line and not line.startswith(("#", "|", "_**Keywords")):
            if line.startswith("!["):
                line = line[2:line.rindex("](")]
            counts[current] += len(line.strip("*").split())
    return counts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--record-review", action="store_true")
    parser.add_argument("--manuscript", type=Path, default=ROOT / "ipip50_comparison.md", help="Use the archived ALL-7 manuscript when verifying the historical copyedit after a later revision")
    args = parser.parse_args()
    before = (BASE / "ipip50_comparison.md").read_text()
    after = args.manuscript.read_text()
    archived = json.loads((BASE / "manifest.json").read_text())
    check(digest(before) == archived["sha256"]["ipip50_comparison.md"], "Copyedit baseline changed")
    check(before.split("## Abstract", 1)[0] == after.split("## Abstract", 1)[0], "Title/author block changed during copyedit")
    check(before.split("## References", 1)[1] == after.split("## References", 1)[1], "Bibliography changed during copyedit")
    table_rows = lambda text: [line for line in text.splitlines() if line.startswith("|")]
    check(table_rows(before) == table_rows(after), "Main table contents changed")
    images = lambda text: re.findall(r"!\[[^\n]+\]\(([^)]+)\)(\{[^}]+\})?", text)
    check(images(before) == images(after), "Figure paths/sizes changed")
    numbers = lambda text: re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", text)
    old_body, new_body = before.split("## References", 1)[0], after.split("## References", 1)[0]
    check(set(numbers(old_body)) == set(numbers(new_body)), "A distinct numeric literal was added or lost")
    old_related = section(before, "## 2. Related Work", "## 3. Methods")
    new_related = section(after, "## 2. Related Work", "## 3. Methods")
    check(Counter(numbers(old_related)) == Counter(numbers(new_related)), "Literature counts/citations changed")
    abstract = section(after, "## Abstract\n\n", "\n\n_**Keywords")
    check(all(token not in abstract for token in ("460", "422", "38 failed", "100 comparisons", "numeric rating", "interpretable", "invalid", "usable responses")), "Processing mechanics remain in the abstract")
    check(all(term in abstract for term in ("55", "22", "Claude Sonnet 5.5", "behavior remains untested")), "Abstract lost core scope/example")
    old_counts, new_counts = prose_counts(before), prose_counts(after)
    changes = [{"section": name, "before": count, "after": new_counts[name], "removed": count - new_counts[name]} for name, count in old_counts.items()]
    check(sum(new_counts.values()) < sum(old_counts.values()), "Copyedit did not reduce prose")
    if args.record_review:
        write_json(OUT, {"reviewed_at": now(), "review_type": "Completed agent whole-paper copyedit and source-scope reading; not independent human review",
                         "before_sha256": digest(before), "manuscript_sha256": digest(after), "related_work_sha256": digest(new_related),
                         "word_count_method": "Whitespace-separated prose/caption words from Abstract through Data and Disclosure; excludes headings, table rows, keywords, author/title, and references",
                         "before_prose_words": sum(old_counts.values()), "after_prose_words": sum(new_counts.values()),
                         "words_removed": sum(old_counts.values()) - sum(new_counts.values()), "by_section": changes,
                         "title_author_references_tables_figure_paths_preserved": True,
                         "distinct_numeric_literals_preserved": True, "literature_numeric_and_citation_counts_preserved": True,
                         "source_review": "Eight research summaries re-read against the source-checked ALL-6 text and retained primary-source notes; redundant inference/transition sentences removed, study designs and limits retained. Current arithmetic is checked separately by verify_overall.py and audit_overall_paper.py."})
    report = json.loads(OUT.read_text())
    check(report["before_sha256"] == digest(before) and report["manuscript_sha256"] == digest(after), "Copyedit reading is stale; review edits before recording")
    check(report["by_section"] == changes and report["related_work_sha256"] == digest(new_related), "Copyedit evidence differs")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
