#!/usr/bin/env python3
"""Record setup-only compatibility amendments without changing questionnaire content."""

import argparse

from api_support import ROOT, now, write_json
from collect import load
from prepare_study import digest, select_endpoint


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--mandatory-reasoning", action="store_true")
    parser.add_argument("--max-tokens", type=int)
    parser.add_argument("--next-endpoint", action="store_true")
    parser.add_argument("--reason", required=True)
    args = parser.parse_args()
    directory = ROOT / "data/revision_v2"
    assert not (directory / "frozen_manifest.json").exists()
    config = load(directory / "candidates.json")
    previous = digest(config)
    write_json(directory / "candidate_history" / (previous + ".json"), config)
    model = next(m for m in config["models"] if m["id"] == args.model)
    if args.next_endpoint:
        snapshot = load(directory / "endpoints" / (model["model"].replace("/", "__") + ".json"))
        alternatives = [e for e in snapshot["data"]["data"]["endpoints"] if e["tag"] != model["provider_tag"]]
        endpoint = select_endpoint(alternatives, model["developer"])
        prices = {k: float(endpoint["pricing"][k]) for k in ("prompt", "completion")}
        model.update({"provider": endpoint["provider_name"], "provider_tag": endpoint["tag"],
                      "price_per_token": prices, "endpoint_snapshot": endpoint})
        model["payload"]["provider"].update({"only": [endpoint["tag"]], "order": [endpoint["tag"]],
                                               "max_price": {k: v * 1e6 + 1e-8 for k, v in prices.items()}})
    if args.mandatory_reasoning:
        model["payload"]["reasoning"] = {"enabled": True, "exclude": True}
    if args.max_tokens:
        field = "max_tokens" if "max_tokens" in model["payload"] else "max_completion_tokens"
        model["payload"][field] = args.max_tokens
    model["request_sha256"] = digest(model["payload"])
    config.setdefault("amendments", []).append({"at": now(), "model_id": args.model, "reason": args.reason,
                                               "previous_config_sha256": previous})
    write_json(directory / "candidates.json", config)
    print("Archived compatibility amendment for", args.model, model["provider_tag"], model["price_per_token"])


if __name__ == "__main__":
    main()
