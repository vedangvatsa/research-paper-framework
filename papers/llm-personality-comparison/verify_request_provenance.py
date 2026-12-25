#!/usr/bin/env python3
"""Independently reconstruct the provenance disclosure from saved main runs."""

import hashlib
import json
from collections import Counter
from datetime import datetime, timezone

from api_support import ROOT, now, write_json
from full_audit import check
from overall_details import OUT, rows
from verify_overall import BATCHES


def verify():
    actual = {r["model_id"]: r for r in rows("request_provenance.csv")}
    expected_ids, request_total, routed, pinned = set(), 0, 0, 0
    for _, relative, planned in BATCHES:
        directory = ROOT / relative
        manifest = json.loads((directory / "frozen_manifest.json").read_text())
        runs = [json.loads(p.read_text()) for p in (directory / "runs").glob("main-*.json")]
        check({r["unit"] for r in runs} == {r["unit"] for r in manifest["schedule"]}, "Provenance main-run roster differs")
        for model in manifest["models"]:
            mid = model["id"]
            expected_ids.add(mid)
            selected = [r for r in runs if r["model_id"] == mid]
            check(len(selected) == planned, "Provenance administration count differs")
            names = [name for run in selected for name in run.get("attempt_ids", run.get("attempt_units", []))]
            check(len(names) == len(set(names)), "Duplicated provenance request")
            records = [json.loads((directory / "attempts" / (name + ".json")).read_text()) for name in names]
            for record in records:
                identifier = record["model_id"] if "model_id" in record else record["config"]["id"]
                check(identifier == mid and record["service"] == model["service"], "Provenance identity/service differs")
            request_total += len(records)
            target = actual[mid]
            check(target["model"] == model["label"] and target["service"] == model["service"], "Provenance label differs")
            check(int(target["main_administrations"]) == planned and int(target["request_records"]) == len(records), "Provenance request totals differ")
            constraint = json.loads(target["provider_constraints"])
            if model["service"] == "openrouter":
                routed += 1
                for record in records:
                    provider = record["request"].get("provider", {})
                    expected = {k: v for k, v in provider.items() if k in {"only", "order", "allow_fallbacks", "require_parameters"}}
                    check(constraint == expected, "Requested routing constraint differs")
                pinned += len(constraint.get("only", [])) == 1 and constraint.get("allow_fallbacks") is False
            else:
                check(constraint is None, "Direct API mislabeled with router restrictions")
            check(all(str(r["request"].get("service_tier", "Not requested")) == target["requested_service_tier"] for r in records), "Service-tier request differs")
            labels = []
            for record in records:
                body = (record.get("response") or {}).get("data") or {}
                value = body.get("provider") if isinstance(body, dict) else None
                if isinstance(value, str) and value:
                    labels.append(value)
            check(dict(Counter(labels)) == json.loads(target["returned_provider_counts"]), "Returned provider labels differ")
            check(int(target["provider_field_missing"]) == len(records) - len(labels), "Missing provider labels were inferred or lost")
            times = [datetime.fromisoformat(r["started_at"]) for r in records]
            check(all(t.tzinfo is not None for t in times), "Unzoned request timestamp")
            for field, value in (("first_request_utc", min(times)), ("last_request_utc", max(times))):
                expected = value.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
                check(target[field] == expected, "Collection window differs")
    check(set(actual) == expected_ids, "Provenance model roster differs")
    summary = json.loads((OUT / "request_provenance_summary.json").read_text())
    for name, digest in summary["source_sha256"].items():
        check(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, "Provenance source changed")
    check(summary["main_request_records_including_retries"] == request_total and summary["single_tag_no_fallback_configurations"] == pinned, "Provenance summary differs")
    check(summary["models"] == len(actual) and summary["main_administrations"] == sum(int(r["main_administrations"]) for r in actual.values()), "Provenance summary population differs")
    check(summary["service_model_counts"] == dict(Counter(r["service"] for r in actual.values())), "Provenance service summary differs")
    check(summary["routed_configurations"] == routed and summary["configurations_with_multiple_returned_provider_labels"] == [r["model"] for r in actual.values() if len(json.loads(r["returned_provider_counts"])) > 1], "Provenance routing summary differs")
    check(summary["first_main_request_utc"] == min(r["first_request_utc"] for r in actual.values()) and summary["last_main_request_utc"] == max(r["last_request_utc"] for r in actual.values()), "Provenance overall window differs")
    return {"models": len(actual), "main_request_records": request_total, "routed_configurations": routed,
            "single_tag_no_fallback_configurations": pinned, "independent_metadata_reconstruction": True,
            "csv_sha256": hashlib.sha256((OUT / "request_provenance.csv").read_bytes()).hexdigest()}


def verify_table(table):
    verify()
    expected = []
    for r in rows("request_provenance.csv"):
        expected.append([r["model"], r["service"], r["request_records"],
                         "Direct API" if r["provider_constraints"] == "null" else r["provider_constraints"],
                         r["returned_provider_counts"], r["provider_field_missing"], r["requested_service_tier"],
                         r["first_request_utc"], r["last_request_utc"]])
    check(table["rows"] == expected, "Supplementary routing/window table differs")


if __name__ == "__main__":
    result = {"checked_at": now(), **verify()}
    write_json(OUT / "request_provenance_verification.json", result)
    print(json.dumps(result, indent=2))
