"""Separate, resumable receipt ledger for the additional-dollar follow-up."""

import fcntl
import hashlib
import json
import math
import threading
import time
from decimal import Decimal

from api_support import ROOT, now, request, write_json
from modern_io import normalized_response

DATA = ROOT / "data/completion_pilot"
GATE = threading.Lock()


class PreSendStop(RuntimeError):
    """A gate stopped a request before any generation was sent."""


def load(path):
    return json.loads(path.read_text())


def spent():
    return sum((Decimal(str(r.get("budget_usd", r["reserved_usd"]))) for path in (DATA / "attempts").glob("*.json") for r in [load(path)]), Decimal(0))


def envelope(config, prompt):
    rates = {k: Decimal(str(config["rates"][k])) for k in ("input", "output")}
    if not all(v.is_finite() and v >= 0 for v in rates.values()):
        raise ValueError("Invalid rate")
    cap = config["max_output_tokens"]
    if type(cap) is not int or cap <= 0:
        raise ValueError("Invalid output cap")
    return Decimal("1.05") * ((len(prompt.encode()) + 1024) * rates["input"] * Decimal("1.25") + cap * rates["output"])


def payload(config, prompt):
    if config.get("mandatory_reasoning") and config.get("reasoning_request", {}).get("enabled") is False:
        raise ValueError("Cannot disable mandatory reasoning")
    value = {"model": config["model"], "messages": [{"role": "user", "content": prompt}],
             "max_tokens": config["max_output_tokens"], "stream": False,
             "provider": {"only": [config["provider_tag"]], "order": [config["provider_tag"]], "allow_fallbacks": False,
                          "require_parameters": True, "max_price": {"prompt": config["rates"]["input"] * 1e6 + 1e-8,
                                                                    "completion": config["rates"]["output"] * 1e6 + 1e-8}}}
    if config.get("json_mode"):
        value["response_format"] = {"type": "json_object"}
    if config.get("reasoning_request"):
        value["reasoning"] = config["reasoning_request"]
    return value


def paid_call(unit, config, prompt, phase, condition):
    settings = load(DATA / "authorization.json")
    body = payload(config, prompt)
    digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
    destination = DATA / "attempts" / (unit + ".json")
    with GATE, (DATA / "budget.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if destination.exists():
            existing = load(destination)
            assert existing["request_sha256"] == digest and existing["condition"] == condition
            # An incomplete record keeps its reservation and is never replayed.
            return existing
        reserve = envelope(config, prompt)
        if spent() + reserve > Decimal(settings["operating_additional_cap_usd"]):
            raise PreSendStop("Additional-dollar project gate stopped this request before sending")
        account = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
        if account["status"] != 200:
            raise PreSendStop("Routing credential does not authenticate; no generation sent")
        remaining = account["data"]["data"].get("limit_remaining")
        if remaining is None or reserve > Decimal(str(remaining)):
            raise PreSendStop("The key allowance is smaller than this request reservation")
        record = {"unit": unit, "phase": phase, "condition": condition, "model_id": config["id"],
                  "service": "openrouter", "started_at": now(), "config": config, "request": body,
                  "request_sha256": digest, "reserved_usd": str(reserve), "key_remaining_before_usd": remaining}
        write_json(destination, record)
    response = request("https://openrouter.ai/api/v1/chat/completions", "OPENROUTER_API_KEY", body, timeout=240)
    answer = normalized_response(response, "openrouter")
    cost = (response.get("data", {}).get("usage") or {}).get("cost")
    valid_cost = type(cost) in (int, float) and math.isfinite(cost) and cost >= 0
    record.update({"completed_at": now(), "response": response, "answer": answer,
                   "reported_cost_usd": cost if valid_cost else None, "budget_usd": str(Decimal(str(cost)) if valid_cost else reserve)})
    with GATE, (DATA / "budget.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        write_json(destination, record)
        if spent() > Decimal(settings["additional_cap_usd"]):
            raise RuntimeError("Receipt exceeded the additional authorization; stop all further calls")
        if Decimal(record["budget_usd"]) > reserve + Decimal("1e-12"):
            raise RuntimeError("Receipt exceeded its conservative envelope; inspect before any further call")
    print(f'{unit}: HTTP {response["status"]}, {answer["finish"]}; additional ledger ${spent():.6f}', flush=True)
    return record
