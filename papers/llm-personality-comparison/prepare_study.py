#!/usr/bin/env python3
"""Prepare dated metadata, exact instrument/prompt, and candidate requests."""

import hashlib
import json
import re
from concurrent.futures import ThreadPoolExecutor

from api_support import ROOT, now, request, write_json

SPECS = [
    ("OpenAI", "GPT-4.1 mini", "openrouter", "openai/gpt-4.1-mini"),
    ("OpenAI", "GPT-4o mini", "openrouter", "openai/gpt-4o-mini-2024-07-18"),
    ("OpenAI", "GPT-OSS 20B", "groq", "openai/gpt-oss-20b"),
    ("OpenAI", "GPT-OSS 120B", "groq", "openai/gpt-oss-120b"),
    ("Anthropic", "Claude Haiku 4.5", "openrouter", "anthropic/claude-haiku-4.5"),
    ("Google", "Gemini 2.5 Flash-Lite", "openrouter", "google/gemini-2.5-flash-lite"),
    ("Meta", "Llama 3.1 8B", "openrouter", "meta-llama/llama-3.1-8b-instruct"),
    ("Meta", "Llama 3.3 70B", "openrouter", "meta-llama/llama-3.3-70b-instruct"),
    ("Alibaba", "Qwen3 30B A3B", "openrouter", "qwen/qwen3-30b-a3b-instruct-2507"),
    ("Alibaba", "Qwen3 235B A22B", "openrouter", "qwen/qwen3-235b-a22b-2507"),
    ("Alibaba", "Qwen3.8 27B", "groq", "qwen/qwen3.8-27b"),
    ("Mistral", "Mistral Small 3.2", "openrouter", "mistralai/mistral-small-3.2-24b-instruct"),
    ("DeepSeek", "DeepSeek V3.2", "openrouter", "deepseek/deepseek-v3.2"),
    ("Cohere", "Command R7B", "cohere", "command-r7b-12-2024"),
    ("Cohere", "Command R", "cohere", "command-r-08-2024"),
    ("Amazon", "Nova Micro", "openrouter", "amazon/nova-micro-v1"),
    ("NVIDIA", "Nemotron 3 Nano", "openrouter", "nvidia/nemotron-3-nano-30b-a3b"),
    ("Z.ai", "GLM 4.7 Flash", "openrouter", "z-ai/glm-4.7-flash"),
    ("Moonshot", "Kimi K2 0905", "openrouter", "moonshotai/kimi-k2-0905"),
    ("MiniMax", "MiniMax-01", "openrouter", "minimax/minimax-01"),
]


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def endpoints(model):
    result = request("https://openrouter.ai/api/v1/models/" + model + "/endpoints")
    write_json(ROOT / "data/endpoints" / (model.replace("/", "__") + ".json"), {"checked_at": now(), **result})
    if result["status"] != 200:
        raise RuntimeError("Cannot inspect endpoints for " + model)
    return model, result["data"]["data"]["endpoints"]


def select_endpoint(records, developer):
    eligible = [e for e in records if e.get("status") == 0
                and not e["tag"].endswith(("/flex", "/fast", "/priority"))
                and "temperature" in e["supported_parameters"]
                and {"max_tokens", "max_completion_tokens"}.intersection(e["supported_parameters"])
                and float(e["pricing"]["prompt"]) >= 0
                and float(e["pricing"]["completion"]) >= 0]
    return min(eligible, key=lambda e: (
        1000 * float(e["pricing"]["prompt"]) + 600 * float(e["pricing"]["completion"]),
        e["provider_name"].lower() != developer.lower(), e["tag"],
    ))


def main():
    if (ROOT / "data/frozen_manifest.json").exists():
        raise RuntimeError("Study is frozen; do not regenerate candidates")
    if (ROOT / "data/candidates.json").exists():
        raise RuntimeError("Candidates already prepared; revise explicitly and retain history")
    items = json.loads((ROOT.parent / "llm-personality-profiles/audit/official_items.json").read_text())
    write_json(ROOT / "data/instrument.json", items)
    instruction = re.search(r"```text\n(.*?)\n```", (ROOT / "research_protocol.md").read_text(), re.S)[1]
    prompt = instruction + "\n\n" + "\n".join(f'{i["id"]}. {i["text"]}' for i in items)
    (ROOT / "data/prompt.txt").write_text(prompt + "\n")
    access = json.loads((ROOT / "data/access_check.json").read_text())
    groq = {m["id"]: m for m in access["groq"]["models"]}
    ids = [model if service == "openrouter" else "cohere/" + model
           for _, _, service, model in SPECS if service != "groq"]
    with ThreadPoolExecutor(max_workers=4) as pool:
        catalogs = dict(pool.map(endpoints, ids))
    models = []
    for index, (developer, label, service, model) in enumerate(SPECS, 1):
        payload = {"model": model, "messages": [{"role": "user", "content": prompt}],
                   "temperature": 0.7, "stream": False}
        if service == "openrouter":
            endpoint = select_endpoint(catalogs[model], developer)
            prices = endpoint["pricing"]
            payload["max_tokens" if "max_tokens" in endpoint["supported_parameters"] else "max_completion_tokens"] = 1536
            payload["provider"] = {
                "only": [endpoint["tag"]], "order": [endpoint["tag"]],
                "allow_fallbacks": False, "require_parameters": True,
                "max_price": {"prompt": float(prices["prompt"]) * 1e6 + 1e-8,
                              "completion": float(prices["completion"]) * 1e6 + 1e-8},
            }
            if "reasoning" in endpoint["supported_parameters"]:
                payload["reasoning"] = {"enabled": False}
            url, credential = "https://openrouter.ai/api/v1/chat/completions", "OPENROUTER_API_KEY"
            tag, provider = endpoint["tag"], endpoint["provider_name"]
        elif service == "groq":
            endpoint = groq[model]
            prices = endpoint["pricing"]
            payload.update({"max_completion_tokens": 1536, "include_reasoning": False,
                            "reasoning_effort": "low" if "gpt-oss" in model else "none"})
            url, credential = "https://api.groq.com/openai/v1/chat/completions", "GROQ_API_KEY"
            tag, provider = "groq", "Groq"
        else:
            assert access["cohere"]["valid"]
            assert model in {m["name"] for m in access["cohere"]["models"]}
            endpoint = select_endpoint(catalogs["cohere/" + model], "Cohere")
            prices = endpoint["pricing"]
            payload["max_tokens"] = 1536
            url, credential = "https://api.cohere.com/v2/chat", access["cohere"]["credential_name"]
            tag, provider = "cohere-direct", "Cohere"
        models.append({
            "id": f"m{index:02}", "label": label, "developer": developer,
            "service": service, "model": model, "provider": provider, "provider_tag": tag,
            "url": url, "credential_name": credential, "payload": payload,
            "price_per_token": {k: float(prices[k]) for k in ("prompt", "completion")},
            "price_source": "Groq authenticated catalog" if service == "groq" else "OpenRouter provider endpoint catalog",
            "endpoint_snapshot": endpoint, "request_sha256": digest(payload),
        })
    value = {"prepared_at": now(), "repetitions": 10, "schedule_seed": 20261005,
             "operating_cap_usd": 0.48, "authorization_cap_usd": 0.5,
             "openrouter_initial_usage_usd": access["openrouter"]["usage"],
             "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
             "instrument_sha256": digest(items), "models": models}
    write_json(ROOT / "data/candidates.json", value)
    for model in models:
        print(f'{model["id"]}: {model["label"]} | {model["service"]} | {model["provider_tag"]}')
    print(f"Prepared {len(models)} models from {len({m['developer'] for m in models})} developers; no inference")


if __name__ == "__main__":
    main()
