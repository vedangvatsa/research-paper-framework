#!/usr/bin/env python3
"""Inspect PDF geometry/links, render review pages, optionally export the verified build."""

import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path

import pymupdf

from api_support import ROOT, now, write_json


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--render-dir", type=Path)
    parser.add_argument("--desktop", action="store_true")
    args = parser.parse_args()
    pdf = ROOT / "template.pdf"
    document = pymupdf.open(pdf)
    pages = []
    for index, page in enumerate(document, 1):
        words = page.get_text("words")
        outside = [w[4] for w in words if w[0] < 0 or w[1] < 0 or w[2] > page.rect.width + 1 or w[3] > page.rect.height + 1]
        assert not outside, "Text outside page " + str(index)
        text = page.get_text()
        pages.append({"page": index, "words": len(words), "images": len(page.get_images()),
                       "table_captions": re.findall(r"Table (\d+):", text),
                       "figure_captions": re.findall(r"Figure (\d+):", text),
                       "contains_coverage_roster": "GPT-6 Astra" in text and "GPT-6 Luna" in text and "MiniMax M3" in text,
                      "external_links": [link["uri"] for link in page.get_links() if "uri" in link]})
        if args.render_dir:
            args.render_dir.mkdir(parents=True, exist_ok=True)
            page.get_pixmap(dpi=110).save(args.render_dir / f"page-{index}.png")
    report = {"checked_at": now(), "pages": pages, "page_count": len(document),
              "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(), "out_of_page_words": 0}
    if args.desktop:
        destination = Path.home() / "Desktop/LLM_Personality_Comparison_DRAFT.pdf"
        assert destination.parent.is_dir()
        shutil.copy2(pdf, destination)
        assert hashlib.sha256(destination.read_bytes()).hexdigest() == report["pdf_sha256"]
        report["desktop_copy"] = str(destination)
    write_json(ROOT / "results/pdf_inspection.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
