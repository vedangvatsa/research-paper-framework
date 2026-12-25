#!/usr/bin/env python3
"""Explicit, archived technical amendments before the main-study freeze."""

import argparse
import json
import hashlib
import re

from api_support import ROOT, now, write_json
from prepare_study import digest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--endpoint")
    parser.add_argument("--max-tokens", type=int)
    parser.add_argument("--prompt-from-protocol", action="store_true")
    parser.add_argument("--reason", required=True)
    args = parser.parse_args()
    data = ROOT / "data"
    if (data / "frozen_manifest.json").exists():
        raise RuntimeError("Main study is frozen")
    config = json.loads((data / "candidates.json").read_text())
    previous = digest(config)
    write_json(data / "candidate_history" / (previous + ".json"), config)
    if args.prompt_from_protocol:
        assert args.model == "all"
        items = json.loads((data / "instrument.json").read_text())
        instruction = re.search(r"```text\n(.*?)\n```", (ROOT / "research_protocol.md").read_text(), re.S)[1]
        prompt = instruction + "\n\n" + "\n".join(f'{i["id"]}. {i["text"]}' for i in items)
        (data / "prompt.txt").write_text(prompt + "\n")
        for model in config["models"]:
            model["payload"]["messages"] = [{"role": "user", "content": prompt}]
            model["request_sha256"] = digest(model["payload"])
        config["prompt_sha256"] = hashlib.sha256(prompt.encode()).hexdigest()
        config.setdefault("amendments", []).append({"at": now(), "model_id": "all", "reason": args.reason,
                                                   "previous_config_sha256": previous})
        write_json(data / "candidates.json", config)
        print("Recorded common output-format clarification for all candidates")
        return
    model = next(m for m in config["models"] if m["id"] == args.model)
    if args.endpoint:
        assert model["service"] == "openrouter"
        source = data / "endpoints" / (model["model"].replace("/", "__") + ".json")
        endpoint = next(e for e in json.loads(source.read_text())["data"]["data"]["endpoints"] if e["tag"] == args.endpoint)
        assert endpoint["status"] == 0
        model.update({"provider_tag": endpoint["tag"], "provider": endpoint["provider_name"],
                      "endpoint_snapshot": endpoint,
                      "price_per_token": {k: float(endpoint["pricing"][k]) for k in ("prompt", "completion")}})
        provider = model["payload"]["provider"]
        provider["only"] = provider["order"] = [args.endpoint]
        provider["max_price"] = {k: v * 1e6 + 1e-8 for k, v in model["price_per_token"].items()}
    if args.max_tokens:
        field = "max_tokens" if "max_tokens" in model["payload"] else "max_completion_tokens"
        model["payload"][field] = args.max_tokens
    model["request_sha256"] = digest(model["payload"])
    config.setdefault("amendments", []).append({"at": now(), "model_id": args.model,
                                               "reason": args.reason, "previous_config_sha256": previous})
    write_json(data / "candidates.json", config)
    print("Recorded pre-main technical amendment for", args.model)


if __name__ == "__main__":
    main()
