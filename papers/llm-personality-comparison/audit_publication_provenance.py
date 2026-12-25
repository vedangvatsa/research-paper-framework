#!/usr/bin/env python3
"""Read-only identity/receipt and exported-folder audit; no generation calls."""

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

from api_support import ROOT, now, write_json
from full_audit import check
from verify_overall import BATCHES


def load(path):
    return json.loads(path.read_text())


def canonical(model, service):
    if "/" in model:
        return model
    return {"openai": "openai/", "gemini": "google/", "cohere": "cohere/"}.get(service, "") + model


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--export", type=Path, default=Path.home() / "Downloads/Paper to publish/LLM_Personality_Research_ALL-4")
    parser.add_argument("--output", type=Path, default=ROOT / "results/factcheck_all5/provenance.json", help="Report path; use a separate path when checking a later export")
    args = parser.parse_args()
    export = args.export
    manifest = load(export / "EXPORT_MANIFEST.json")
    bad = []
    for name, digest in manifest["sha256"].items():
        path = export / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            bad.append(name)
    check(not bad, "Exported files differ from their recorded hashes: " + repr(bad))
    unchanged = []
    prefix = "papers/llm-personality-comparison/"
    for name, digest in manifest["sha256"].items():
        if not name.startswith(prefix):
            continue
        relative = name[len(prefix):]
        retained_data = relative.startswith("data/")
        scientific_csv = relative.startswith("results/overall/") and relative.endswith(".csv")
        current_figure = relative.startswith("figures/overall/")
        if retained_data or scientific_csv or current_figure:
            check((ROOT / relative).is_file() and hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() == digest,
                  "Local retained data/analysis differs from inspected export: " + relative)
            unchanged.append(relative)
    source_manifest = load(ROOT / "literature/factcheck_all5/source_manifest.json")
    for row in source_manifest:
        if row.get("file"):
            check(hashlib.sha256((ROOT / "literature/factcheck_all5" / row["file"]).read_bytes()).hexdigest() == row["sha256"], "Fresh source hash mismatch")
    catalog = {row["id"]: row for row in load(ROOT / "literature/factcheck_all5/public_model_catalog.json")["data"]}
    identities, receipts, statuses = [], [], Counter()
    for batch, relative, repeats in BATCHES:
        folder = ROOT / relative
        frozen = load(folder / "frozen_manifest.json")
        legacy = batch in ("original", "extension")
        by_model = defaultdict(list)
        for entry in frozen["schedule"]:
            run = load(folder / "runs" / (entry["unit"] + ".json"))
            terminal = run["terminal_attempt_id" if legacy else "terminal_unit"]
            record = load(folder / "attempts" / (terminal + ".json"))
            by_model[entry["model_id"]].append(record)
            statuses[str(record.get("response", {}).get("status"))] += 1
            body = record.get("response", {}).get("data", {})
            receipt = body.get("id", body.get("responseId"))
            if receipt:
                receipts.append((record["service"], receipt))
        for model in frozen["models"]:
            observations = by_model[model["id"]]
            returned = Counter()
            absent = 0
            for record in observations:
                response = record.get("response", {})
                body = response.get("data", {})
                if response.get("status") == 200 and not body.get("error"):
                    identity = body.get("model", body.get("modelVersion"))
                    if identity:
                        returned[identity] += 1
                    else:
                        absent += 1
            identifier = canonical(model["model"], model["service"])
            acceptable = {model["model"], model.get("payload", {}).get("model", model["model"])}
            identities.append({"model_id": model["id"], "label": model["label"], "requested_identifier": model["model"],
                               "catalog_identifier": identifier, "fresh_catalog_match": identifier in catalog,
                               "fresh_catalog_name": catalog.get(identifier, {}).get("name"), "main_slots": len(observations),
                               "returned_identifiers": dict(returned), "successful_responses_without_model_field": absent,
                               "returned_label_deviations": sorted(set(returned) - acceptable),
                               "evidence_scope": "Requested/returned API labels and public catalog, not independently inspected weights"})
    check(len(receipts) == len(set(receipts)), "Duplicate terminal generation ID")
    report = {"checked_at": now(), "export_directory": str(export), "export_hashes_verified": len(manifest["sha256"]),
              "export_version": manifest["version"], "retained_data_analysis_and_figures_matching_export": len(unchanged),
              "current_export_pdf_sha256": hashlib.sha256((export / "LLM_Personality_Comparison.pdf").read_bytes()).hexdigest(),
              "model_configurations": len(identities), "catalog_matches": sum(r["fresh_catalog_match"] for r in identities),
              "models_with_returned_identity_labels": sum(bool(r["returned_identifiers"]) for r in identities),
              "models_without_returned_identity_labels": [r["label"] for r in identities if not r["returned_identifiers"]],
              "unique_terminal_generation_ids": len(receipts), "terminal_http_statuses": dict(statuses),
              "identity_deviations": [r for r in identities if r["returned_label_deviations"] or not r["fresh_catalog_match"]],
              "identities": identities, "source_fetch_failures": [r for r in source_manifest if r["status"] != 200],
              "limits": "Stored receipts and public documentation do not prove immutable backend weights, hidden configuration, or invoices. Source content is reviewed separately from transport status/hash checks."}
    write_json(args.output, report)
    print(json.dumps({k: v for k, v in report.items() if k != "identities"}, indent=2))


if __name__ == "__main__":
    main()
