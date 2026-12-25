#!/usr/bin/env python3
"""Retrieve fresh public evidence into a new audit directory; no inference/auth."""

import hashlib
import json
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from api_support import ROOT, now, write_json
from fetch_fact_sources import SOURCES, SourceText

OUT = ROOT / "literature/factcheck_all5"
URLS = {**SOURCES,
        "google_models": "https://ai.google.dev/gemini-api/docs/models",
        "artificial_analysis": "https://artificialanalysis.ai/models",
        "miotto_published_pdf": "https://aclanthology.org/2022.nlpcss-1.24.pdf",
        "jiang_v3_pdf": "https://arxiv.org/pdf/2206.07550v3",
        "shu_published_pdf": "https://aclanthology.org/2024.naacl-long.295.pdf",
        "incharacter_published_pdf": "https://aclanthology.org/2024.acl-long.102.pdf",
        "trait_published_pdf": "https://aclanthology.org/2025.findings-naacl.469.pdf",
        "csi_v2_pdf": "https://arxiv.org/pdf/2503.20182v2"}


def fetch_one(pair):
    name, url = pair
    record = {"id": name, "url": url, "fetched_at": now()}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "PublicationFactAudit/1.0", "Accept": "text/html,application/json,application/pdf,text/markdown;q=0.9"})
        with urllib.request.urlopen(req, timeout=60) as response:
            raw = response.read()
            record.update({"status": response.status, "final_url": response.url, "content_type": response.headers.get("Content-Type", "")})
            encoding = response.headers.get_content_charset() or "utf-8"
        if raw.startswith(b"%PDF"):
            import pymupdf
            suffix = ".pdf"
            with pymupdf.open(stream=raw, filetype="pdf") as doc:
                text = "\n\n".join(f"PAGE {i+1}\n" + page.get_text() for i, page in enumerate(doc))
                record["pages"] = len(doc)
        else:
            if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
                encoding = "utf-16"
            decoded = raw.decode(encoding, errors="replace")
            suffix = ".json" if "application/json" in record["content_type"] else ".html" if "<html" in decoded.lower() else ".md"
            if suffix == ".html":
                reader = SourceText()
                reader.feed(decoded)
                text = reader.text()
            else:
                text = decoded
        (OUT / (name + suffix)).write_bytes(raw)
        (OUT / (name + ".txt")).write_text(text)
        record.update({"file": name + suffix, "sha256": hashlib.sha256(raw).hexdigest(), "text_file": name + ".txt",
                       "text_sha256": hashlib.sha256(text.encode()).hexdigest(), "bytes": len(raw)})
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError) as exc:
        record.update({"status": getattr(exc, "code", 0), "error": str(exc)})
    return record


def main():
    OUT.mkdir(exist_ok=True)
    manifest = OUT / "source_manifest.json"
    if manifest.exists():
        records = json.loads(manifest.read_text())
        print("Preserving the existing fresh-audit source snapshot")
    else:
        with ThreadPoolExecutor(max_workers=4) as pool:
            records = list(pool.map(fetch_one, URLS.items()))
        write_json(manifest, records)
    print(json.dumps([{k: r[k] for k in ("id", "status", "bytes", "pages") if k in r} for r in records], indent=2))


if __name__ == "__main__":
    main()
