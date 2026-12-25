#!/usr/bin/env python3
"""Prepare a fixed recent-model panel under the user's cumulative $1 limit."""

import hashlib
import json
import shutil
from concurrent.futures import ThreadPoolExecutor

from api_support import ROOT, now, request, write_json

DATA = ROOT / "data/modern"
SPECS = [
    ("m41", "GPT-6 Astra", "OpenAI", "openai", "gpt-6-astra"),
    ("m42", "GPT-6 Luna", "OpenAI", "openai", "gpt-6-luna"),
    ("m43", "GPT-6.1 Sol", "OpenAI", "openai", "gpt-6.1-sol"),
    ("m44", "Claude Sonnet 5.5", "Anthropic", "openrouter", "anthropic/claude-sonnet-5.5"),
    ("m45", "Gemini 3.8 Flash", "Google", "gemini", "gemini-3.8-flash"),
    ("m46", "Gemini 3.5 Flash-Lite", "Google", "gemini", "gemini-3.5-flash-lite"),
    ("m47", "Gemini 3.1 Pro", "Google", "gemini", "gemini-3.1-pro-preview"),
    ("m48", "GLM 5.3 Prime", "Z.ai", "openrouter", "z-ai/glm-5.3-prime"),
    ("m49", "DeepSeek V4.1 Flash", "DeepSeek", "openrouter", "deepseek/deepseek-v4.1-flash"),
    ("m50", "Qwen3.8 Max Prime", "Alibaba", "openrouter", "qwen/qwen3.8-max-prime"),
    ("m51", "Grok 4.7", "SpaceXAI", "openrouter", "x-ai/grok-4.7"),
    ("m52", "MiniMax M3", "MiniMax", "openrouter", "minimax/minimax-m3"),
]


def endpoint_catalog(identifier):
    result = request("https://openrouter.ai/api/v1/models/" + identifier + "/endpoints")
    write_json(DATA / "endpoints" / (identifier.replace("/", "__") + ".json"), {"checked_at": now(), **result})
    assert result["status"] == 200
    return identifier, result["data"]["data"]["endpoints"]


def main():
    assert not (DATA / "candidates.json").exists(), "Candidates already recorded"
    archive = ROOT / "archive/v2"
    archive.mkdir(parents=True, exist_ok=True)
    for name in ("ipip50_comparison.md", "template.pdf", "template.tex", "build_tex.py", "README.md", "DRAFT_REVIEW.md"):
        if not (archive / name).exists():
            shutil.copy2(ROOT / name, archive / name)
    if not (archive / "results").exists():
        shutil.copytree(ROOT / "results/revision_v2", archive / "results")
    prior = json.loads((ROOT / "data/frozen_manifest.json").read_text())
    prompt = prior["models"][0]["payload"]["messages"][0]["content"]
    data = request("https://openrouter.ai/api/v1/models")
    assert data["status"] == 200
    index = {m["id"]: m for m in data["data"]["data"]}
    direct = json.loads((ROOT / "planning/direct_access.json").read_text())
    native_openai = {m["id"] for m in direct["openai"]["models"]}
    native_google = {m["name"].removeprefix("models/") for m in direct["gemini"]["models"]}
    with ThreadPoolExecutor(max_workers=4) as pool:
        catalogs = dict(pool.map(endpoint_catalog, [m[4] for m in SPECS if m[3] == "openrouter"]))
    models = []
    for identifier, label, developer, service, model in SPECS:
        config = {"id": identifier, "label": label, "developer": developer, "service": service,
                  "model": model, "max_output_tokens": 4096}
        catalog_id = model if service == "openrouter" else ("openai/" if service == "openai" else "google/") + model
        metadata = index[catalog_id]
        config["catalog_metadata"] = metadata
        if service == "openai":
            assert model in native_openai
            config["reasoning_effort"] = "none" if model == "gpt-6-luna" else "low"
            if model == "gpt-6-astra":
                config["rates"] = {"input": 5 / 1e6, "output": 25 / 1e6}
                config["service_tier"] = "flex"
            elif model == "gpt-6.1-sol":
                config["rates"] = {"input": 1 / 1e6, "output": 5 / 1e6}
                config["service_tier"] = "flex"
            else:
                config["rates"] = {"input": .1 / 1e6, "output": .5 / 1e6}
            config["price_source"] = "https://platform.openai.com/docs/models/" + model
        elif service == "gemini":
            assert model in native_google
            config["rates"] = {"input": float(metadata["pricing"]["prompt"]), "output": float(metadata["pricing"]["completion"])}
            config["thinking_config"] = {"thinkingLevel": "LOW", "includeThoughts": False}
            config["price_source"] = "Recorded public model-catalog token rates; direct invoice unverified"
        else:
            usable = [e for e in catalogs[model] if e.get("status") == 0 and "max_tokens" in e["supported_parameters"]
                      and not e["tag"].endswith(("/flex", "/fast", "/priority", "/ultrafast"))]
            endpoint = min(usable, key=lambda e: (650 * float(e["pricing"]["prompt"]) + 400 * float(e["pricing"]["completion"]),
                                                e["provider_name"].casefold() != developer.casefold(), e["tag"]))
            config["rates"] = {"input": float(endpoint["pricing"]["prompt"]), "output": float(endpoint["pricing"]["completion"])}
            config["provider_tag"] = endpoint["tag"]
            config["endpoint_snapshot"] = endpoint
            config["json_mode"] = "response_format" in endpoint["supported_parameters"]
            if "reasoning_effort" in endpoint["supported_parameters"]:
                config["reasoning_request"] = {"effort": "low", "exclude": True}
            elif "reasoning" in endpoint["supported_parameters"]:
                config["reasoning_request"] = {"enabled": False, "exclude": True}
            config["price_source"] = "Recorded endpoint catalog rates"
        models.append(config)
    record = {"prepared_at": now(), "models": models, "main_attempts_per_model": 5, "minimum_domain_n": 3,
              "prompt": prompt, "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
              "schedule_seed": 20261007, "budget_authorized_usd": 1.0, "budget_operating_usd": .98,
              "historical_ledger_usd": .22658041131,
              "response_selection": "Explicit trait-wise coverage; no whole-model complete-profile exclusion"}
    write_json(DATA / "candidates.json", record)
    (DATA / "protocol_at_prepare.md").write_text((ROOT / "modern_protocol.md").read_text())
    for model in models:
        print(model["id"], model["label"], model["service"], model.get("provider_tag", "direct"))


if __name__ == "__main__":
    main()
