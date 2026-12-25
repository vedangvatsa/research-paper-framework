#!/usr/bin/env python3
"""Create a checksummed, credential-free companion archive; optionally smoke-test."""

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from api_support import ROOT, credentials, now, write_json
from release_version import RELEASE_VERSION

PACKAGE_NAME = f"LLM_Personality_Research_{RELEASE_VERSION}"
PREFIX = Path(PACKAGE_NAME) / "papers/llm-personality-comparison"
TEMP = Path("/var/folders/9v/95v6_ny50fq2t6wnlhc140dh0000gn/T/opencode")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    parser.add_argument("--desktop", action="store_true")
    args = parser.parse_args()
    names = [path for pattern in ("*.py", "*.md", "*.html", "template.pdf", "template.tex", "template.log") for path in ROOT.glob(pattern)]
    for directory in ("data", "results", "figures", "reviews", "archive", "literature"):
        names.extend(path for path in (ROOT / directory).rglob("*") if path.is_file())
    names = sorted(set(path for path in names if not path.is_symlink() and
                       not any(part.startswith(".") for part in path.relative_to(ROOT).parts) and
                       path.suffix not in (".lock", ".tmp", ".pyc") and "__pycache__" not in path.parts))
    payload = {str(PREFIX / path.relative_to(ROOT)): path.read_bytes() for path in names}
    style = ROOT.parent / "agent-infrastructure-stack/iclr2024_conference.sty"
    payload[str(PREFIX.parent / "agent-infrastructure-stack" / style.name)] = style.read_bytes()
    secrets = [value.encode() for value in credentials().values() if len(value) >= 16]
    for name, value in payload.items():
        if any(secret in value for secret in secrets):
            raise RuntimeError("Credential material found; package not written: " + name)
    hashes = {name: hashlib.sha256(value).hexdigest() for name, value in payload.items()}
    manifest = {"created_at": now(), "version": RELEASE_VERSION, "file_count": len(payload), "sha256": hashes,
                "access": "Directly distributed companion package; no public persistent identifier assigned",
                "credential_values_included": False}
    payload[PACKAGE_NAME + "/PACKAGE_MANIFEST.json"] = (json.dumps(manifest, indent=2) + "\n").encode()
    payload[PACKAGE_NAME + "/START_HERE.txt"] = (
        "Open papers/llm-personality-comparison/manuscript.html or template.pdf.\n"
        "Open supplement.html for all numerical tables, exact prompt, and requested settings.\n"
        "README.md and DATA_DICTIONARY.md give the retained-data reproduction route.\n"
        "READER_REVIEW_50.md records all fifty perspectives and the disposition of every finding.\n"
        "FACT_CHECK.md records the subsequent primary-source and raw-data factual audit.\n"
        "Python 3 on macOS/Linux, Pandoc and PyMuPDF support analysis/verification; Matplotlib/NumPy regenerate figures; Tectonic rebuilds the PDF.\n"
        "No credentials are needed for retained-data analysis. Do not run collection or paid-review commands as part of reproduction.\n"
    ).encode()
    output = ROOT / "release" / (PACKAGE_NAME + ".zip")
    output.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, content in sorted(payload.items()):
            archive.writestr(name, content)
    with zipfile.ZipFile(output) as archive:
        assert archive.testzip() is None
        for name, expected in hashes.items():
            assert hashlib.sha256(archive.read(name)).hexdigest() == expected
        if args.smoke_test:
            with tempfile.TemporaryDirectory(prefix="reader50-reproduction-", dir=TEMP) as temporary:
                archive.extractall(temporary)
                working = Path(temporary) / PREFIX
                # Block Python network access while executing the retained-data
                # pipeline in an extracted copy without the local .env.
                runner = "import runpy,socket,sys; blocked=lambda *a,**k: (_ for _ in ()).throw(RuntimeError('Network disabled in reproduction')); socket.create_connection=blocked; socket.getaddrinfo=blocked; socket.socket.connect=blocked; socket.socket.connect_ex=blocked; sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0], run_name='__main__')"
                for command in (("analyze_modern.py", "--quiet"), ("reader_review_analysis.py",), ("generate_supplement.py",), ("verify_modern.py", "--pdf"), ("fact_check.py",)):
                    result = subprocess.run([sys.executable, "-B", "-c", runner, *command], cwd=working, text=True, capture_output=True)
                    if result.returncode:
                        raise RuntimeError("Packaged reproduction failed for " + command[0] + "\n" + result.stderr)
                print("Extracted-package reproduction passed with Python networking disabled and no credentials")
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    report = {"created_at": now(), "file": str(output.relative_to(ROOT)), "file_count": len(payload), "bytes": output.stat().st_size,
              "sha256": digest, "credential_scan_passed": True, "zip_hashes_verified": True, "offline_smoke_test_passed": args.smoke_test}
    if args.desktop:
        desktop = Path.home() / "Desktop"
        assert desktop.is_dir()
        destination = desktop / output.name
        shutil.copy2(output, destination)
        assert hashlib.sha256(destination.read_bytes()).hexdigest() == digest
        shutil.copy2(ROOT / "supplement.html", desktop / "LLM_Personality_Supplement.html")
        report["desktop_copy"] = str(destination)
    write_json(ROOT / "release/package_verification.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
