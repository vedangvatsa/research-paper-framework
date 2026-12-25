#!/usr/bin/env python3
"""Free metadata/access checks and scenario pricing; never calls inference."""

import json
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from decimal import Decimal

from api_support import ROOT, now, request, write_json
from frontier_access import activate
from overall_details import rows


def canonical(identifier):
    if "/" in identifier:
        return identifier
    if identifier.startswith("gemini-"):
        return "google/" + identifier
    if identifier.startswith("command-"):
        return "cohere/" + identifier
    return "openai/" + identifier


def main():
    activate()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = ROOT / "planning/completion_followup" / ("access-" + stamp)
    out.mkdir(parents=True, exist_ok=False)
    account = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
    safe = {"checked_at": now(), "status": account["status"]}
    if account["status"] == 200:
        safe.update({k: account["data"]["data"].get(k) for k in ("usage", "limit", "limit_remaining")})
    write_json(out / "router_account.json", safe)
    catalog_response = request("https://openrouter.ai/api/v1/models")
    assert catalog_response["status"] == 200
    catalog = {r["id"]: r for r in catalog_response["data"]["data"]}
    write_json(out / "catalog.json", catalog_response)
    candidates = rows("candidates.csv")

    def inspect(candidate):
        identifier = canonical(candidate["api_id"])
        metadata = catalog.get(identifier)
        result = {"model_id": candidate["model_id"], "model": candidate["model"], "catalog_id": identifier,
                  "catalog_match": metadata is not None}
        if metadata is None:
            return result
        response = request("https://openrouter.ai/api/v1/models/" + identifier + "/endpoints", timeout=45)
        write_json(out / (candidate["model_id"] + "_endpoints.json"), response)
        endpoints = response.get("data", {}).get("data", {}).get("endpoints", []) if response["status"] == 200 else []
        usable = [e for e in endpoints if e.get("status") == 0 and "max_tokens" in e.get("supported_parameters", [])
                  and not any(word in e.get("tag", "") for word in ("/priority", "/fast", "/flex", "/turbo", "/nitro"))]
        usable.sort(key=lambda e: 1600 * float(e["pricing"]["prompt"]) + 1500 * float(e["pricing"]["completion"]))
        result.update({"endpoint_status": response["status"], "active_endpoints": len(usable), "reasoning": metadata.get("reasoning", {}),
                       "endpoint_options": [{k: e.get(k) for k in ("tag", "pricing", "supported_parameters", "max_completion_tokens", "quantization")} for e in usable[:3]]})
        if usable:
            endpoint = usable[0]
            prices = {k: Decimal(str(endpoint["pricing"][k])) for k in ("prompt", "completion")}
            assert all(v.is_finite() and v >= 0 for v in prices.values())
            cap = 4096 if metadata.get("reasoning") else 2048
            cap = {"m37": 16384, "m47": 8192, "m55": 32768}.get(candidate["model_id"], cap)
            if endpoint.get("max_completion_tokens") and cap > endpoint["max_completion_tokens"]:
                result["cap_exceeds_endpoint_limit"] = True
                return result
            # Planning scenario, not an invoice or frozen execution plan. The
            # input bound includes a 1,500-byte allowance for revised framing.
            prompt = json.loads((ROOT / "data/modern/frozen_manifest.json").read_text())["prompt"]
            overhead_bound = len(prompt.encode()) + 1500 + 1024
            reserve = Decimal("1.05") * (overhead_bound * prices["prompt"] * Decimal("1.25") + cap * prices["completion"])
            expected_output = 12000 if candidate["model_id"] == "m55" else 6000 if candidate["model_id"] == "m37" else 1500 if metadata.get("reasoning") else 700
            expected_output = min(expected_output, cap)
            forecast = Decimal("1.25") * (1600 * prices["prompt"] + expected_output * prices["completion"])
            result.update({"quote_provider": endpoint["tag"], "input_usd_per_million": float(prices["prompt"] * 1000000),
                           "output_usd_per_million": float(prices["completion"] * 1000000), "proposed_output_cap": cap,
                           "per_request_envelope_usd": float(reserve), "scenario_per_request_usd": float(forecast)})
        return result

    with ThreadPoolExecutor(max_workers=4) as pool:
        quotes = list(pool.map(inspect, candidates))
    write_json(out / "quotes.json", quotes)
    priced = [r for r in quotes if "per_request_envelope_usd" in r]
    pilot_ids = {"m07", "m25", "m26", "m37", "m41", "m42", "m44", "m46", "m47", "m50", "m53", "m54", "m55", "m56"}
    scenarios = []
    for name, group in (("14-candidate pilot", [r for r in priced if r["model_id"] in pilot_ids]), ("whole screened roster", priced)):
        for conditions, repetitions in ((2, 3), (3, 3), (3, 5)):
            # One excluded setup per configuration plus the fixed main schedule.
            calls = 1 + conditions * repetitions
            scenarios.append({"scope": name, "priced_models": len(group), "conditions": conditions, "repetitions_per_condition": repetitions,
                              "calls_including_one_setup_per_model": calls * len(group),
                              "forecast_with_25pct_margin_usd": sum(r["scenario_per_request_usd"] * calls for r in group),
                              "sum_of_full_successful_call_envelopes_usd": sum(r["per_request_envelope_usd"] * calls for r in group)})
    summary = {"checked_at": now(), "metadata_only": True, "router_account": safe, "screened_models": len(candidates), "priced_models": len(priced),
               "unpriced": [{k: r.get(k) for k in ("model_id", "model", "catalog_id", "catalog_match", "endpoint_status", "active_endpoints")} for r in quotes if r not in priced],
               "scenarios": scenarios,
               "prior_cumulative_conservative_usd": json.loads((ROOT / "results/overall/budget.json").read_text())["conservative_ledger_usd"],
               "limits": "Planning forecasts use fresh public catalog/endpoints and assumed usage, not confirmed invoices. They exclude repairs beyond one setup and retries. Routes/controls still require frozen selection and successful setup; catalog absence does not prove native API unavailability."}
    write_json(out / "summary.json", summary)
    write_json(ROOT / "planning/completion_followup/latest_access.json", {"directory": str(out.relative_to(ROOT)), "summary": summary})
    print(json.dumps(summary, indent=2))
    for mid in ("m37", "m47", "m55"):
        row = next(r for r in quotes if r["model_id"] == mid)
        print(json.dumps(row, indent=2))


if __name__ == "__main__":
    main()
