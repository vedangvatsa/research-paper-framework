#!/usr/bin/env python3
"""Archive the pre-fact-check publication and retrieve public primary sources.

No inference or authenticated API requests are made.
"""

import argparse
import hashlib
import json
import re
import shutil
import urllib.error
import urllib.request
from html.parser import HTMLParser

from api_support import ROOT, now, write_json

OUT = ROOT / "literature/factcheck"
SOURCES = {
    "ipip_admin": "https://ipip.ori.org/new_ipip-50-item-scale.htm",
    "ipip_key": "https://ipip.ori.org/newBigFive5broadKey.htm",
    "ipip_scoring": "https://ipip.ori.org/newScoringInstructions.htm",
    "miotto_metadata": "https://aclanthology.org/2022.nlpcss-1.24/",
    "jiang_metadata": "https://arxiv.org/abs/2206.07550v3",
    "shu_metadata": "https://aclanthology.org/2024.naacl-long.295/",
    "bodroza_article": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11461045/",
    "serapio_garcia_article": "https://www.nature.com/articles/s42256-025-01115-6",
    "incharacter_metadata": "https://aclanthology.org/2024.acl-long.102/",
    "trait_metadata": "https://aclanthology.org/2025.findings-naacl.469/",
    "csi_metadata": "https://arxiv.org/abs/2503.20182v2",
    "gpt6_astra": "https://platform.openai.com/docs/models/gpt-6-astra",
    "gpt6_luna": "https://platform.openai.com/docs/models/gpt-6-luna",
    "gpt61_sol": "https://platform.openai.com/docs/models/gpt-6.1-sol",
    "claude_models": "https://platform.claude.com/docs/en/models/overview",
    "public_model_catalog": "https://openrouter.ai/api/v1/models",
}


class SourceText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        if tag in ("p", "h1", "h2", "h3", "h4", "li", "tr", "section", "div", "br") and not self.skip:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = max(0, self.skip - 1)
        if tag in ("p", "h1", "h2", "h3", "h4", "li", "tr", "section", "div", "td", "th") and not self.skip:
            self.parts.append("\n" if tag not in ("td", "th") else " ")

    def handle_data(self, value):
        if not self.skip:
            self.parts.append(value)

    def text(self):
        return "\n".join(line for value in "".join(self.parts).splitlines() if (line := " ".join(value.split()))) + "\n"


def snapshot():
    destination = ROOT / "archive/v4_pre_factcheck"
    if (destination / "manifest.json").exists():
        return
    files = ["ipip50_comparison.md", "template.pdf", "template.tex", "supplement.md", "supplement.html", "manuscript.html",
             "README.md", "DRAFT_REVIEW.md", "CORRECTNESS_AUDIT.md", "READER_REVIEW_50.md", "DATA_DICTIONARY.md",
             "modern_protocol.md", "analysis_modern_notes.md", "literature/REVIEW_NOTES.md",
             "results/modern/verification.json", "results/modern/summary.json", "results/modern/reported_profiles.csv",
             "results/modern/common_item_agreement.csv", "reviews/reader50/resolutions.json", "release/package_verification.json"]
    digests = {}
    for name in files:
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, target)
        digests[name] = hashlib.sha256(target.read_bytes()).hexdigest()
    write_json(destination / "manifest.json", {"archived_at": now(), "version": "R50-1 before factual audit", "sha256": digests})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--snapshot-only", action="store_true")
    args = parser.parse_args()
    snapshot()
    if args.snapshot_only:
        print("Preserved the R50-1 publication before factual corrections")
        return
    OUT.mkdir(parents=True, exist_ok=True)
    report_path = OUT / "source_manifest.json"
    previous = json.loads(report_path.read_text()) if report_path.exists() else []
    records = {row["id"]: row for row in previous}
    for name, url in SOURCES.items():
        if name in records:
            continue
        record = {"id": name, "url": url, "fetched_at": now()}
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "ResearchFactAudit/1.0", "Accept": "text/html,application/json,text/markdown;q=0.9"})
            with urllib.request.urlopen(request, timeout=45) as response:
                raw = response.read()
                record.update({"status": response.status, "final_url": response.url, "content_type": response.headers.get("Content-Type", "")})
                encoding = response.headers.get_content_charset() or "utf-8"
            if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
                encoding = "utf-16"
            text = raw.decode(encoding, errors="replace")
            suffix = ".json" if name == "public_model_catalog" else ".html" if "<html" in text.lower() else ".md"
            (OUT / (name + suffix)).write_bytes(raw)
            if suffix == ".html":
                (OUT / (name + ".decoded.html")).write_text(text)
                reader = SourceText()
                reader.feed(text)
                extracted = reader.text()
            else:
                extracted = text
            (OUT / (name + ".txt")).write_text(extracted)
            record.update({"file": name + suffix, "sha256": hashlib.sha256(raw).hexdigest(),
                           "text_sha256": hashlib.sha256(extracted.encode()).hexdigest(), "bytes": len(raw), "encoding": encoding})
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError) as exc:
            record.update({"status": getattr(exc, "code", 0), "error": str(exc)})
        records[name] = record
        write_json(report_path, list(records.values()))
        print(name, record["status"], record.get("bytes", 0), flush=True)


if __name__ == "__main__":
    main()
