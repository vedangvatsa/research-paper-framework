#!/usr/bin/env python3
"""Read account/catalog metadata without inference or exposing account IDs."""

from api_support import ROOT, now, request, write_json


def main():
    output = {"checked_at": now(), "inference_requests": 0}
    result = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
    fields = ("limit", "limit_remaining", "usage", "is_free_tier")
    output["openrouter"] = {
        "status": result["status"],
        **{k: v for k, v in result["data"].get("data", {}).items() if k in fields},
    }
    catalog = request("https://openrouter.ai/api/v1/models")
    write_json(ROOT / "data/openrouter_catalog.json", {"checked_at": now(), **catalog})
    result = request("https://api.groq.com/openai/v1/models", "GROQ_API_KEY")
    output["groq"] = {
        "status": result["status"],
        "models": result["data"].get("data", []),
    }
    checks = []
    cohere_key = "COHERE_API_KEY"
    for name in ["COHERE_API_KEY"] + [f"COHERE_API_KEY_ALT{i}" for i in range(1, 5)]:
        result = request("https://api.cohere.com/v1/check-api-key", name, {})
        checks.append({"credential_name": name, "status": result["status"], "valid": result["data"].get("valid", False)})
        if result["data"].get("valid"):
            cohere_key = name
            break
    output["cohere"] = {
        "status": result["status"], "valid": result["data"].get("valid", False),
        "credential_name": cohere_key, "checks": checks,
    }
    result = request("https://api.cohere.com/v1/models?endpoint=chat&page_size=1000", cohere_key)
    output["cohere"].update({
        "catalog_status": result["status"], "models": result["data"].get("models", []),
        "next_page_token": result["data"].get("next_page_token"),
    })
    write_json(ROOT / "data/access_check.json", output)
    write_json(ROOT / "data/access_checks" / (now().replace(":", "-") + ".json"), output)
    import json
    summary = {**output, "groq": {"status": output["groq"]["status"], "models": [m["id"] for m in output["groq"]["models"]]}}
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
