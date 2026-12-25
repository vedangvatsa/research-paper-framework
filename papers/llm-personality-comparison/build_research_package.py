#!/usr/bin/env python3
"""Create a checksummed, credential-free companion archive; optionally smoke-test."""

import argparse
import hashlib
import json
import os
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
    parser.add_argument("--export-parent", type=Path, help="Also unpack a verified publication folder inside this directory")
    args = parser.parse_args()
    title = (ROOT / "ipip50_comparison.md").read_text().splitlines()[0].removeprefix("# ")
    names = [path for pattern in ("*.py", "*.md", "*.html", "requirements-reproduce.txt", "template.pdf", "template.tex", "template.log") for path in ROOT.glob(pattern)]
    for directory in ("data", "results", "figures", "reviews", "archive", "literature", "planning"):
        names.extend(path for path in (ROOT / directory).rglob("*") if path.is_file())
    names = sorted(set(path for path in names if not path.is_symlink() and
                       not any(part.startswith(".") for part in path.relative_to(ROOT).parts) and
                       path.suffix not in (".lock", ".tmp", ".pyc") and "__pycache__" not in path.parts))
    payload = {str(PREFIX / path.relative_to(ROOT)): path.read_bytes() for path in names}
    style = ROOT.parent / "agent-infrastructure-stack/iclr2024_conference.sty"
    payload[str(PREFIX.parent / "agent-infrastructure-stack" / style.name)] = style.read_bytes()
    secret_values = list(credentials().values())
    # Include every local credential file in the scan, while excluding those
    # files themselves. The replacement key is not part of the frozen loader.
    for name in (".env", ".env.router"):
        path = ROOT / name
        if path.exists():
            if name == ".env.router":
                secret_values.append(path.read_text().strip())
            for line in path.read_text().splitlines():
                if "=" in line and not line.lstrip().startswith("#"):
                    secret_values.append(line.split("=", 1)[1].strip().strip("\"'"))
    secrets = [value.encode() for value in secret_values if len(value) >= 16]
    for name, value in payload.items():
        if any(secret in value for secret in secrets):
            raise RuntimeError("Credential material found; package not written: " + name)
    hashes = {name: hashlib.sha256(value).hexdigest() for name, value in payload.items()}
    manifest = {"created_at": now(), "version": RELEASE_VERSION, "title": title, "file_count": len(payload), "sha256": hashes,
                "access": "Directly distributed companion package; no public persistent identifier assigned",
                "credential_values_included": False}
    payload[PACKAGE_NAME + "/PACKAGE_MANIFEST.json"] = (json.dumps(manifest, indent=2) + "\n").encode()
    payload[PACKAGE_NAME + "/START_HERE.txt"] = (
        "Open papers/llm-personality-comparison/manuscript.html or template.pdf.\n"
        "Open supplement.html for all numerical tables, exact prompt, and requested settings.\n"
        "README.md and DATA_DICTIONARY.md give the retained-data reproduction route.\n"
        "FACT_CHECK.md and SENTENCE_AUDIT.md describe the current full-study factual/evidence checks.\n"
        "REVIEWER_REPORT.md preserves the preceding ALL-6 reviewer findings and responses.\n"
        "COPYEDIT_NOTES.md records the subsequent whole-paper and abstract copyedit.\n"
        "MULTI_PEER_REVIEW.md records the latest five-perspective review; REPRODUCING.md and requirements-reproduce.txt give tested dependencies.\n"
        "READER_REVIEW_50.md preserves the earlier 11-model revision's fifty simulated perspectives; it is historical.\n"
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
            with tempfile.TemporaryDirectory(prefix="ipip50-overall-reproduction-", dir=TEMP) as temporary:
                archive.extractall(temporary)
                working = Path(temporary) / PREFIX
                # Block Python network access while executing the retained-data
                # pipeline in an extracted copy without the local .env.
                runner = "import runpy,socket,sys; blocked=lambda *a,**k: (_ for _ in ()).throw(RuntimeError('Network disabled in reproduction')); socket.create_connection=blocked; socket.getaddrinfo=blocked; socket.socket.connect=blocked; socket.socket.connect_ex=blocked; sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0], run_name='__main__')"
                environment = {k: v for k, v in os.environ.items() if not any(token in k.upper() for token in ("API_KEY", "TOKEN", "SECRET", "PASSWORD", "CREDENTIAL"))}
                for command in (("analyze_overall.py",), ("overall_details.py",), ("request_provenance.py",), ("verify_request_provenance.py",), ("audit_test_participation.py",), ("deeper_analysis.py",),
                                ("verify_deeper_analysis.py",), ("verify_response_repair.py",), ("audit_unusable_responses.py", "--quiet"),
                                ("prepare_reader_edit.py",), ("completion_progress.py",), ("audit_pilot_integrity.py",), ("verify_publication_sources.py",),
                                ("generate_overall_supplement.py",), ("audit_copyedit.py", "--manuscript", "archive/v13_pre_multi_review/ipip50_comparison.md"), ("audit_multi_review.py", "--manuscript", "archive/v14_pre_abstract_edit/ipip50_comparison.md"), ("audit_abstract_edit.py",), ("verify_overall.py", "--pdf"), ("audit_overall_paper.py",)):
                    result = subprocess.run([sys.executable, "-B", "-c", runner, *command], cwd=working, env=environment, text=True, capture_output=True)
                    if result.returncode:
                        raise RuntimeError("Packaged reproduction failed for " + command[0] + "\n" + result.stderr)
                # Compare regenerated data bytes, not only a successful exit.
                for name in ("reported_profiles.csv", "coverage.csv", "common_item_agreement.csv", "model_configurations.csv", "domain_summary.csv", "coverage_sensitivity.csv", "joint_complete_profiles.csv", "request_provenance.csv", "supplement_tables.json"):
                    assert (working / "results/overall" / name).read_bytes() == (ROOT / "results/overall" / name).read_bytes(), "Reproduction changed " + name
                for name in ("test_participation.csv", *["deep/" + path.name for path in (ROOT / "results/overall/deep").glob("*.csv")]):
                    assert (working / "results/overall" / name).read_bytes() == (ROOT / "results/overall" / name).read_bytes(), "Reproduction changed " + name
                for name in ("supplement.html", "supplement.md", "manuscript.html"):
                    assert (working / name).read_bytes() == (ROOT / name).read_bytes(), "Reproduction changed " + name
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
    if args.export_parent:
        parent = args.export_parent.expanduser().resolve()
        destination = parent / PACKAGE_NAME
        if destination.exists():
            raise RuntimeError("Publication folder already exists; refusing to overwrite it: " + str(destination))
        parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(output) as archive:
            for member in archive.namelist():
                relative = Path(member)
                assert not relative.is_absolute() and ".." not in relative.parts and relative.parts[0] == PACKAGE_NAME
            archive.extractall(parent)
        for name, expected in hashes.items():
            assert hashlib.sha256((parent / name).read_bytes()).hexdigest() == expected
        paper_folder = destination / "papers/llm-personality-comparison"
        shutil.copy2(paper_folder / "template.pdf", destination / "LLM_Personality_Comparison.pdf")
        shutil.copy2(paper_folder / "supplement.html", destination / "Supplementary_Materials.html")
        shutil.copy2(paper_folder / "REVIEWER_REPORT.md", destination / "REVIEWER_REPORT.md")
        shutil.copy2(paper_folder / "COPYEDIT_NOTES.md", destination / "COPYEDIT_NOTES.md")
        shutil.copy2(paper_folder / "MULTI_PEER_REVIEW.md", destination / "MULTI_PEER_REVIEW.md")
        (destination / "README_PUBLISH.md").write_text(
            "# " + title + "\n\n"
            "**Vedang Ratan Vatsa**  \n[veda.ng](https://veda.ng)\n\n"
            "## Publication files\n\n"
            "- `LLM_Personality_Comparison.pdf`: current manuscript PDF.\n"
            "- `Supplementary_Materials.html`: full supplementary tables, settings, and questionnaire.\n"
            "- `REVIEWER_REPORT.md`: reviewer assessment and the revisions made in response.\n"
            "- `COPYEDIT_NOTES.md`: whole-paper copyedit and abstract simplification record.\n"
            "- `MULTI_PEER_REVIEW.md`: latest five-perspective review, responses, and unresolved research questions.\n"
            "- `papers/llm-personality-comparison/`: Markdown and LaTeX source, manuscript HTML, figures, raw records, results, analysis/verification code, protocols, references, and review history.\n"
            "- `papers/agent-infrastructure-stack/iclr2024_conference.sty`: the build's shared style dependency.\n"
            "- `PACKAGE_MANIFEST.json` and `EXPORT_MANIFEST.json`: file hashes.\n\n"
            "Run the reproduction commands from `papers/llm-personality-comparison/`; its README gives the full route. "
            "Credentials and transient lock files are excluded. The original paper reports the completed 55-configuration comparison. "
            "The separate instruction pilot remains unfinished and is clearly identified in its progress record; it is not presented as a completed result.\n")
        export_hashes = {str(path.relative_to(destination)): hashlib.sha256(path.read_bytes()).hexdigest()
                         for path in sorted(destination.rglob("*")) if path.is_file()}
        for path in destination.rglob("*"):
            if path.is_file():
                assert not path.name.startswith(".env"), "Credential file in export"
                assert not any(secret in path.read_bytes() for secret in secrets), "Credential material in export"
        write_json(destination / "EXPORT_MANIFEST.json", {"exported_at": now(), "version": RELEASE_VERSION,
                   "source_package_sha256": digest, "file_count_excluding_this_manifest": len(export_hashes),
                   "sha256": export_hashes, "credential_scan_passed": True})
        assert hashlib.sha256((destination / "LLM_Personality_Comparison.pdf").read_bytes()).hexdigest() == hashlib.sha256((ROOT / "template.pdf").read_bytes()).hexdigest()
        report["publication_folder"] = str(destination)
        report["publication_folder_files"] = len(export_hashes) + 1
        report["publication_folder_hashes_verified"] = True
    write_json(ROOT / "release/package_verification.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
