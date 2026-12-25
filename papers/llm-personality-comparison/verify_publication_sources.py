#!/usr/bin/env python3
"""Offline checks of fresh source bytes, extracts, IPIP items/key, and metadata.

These checks support the source-content reading recorded in
PUBLICATION_FACTCHECK.md; matching text or metadata is not scientific validation.
"""

import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from html.parser import HTMLParser

import pymupdf

from api_support import ROOT, now, write_json
from fetch_fact_sources import SourceText
from full_audit import check

SOURCES = ROOT / "literature/factcheck_all5"
DOMAINS = ("Extraversion", "Agreeableness", "Conscientiousness", "Emotional Stability", "Intellect/Imagination")
RESEARCH = {
    4: ("miotto_metadata", "Marilù Miotto", "2022", "218", "227"),
    5: ("jiang_metadata", "Guangyuan Jiang", "2023", None, None),
    6: ("shu_metadata", "Bangzhao Shu", "2024", "5263", "5281"),
    7: ("bodroza_article", "Bojana Bodroža", "2024", None, None),
    8: ("serapio_garcia_article", "Gregory Serapio-García", "2025", "1954", "1968"),
    9: ("incharacter_metadata", "Xintao Wang", "2024", "1840", "1873"),
    10: ("trait_metadata", "Seungbeen Lee", "2025", "8412", "8452"),
    11: ("csi_metadata", "Huanhuan Ma", "2025", None, None),
}


class CitationMetadata(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.values = defaultdict(list)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        name = attrs.get("name", "").lower()
        if tag == "meta" and name.startswith("citation_") and "content" in attrs:
            self.values[name].append(attrs["content"])


def normalized(value):
    return "".join(c for c in unicodedata.normalize("NFKC", value).casefold() if c.isalnum())


def author_tokens(value):
    return Counter(re.findall(r"\w+", unicodedata.normalize("NFKC", value).casefold()))


def main():
    manifest = json.loads((SOURCES / "source_manifest.json").read_text())
    metadata, texts, pdfs = {}, {}, 0
    for entry in manifest:
        check(entry["status"] == 200, "Source retrieval failed: " + entry["id"])
        raw = (SOURCES / entry["file"]).read_bytes()
        text = (SOURCES / entry["text_file"]).read_text()
        check(hashlib.sha256(raw).hexdigest() == entry["sha256"], "Source bytes changed")
        check(hashlib.sha256(text.encode()).hexdigest() == entry["text_sha256"], "Source extract changed")
        if raw.startswith(b"%PDF"):
            with pymupdf.open(stream=raw, filetype="pdf") as doc:
                actual = "\n\n".join(f"PAGE {i+1}\n" + page.get_text() for i, page in enumerate(doc))
                check(len(doc) == entry["pages"], "Source page count changed")
            pdfs += 1
        else:
            charset = re.search(r"charset=([^;\s]+)", entry["content_type"])
            encoding = charset.group(1) if charset else "utf-8"
            if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
                encoding = "utf-16"
            decoded = raw.decode(encoding, errors="replace")
            if entry["file"].endswith(".html"):
                reader = SourceText()
                reader.feed(decoded)
                actual = reader.text()
                citation = CitationMetadata()
                citation.feed(decoded)
                metadata[entry["id"]] = dict(citation.values)
            else:
                actual = decoded
        check(actual == text, "Text does not reproduce from source: " + entry["id"])
        texts[entry["id"]] = text

    # The public sample prints the domain number and polarity beside every item.
    # Reconstruct them from the source, independently of the analysis key.
    pattern = r"(?m)^(\d+)\.\n([^\n]+)\n(?:[^\n]+\n){5}\(([1-5])([+-])\)$"
    official = [{"id": int(i), "text": text, "trait": DOMAINS[int(d)-1], "positive": sign == "+"}
                for i, text, d, sign in re.findall(pattern, texts["ipip_admin"])]
    instrument = json.loads((ROOT / "data/instrument.json").read_text())
    check([r["id"] for r in official] == list(range(1, 51)), "Official sample not fully extracted")
    check(official == instrument, "Instrument differs from official wording/order/key")
    key_blocks = re.findall(r"10-item\s+scale \(Alpha =[^)]+\)\s*\+ keyed\s+(.*?)\s*– keyed\s+(.*?)\s*20-item\s+scale",
                            texts["ipip_key"], flags=re.S)
    check(len(key_blocks) == 5, "Official ten-item scale key extraction incomplete")
    for trait, blocks in zip(DOMAINS, key_blocks):
        for positive, block in zip((True, False), blocks):
            statements = {" ".join(s.split()) + "." for s in block.split(".") if s.strip()}
            expected = {r["text"] for r in instrument if r["trait"] == trait and r["positive"] == positive}
            check(statements == expected, "Published factor key differs: " + trait)
    scoring = " ".join(texts["ipip_scoring"].split())
    check('For - keyed items, the response "Very Inaccurate" is assigned a value of 5' in scoring and
          '"Moderately Accurate" a 2, and "Very Accurate" a value of 1.' in scoring and
          'sum all the values to obtain a total scale score' in scoring, "Reverse-scoring/source sum rule differs")

    paper = (ROOT / "ipip50_comparison.md").read_text()
    citations = dict((int(n), line) for n, line in re.findall(r"(?m)^(\d+)\. (.+)$", paper.split("## References", 1)[1]))
    bibliography = []
    for number, (source, author, year, first, last) in RESEARCH.items():
        meta = metadata[source]
        citation = citations[number]
        title = re.search(r'"([^"]+)"', citation).group(1)
        check(normalized(title) == normalized(meta["citation_title"][0]), "Reference title differs: " + str(number))
        check(author_tokens(author) == author_tokens(meta["citation_author"][0]), "Lead author differs: " + str(number))
        check(all(normalized(token) in normalized(citation.split('"', 1)[0]) for token in author_tokens(author)), "Printed lead author differs")
        dates = {k: v for k, v in meta.items() if "date" in k}
        check(year in citation and any(year in value for values in dates.values() for value in values), "Publication year not in source metadata")
        if first:
            check(meta["citation_firstpage"] == [first] and meta["citation_lastpage"] == [last], "Source page range differs")
            check(first + "-" + last in citation, "Printed page range differs")
        bibliography.append({"reference": number, "source": source, "title": meta["citation_title"][0],
                             "authors": meta["citation_author"], "dates": dates, "pages": [first, last] if first else None})
    check("NeurIPS" in citations[5] and "2023" in texts["jiang_metadata"] and "NeurIPS 2023" in texts["jiang_v3_pdf"], "Jiang conference year/venue unsupported")
    check("Preprint, 2025, revised 2026" in citations[11] and "2026/08/17" in metadata["csi_metadata"]["citation_online_date"], "CSI version qualification differs")

    # Link the previously read, control-character-cleaned Jiang text to this PDF.
    cleaned = "".join(c for c in texts["jiang_v3_pdf"] if ord(c) >= 32 or c in "\n\r\t")
    check(cleaned == (ROOT / "literature/sources/jiang_2023.txt").read_text(), "Jiang reading text differs from refreshed source")
    report = {"checked_at": now(), "manuscript_sha256": hashlib.sha256(paper.encode()).hexdigest(),
              "sources_and_extracts_reproduced": len(manifest), "pdfs_reextracted": pdfs,
              "official_items_wording_order_domain_and_polarity_matched": len(official), "second_factor_key_matched": True,
              "bibliography_metadata_checked": bibliography, "jiang_clean_reading_text_matches": True,
              "scope": "Offline source-byte/extract, instrument and metadata checks; primary-study content reading and inference boundaries are recorded separately in PUBLICATION_FACTCHECK.md"}
    write_json(ROOT / "results/factcheck_all5/sources.json", report)
    print(json.dumps({**report, "bibliography_metadata_checked": len(bibliography)}, indent=2))


if __name__ == "__main__":
    main()
