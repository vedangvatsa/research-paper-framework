#!/usr/bin/env python3
"""Publish main-request routing and collection metadata without inference calls."""

import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone

from api_support import ROOT, now, write_json
from analyze_results import write_csv
from verify_overall import BATCHES

OUT = ROOT / "results/overall"
ROUTING_FIELDS = ("only", "order", "allow_fallbacks", "require_parameters")


def compact(value):
    return json.dumps(value, sort_keys=True)


def summarize(model, records, administrations):
    assert records and all(r.get("model_id", r.get("config", {}).get("id")) == model["id"] for r in records)
    services = {r["service"] for r in records}
    assert services == {model["service"]}, "API service changed within configuration"
    service = model["service"]
    controls, tiers, providers, dates = set(), set(), Counter(), []
    absent = 0
    for record in records:
        request = record["request"]
        provider = request.get("provider", {})
        controls.add(compact({key: provider[key] for key in ROUTING_FIELDS if key in provider}) if service == "openrouter" else "null")
        tiers.add(str(request.get("service_tier", "Not requested")))
        body = (record.get("response") or {}).get("data") or {}
        label = body.get("provider") if isinstance(body, dict) else None
        if isinstance(label, str) and label:
            providers[label] += 1
        else:
            absent += 1
        value = datetime.fromisoformat(record["started_at"])
        assert value.tzinfo is not None, "Request timestamp has no time zone"
        dates.append(value.astimezone(timezone.utc))
    assert len(controls) == 1 and len(tiers) == 1, "Requested routing/tier changed within configuration"
    return {"model_id": model["id"], "model": model["label"], "service": service,
            "main_administrations": administrations, "request_records": len(records),
            "provider_constraints": next(iter(controls)), "returned_provider_counts": compact(dict(providers)),
            "provider_field_missing": absent, "requested_service_tier": next(iter(tiers)),
            "first_request_utc": min(dates).isoformat(timespec="microseconds").replace("+00:00", "Z"),
            "last_request_utc": max(dates).isoformat(timespec="microseconds").replace("+00:00", "Z")}


def main():
    hashes, output, seen = {}, [], set()

    def read(path):
        raw = path.read_bytes()
        hashes[str(path.relative_to(ROOT))] = hashlib.sha256(raw).hexdigest()
        return json.loads(raw)

    for batch, relative, planned in BATCHES:
        folder = ROOT / relative
        manifest = read(folder / "frozen_manifest.json")
        records, administrations = defaultdict(list), Counter()
        for entry in manifest["schedule"]:
            run = read(folder / "runs" / (entry["unit"] + ".json"))
            administrations[run["model_id"]] += 1
            for name in run.get("attempt_ids", run.get("attempt_units", [])):
                path = folder / "attempts" / (name + ".json")
                assert path not in seen, "Request record belongs to multiple main administrations"
                seen.add(path)
                records[run["model_id"]].append(read(path))
        for model in manifest["models"]:
            assert administrations[model["id"]] == planned
            output.append(summarize(model, records[model["id"]], planned))
    write_csv(OUT / "request_provenance.csv", output)
    routed = [r for r in output if r["service"] == "openrouter"]
    pinned = [r for r in routed if len(json.loads(r["provider_constraints"]).get("only", [])) == 1 and json.loads(r["provider_constraints"]).get("allow_fallbacks") is False]
    report = {"generated_at": now(), "models": len(output), "main_administrations": sum(r["main_administrations"] for r in output),
              "main_request_records_including_retries": len(seen), "service_model_counts": dict(Counter(r["service"] for r in output)),
              "routed_configurations": len(routed), "single_tag_no_fallback_configurations": len(pinned),
              "configurations_with_multiple_returned_provider_labels": [r["model"] for r in output if len(json.loads(r["returned_provider_counts"])) > 1],
              "first_main_request_utc": min(r["first_request_utc"] for r in output), "last_main_request_utc": max(r["last_request_utc"] for r in output),
              "source_sha256": hashes,
              "scope": "Recorded main-request metadata including retries; requested restrictions and returned labels do not establish immutable weights, hardware, or routing implementation. No setup/pilot records or new observations."}
    write_json(OUT / "request_provenance_summary.json", report)
    print(json.dumps({k: v for k, v in report.items() if k != "source_sha256"}, indent=2))


if __name__ == "__main__":
    main()
