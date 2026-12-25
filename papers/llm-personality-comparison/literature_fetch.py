#!/usr/bin/env python3
"""Download verified primary papers and extract readable text for source review."""

import hashlib
import urllib.request

import pymupdf

from api_support import ROOT, now, write_json

SOURCES = {
    "miotto_2022": "https://aclanthology.org/2022.nlpcss-1.24.pdf",
    "jiang_2023": "https://arxiv.org/pdf/2206.07550",
    "shu_2024": "https://arxiv.org/pdf/2311.09718",
    "trait_2025": "https://arxiv.org/pdf/2406.14703",
    "incharacter_2024": "https://arxiv.org/pdf/2310.17976",
    "csi_2025": "https://arxiv.org/pdf/2503.20182",
}


def main():
    folder = ROOT / "literature/sources"
    folder.mkdir(parents=True, exist_ok=True)
    manifest = []
    for name, url in SOURCES.items():
        path = folder / (name + ".pdf")
        if not path.exists():
            with urllib.request.urlopen(url, timeout=90) as response:
                body = response.read()
            assert body.startswith(b"%PDF"), "The source did not return a PDF"
            path.write_bytes(body)
        doc = pymupdf.open(path)
        text = "\n\n".join(f"PAGE {i + 1}\n" + page.get_text() for i, page in enumerate(doc))
        text = "".join(char for char in text if ord(char) >= 32 or char in "\n\r\t")
        (folder / (name + ".txt")).write_text(text)
        manifest.append({"name": name, "url": url, "retrieved_at": now(), "pages": len(doc),
                         "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        print(name, len(doc), "pages", len(text), "characters")
    write_json(ROOT / "literature/source_manifest.json", manifest)


if __name__ == "__main__":
    main()
