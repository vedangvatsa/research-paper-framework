#!/usr/bin/env python3
"""Archive the first draft and prepare the fixed twenty-model extension, no inference."""

import hashlib
import json
import shutil
from concurrent.futures import ThreadPoolExecutor

from api_support import ROOT, now, request, write_json
from collect import attempt_records, budget_total, envelope, load
from prepare_study import digest, select_endpoint

DATA = ROOT / "data/revision_v2"
SPECS = [
    ("OpenAI", "GPT-4.1 nano", "openai/gpt-4.1-nano"),
    ("OpenAI", "GPT-3.5 Turbo", "openai/gpt-3.5-turbo"),
    ("Google", "Gemma 3 4B", "google/gemma-3-4b-it"),
    ("Google", "Gemma 3 12B", "google/gemma-3-12b-it"),
    ("Google", "Gemma 3 27B", "google/gemma-3-27b-it"),
    ("Meta", "Llama 3.2 1B", "meta-llama/llama-3.2-1b-instruct"),
    ("Meta", "Llama 3.2 3B", "meta-llama/llama-3.2-3b-instruct"),
    ("Meta", "Llama 4 Scout", "meta-llama/llama-4-scout"),
    ("Alibaba", "Qwen2.5 7B", "qwen/qwen-2.5-7b-instruct"),
    ("Alibaba", "Qwen2.5 72B", "qwen/qwen-2.5-72b-instruct"),
    ("Alibaba", "Qwen3 32B", "qwen/qwen3-32b"),
    ("Mistral", "Mistral Nemo", "mistralai/mistral-nemo"),
    ("Mistral", "Mistral Small 2501", "mistralai/mistral-small-24b-instruct-2501"),
    ("Amazon", "Nova Lite", "amazon/nova-lite-v1"),
    ("Cohere", "Command A Plus", "cohere/command-a-plus"),
    ("NVIDIA", "Nemotron 3 Super", "nvidia/nemotron-3-super-120b-a12b"),
    ("Z.ai", "GLM 5.3 Flash", "z-ai/glm-5.3-flash"),
    ("MiniMax", "MiniMax M2.5", "minimax/minimax-m2.5"),
    ("Microsoft", "Phi-4", "microsoft/phi-4"),
    ("IBM", "Granite 4 Micro", "ibm-granite/granite-4.0-h-micro"),
]


def get_endpoints(model):
    result = request("https://openrouter.ai/api/v1/models/" + model + "/endpoints")
    write_json(DATA / "endpoints" / (model.replace("/", "__") + ".json"), {"checked_at": now(), **result})
    if result["status"] != 200:
        raise RuntimeError("Catalog request failed for " + model)
    return model, result["data"]["data"]["endpoints"]


def main():
    if (DATA / "candidates.json").exists():
        raise RuntimeError("Revision candidates already exist; preserve their history")
    archive = ROOT / "archive/v1"
    archive.mkdir(parents=True, exist_ok=True)
    for name in ("ipip50_comparison.md", "template.pdf", "template.tex", "build_tex.py", "README.md", "DRAFT_REVIEW.md", "research_protocol.md"):
        target = archive / name
        if not target.exists():
            shutil.copy2(ROOT / name, target)
    original = load(ROOT / "data/frozen_manifest.json")
    prompt = original["models"][0]["payload"]["messages"][0]["content"]
    assert hashlib.sha256(prompt.encode()).hexdigest() == original["prompt_sha256"]
    assert not {m["model"] for m in original["models"]}.intersection(m[2] for m in SPECS)
    with ThreadPoolExecutor(max_workers=4) as pool:
        catalogs = dict(pool.map(get_endpoints, [m[2] for m in SPECS]))
    models = []
    for index, (developer, label, model) in enumerate(SPECS, 21):
        endpoint = select_endpoint(catalogs[model], developer)
        prices = {k: float(endpoint["pricing"][k]) for k in ("prompt", "completion")}
        payload = {"model": model, "messages": [{"role": "user", "content": prompt}],
                   "temperature": 0.7, "stream": False,
                   "provider": {"only": [endpoint["tag"]], "order": [endpoint["tag"]],
                                "allow_fallbacks": False, "require_parameters": True,
                                "max_price": {k: v * 1e6 + 1e-8 for k, v in prices.items()}}}
        payload["max_tokens" if "max_tokens" in endpoint["supported_parameters"] else "max_completion_tokens"] = 1536
        if "reasoning" in endpoint["supported_parameters"]:
            payload["reasoning"] = {"enabled": False}
        models.append({"id": f"m{index}", "label": label, "developer": developer, "service": "openrouter",
                       "model": model, "provider": endpoint["provider_name"], "provider_tag": endpoint["tag"],
                       "url": "https://openrouter.ai/api/v1/chat/completions", "credential_name": "OPENROUTER_API_KEY",
                       "price_per_token": prices, "endpoint_snapshot": endpoint,
                       "payload": payload, "request_sha256": digest(payload)})
    balance = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
    assert balance["status"] == 200
    key = balance["data"]["data"]
    old_cost = budget_total(attempt_records())
    config = {"prepared_at": now(), "models": models, "repetitions": 10, "minimum_domain_n": 5,
              "schedule_seed": 20261006, "max_workers": 3, "minimum_launch_interval_seconds": 2,
              "operating_cap_usd": 0.48, "authorization_cap_usd": 0.5,
              "original_budget_accounted_usd": old_cost, "openrouter_initial_usage_usd": 0,
              "original_manifest_sha256": hashlib.sha256((ROOT / "data/frozen_manifest.json").read_bytes()).hexdigest(),
              "prompt_sha256": original["prompt_sha256"], "instrument_sha256": original["instrument_sha256"],
              "balance_at_prepare": {k: key[k] for k in ("usage", "limit", "limit_remaining")},
              "no_retry_full_envelope_forecast_usd": old_cost + 11 * sum(envelope(m) for m in models)}
    if config["no_retry_full_envelope_forecast_usd"] > .48:
        raise RuntimeError("Even the initial worst-case allocation does not fit the operating ceiling")
    write_json(DATA / "candidates.json", config)
    (DATA / "protocol_at_prepare.md").write_text((ROOT / "revision_protocol.md").read_text())
    print(json.dumps({k: v for k, v in config.items() if k != "models"}, indent=2))
    for model in models:
        print(model["id"], model["label"], model["provider_tag"])


if __name__ == "__main__":
    main()
