#!/usr/bin/env python3
"""Read-only roster/access/price reconnaissance; never purchases inference."""

import hashlib
import argparse
import json
import urllib.request

from api_support import ROOT, now, request, write_json
from fetch_fact_sources import SourceText
from modern_io import total
from frontier_access import activate


def main():
    activate()
    parser = argparse.ArgumentParser()
    parser.add_argument("--account-only", action="store_true")
    args = parser.parse_args()
    out = ROOT / "planning/overall"
    out.mkdir(parents=True, exist_ok=True)
    if args.account_only:
        check_account(out)
        return
    pages = []
    for name, url in (("aa_models", "https://artificialanalysis.ai/models"), ("aa_leaderboard", "https://artificialanalysis.ai/leaderboards/models")):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "ResearchRosterAudit/1.0"}), timeout=60) as response:
                body = response.read()
            text = body.decode("utf-8", errors="replace")
            (out / (name + ".html")).write_text(text)
            reader = SourceText()
            reader.feed(text)
            (out / (name + ".txt")).write_text(reader.text())
            pages.append({"url": url, "fetched_at": now(), "sha256": hashlib.sha256(body).hexdigest(), "status": 200})
        except Exception as exc:
            pages.append({"url": url, "status": "unavailable", "error": str(exc)})
    write_json(out / "aa_sources.json", pages)
    catalog = request("https://openrouter.ai/api/v1/models")
    assert catalog["status"] == 200
    write_json(out / "public_catalog.json", catalog["data"])
    patterns = ("claude-opus-5.5", "claude-fable-5.1", "mimo-v2.6-pro", "kimi-k3", "step-3", "gemini-3.5-pro", "gemini-3.8-pro")
    selected = [m for m in catalog["data"]["data"] if any(p in m["id"] for p in patterns)]
    records = []
    for model in selected:
        response = request("https://openrouter.ai/api/v1/models/" + model["id"] + "/endpoints")
        endpoints = response.get("data", {}).get("data", {}).get("endpoints", []) if response["status"] == 200 else []
        candidates = [e for e in endpoints if e.get("status") == 0 and "max_tokens" in e.get("supported_parameters", [])]
        candidates.sort(key=lambda e: 900 * float(e["pricing"]["prompt"]) + 800 * float(e["pricing"]["completion"]))
        records.append({"model": model["id"], "name": model["name"], "catalog": model, "endpoint_status": response["status"], "endpoints": candidates})
    write_json(out / "missing_frontier_candidates.json", records)
    check_account(out)
    for row in records:
        print(row["model"], [(e["tag"], e["pricing"]["prompt"], e["pricing"]["completion"]) for e in row["endpoints"][:3]])


def check_account(out):
    account = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
    safe = {"checked_at": now(), "project_conservative_ledger_usd": total(), "status": account["status"]}
    if account["status"] == 200:
        safe.update({key: account["data"]["data"].get(key) for key in ("usage", "limit", "limit_remaining")})
    write_json(out / "budget_access.json", safe)
    print(json.dumps(safe, indent=2))


if __name__ == "__main__":
    main()
