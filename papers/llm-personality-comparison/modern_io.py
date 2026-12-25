"""Bounded direct/API calls for current-model experiments and paper critique."""

import fcntl
import hashlib
import json
import math
import re
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

from api_support import ROOT, credentials, now, redact, request, write_json

DATA = ROOT / "data/modern"
BASELINE_USD = 0.22658041131
OPERATING_CAP_USD = 0.98
OPENROUTER_BASELINE_USD = 0.18618882381
GATE = threading.Lock()


def records():
    return [json.loads(path.read_text()) for path in (DATA / "attempts").glob("*.json")]


def total():
    adjustments_path = DATA / "budget_adjustments.json"
    adjustments = json.loads(adjustments_path.read_text()) if adjustments_path.exists() else []
    overrides = {entry["unit"]: entry["budget_usd"] for entry in adjustments}
    return BASELINE_USD + sum(overrides.get(row["unit"], row.get("budget_usd", row["reserved_usd"])) for row in records())


def key_redact(text):
    text = redact(text)
    return re.sub(r"(?:sk-proj-|AIza)[A-Za-z0-9_.*-]+", "[REDACTED]", text)


def google_request(model, payload):
    key = credentials().get("GEMINI_API_KEY")
    if not key:
        return {"status": 0, "data": {"error": {"message": "Missing Google credential"}}}
    url = "https://generativelanguage.googleapis.com/v1beta/models/" + model + ":generateContent"
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": key})
    try:
        with urllib.request.urlopen(req, timeout=180) as response:
            return {"status": response.status, "data": json.loads(key_redact(response.read().decode()))}
    except urllib.error.HTTPError as exc:
        text = key_redact(exc.read().decode(errors="replace"))
        try:
            body = json.loads(text)
        except ValueError:
            body = {"error": {"message": text}}
        return {"status": exc.code, "data": body, "headers": {"retry-after": exc.headers.get("Retry-After")}}
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return {"status": 0, "data": {"error": {"message": key_redact(str(exc))}}}


def normalized_response(response, service):
    body = response.get("data", {})
    if response.get("status") != 200 or body.get("error"):
        return {"text": "", "finish": "error", "input_tokens": None, "output_tokens": None}
    if service == "openai":
        messages = [output for output in body.get("output", []) if output.get("type") == "message"]
        final_messages = [output for output in messages if output.get("phase") == "final_answer"]
        if final_messages:
            messages = final_messages
        else:
            messages = [output for output in messages if output.get("phase") != "commentary"]
        text = "".join(part.get("text", "") for output in messages
                       for part in output.get("content", []) if part.get("type") == "output_text")
        usage = body.get("usage") or {}
        return {"text": text, "finish": "stop" if body.get("status") == "completed" else "length",
                "input_tokens": usage.get("input_tokens"), "output_tokens": usage.get("output_tokens"),
                "cached_input_tokens": (usage.get("input_tokens_details") or {}).get("cached_tokens", 0),
                "reasoning_tokens": (usage.get("output_tokens_details") or {}).get("reasoning_tokens", 0),
                "service_tier": body.get("service_tier")}
    if service == "gemini":
        candidate = (body.get("candidates") or [{}])[0]
        text = "".join(part.get("text", "") for part in candidate.get("content", {}).get("parts", []) if not part.get("thought"))
        usage = body.get("usageMetadata") or {}
        prompt = usage.get("promptTokenCount")
        output = usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
        # Total usage can account for tokens omitted from the component fields.
        if prompt is not None and usage.get("totalTokenCount") is not None:
            output = max(output, usage["totalTokenCount"] - prompt)
        finish = candidate.get("finishReason")
        return {"text": text, "finish": "stop" if finish == "STOP" else ("length" if finish == "MAX_TOKENS" else "error"),
                "input_tokens": prompt, "output_tokens": output if prompt is not None else None,
                "cached_input_tokens": usage.get("cachedContentTokenCount", 0),
                "reasoning_tokens": usage.get("thoughtsTokenCount", 0)}
    choice = (body.get("choices") or [{}])[0]
    usage = body.get("usage") or {}
    return {"text": choice.get("message", {}).get("content") or "", "finish": choice.get("finish_reason"),
            "input_tokens": usage.get("prompt_tokens"), "output_tokens": usage.get("completion_tokens"),
            "reasoning_tokens": (usage.get("completion_tokens_details") or {}).get("reasoning_tokens", 0)}


def envelope(config, prompt):
    rates = config["rates"]
    if config["service"] not in ("openai", "gemini", "openrouter"):
        raise ValueError("Unknown inference service")
    if any(not math.isfinite(value) or value < 0 for value in rates.values()):
        raise ValueError("Invalid price")
    if type(config["max_output_tokens"]) is not int or config["max_output_tokens"] <= 0:
        raise ValueError("Invalid output cap")
    # UTF-8 byte count plus overhead is deliberately conservative for these text prompts.
    input_bound = len(prompt.encode()) + 1024
    output_bound = config["max_output_tokens"] * (2 if config["service"] == "gemini" else 1)
    tier_reserve = 2 if config.get("service_tier") == "flex" else 1
    return 1.05 * tier_reserve * (input_bound * rates["input"] * 1.25 + output_bound * rates["output"])


def build_payload(config, prompt):
    if config["service"] == "openai":
        payload = {"model": config["model"], "input": [{"role": "user", "content": prompt}],
                   "max_output_tokens": config["max_output_tokens"], "store": False,
                   "reasoning": {"effort": config["reasoning_effort"]},
                   "text": {"format": {"type": "json_object"}}}
        if config.get("service_tier"):
            payload["service_tier"] = config["service_tier"]
        return payload
    if config["service"] == "gemini":
        generation = {"maxOutputTokens": config["max_output_tokens"], "responseMimeType": "application/json"}
        if config.get("thinking_config"):
            generation["thinkingConfig"] = config["thinking_config"]
        return {"contents": [{"role": "user", "parts": [{"text": prompt}]}], "generationConfig": generation}
    payload = {"model": config["model"], "messages": [{"role": "user", "content": prompt}],
               "max_tokens": config["max_output_tokens"], "stream": False,
               "provider": {"only": [config["provider_tag"]], "order": [config["provider_tag"]],
                            "allow_fallbacks": False, "require_parameters": True,
                            "max_price": {"prompt": config["rates"]["input"] * 1e6 + 1e-8,
                                          "completion": config["rates"]["output"] * 1e6 + 1e-8}}}
    if config.get("json_mode"):
        payload["response_format"] = {"type": "json_object"}
    if config.get("reasoning_request"):
        payload["reasoning"] = config["reasoning_request"]
    return payload


def paid_call(unit, config, prompt, phase):
    DATA.mkdir(parents=True, exist_ok=True)
    payload = build_payload(config, prompt)
    request_hash = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    destination = DATA / "attempts" / (unit + ".json")
    with GATE, (DATA / "budget.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if destination.exists():
            previous = json.loads(destination.read_text())
            assert previous["request_sha256"] == request_hash
            assert previous.get("model", config["model"]) == config["model"]
            assert previous.get("service", config["service"]) == config["service"]
            if previous.get("response"):
                previous["answer"] = normalized_response(previous["response"], previous["service"])
            return previous
        reserve = envelope(config, prompt)
        if total() + reserve > OPERATING_CAP_USD:
            raise RuntimeError("Cumulative project budget stop before inference")
        if config["service"] == "openrouter":
            local_router_total = OPENROUTER_BASELINE_USD + sum(r.get("budget_usd", r["reserved_usd"]) for r in records() if r["service"] == "openrouter")
            if local_router_total + reserve > .495:
                raise RuntimeError("Cumulative key-specific reservation stop")
            balance = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
            if balance["status"] != 200:
                raise RuntimeError("Cannot confirm remaining key allowance")
            key = balance["data"]["data"]
            if key.get("limit_remaining") is not None and reserve > key["limit_remaining"]:
                raise RuntimeError("Remaining key allowance is smaller than the request reservation")
        row = {"unit": unit, "phase": phase, "model": config["model"], "service": config["service"],
               "label": config["label"], "started_at": now(), "config": config,
               "request": payload, "request_sha256": request_hash, "reserved_usd": reserve}
        write_json(destination, row)
    started = time.monotonic()
    if config["service"] == "openai":
        response = request("https://api.openai.com/v1/responses", "OPENAI_API_KEY", payload, timeout=240)
    elif config["service"] == "gemini":
        response = google_request(config["model"], payload)
    else:
        response = request("https://openrouter.ai/api/v1/chat/completions", "OPENROUTER_API_KEY", payload, timeout=180)
    response = json.loads(key_redact(json.dumps(response)))
    answer = normalized_response(response, config["service"])
    inp, out = answer["input_tokens"], answer["output_tokens"]
    tier_factor = 2 if config.get("service_tier") == "flex" and answer.get("service_tier") != "flex" else 1
    estimate = None if inp is None or out is None else tier_factor * (inp * config["rates"]["input"] * 1.25 + out * config["rates"]["output"])
    reported = (response.get("data", {}).get("usage") or {}).get("cost") if config["service"] == "openrouter" else None
    cost = reported if type(reported) in (float, int) and math.isfinite(reported) and reported >= 0 else estimate
    row.update({"completed_at": now(), "elapsed_seconds": time.monotonic() - started,
                "response": response, "answer": answer, "reported_cost_usd": reported,
                "estimated_cost_usd": estimate, "tier_cost_factor": tier_factor,
                "budget_usd": cost if cost is not None else reserve})
    with GATE, (DATA / "budget.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        write_json(destination, row)
        if total() > OPERATING_CAP_USD:
            raise RuntimeError("Budget exceeded estimate; stop further requests")
    print(f'{unit}: HTTP {response["status"]}, {answer["finish"]}, cumulative ledger ${total():.6f}', flush=True)
    return row


def reconcile_zero_quota_denials():
    """Release envelopes only for explicit zero-free-quota rejections, not timeouts."""
    adjustments = []
    with GATE, (DATA / "budget.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        for row in records():
            response = row.get("response", {})
            error = response.get("data", {}).get("error") or {}
            message = error.get("message", "")
            no_generation = not response.get("data", {}).get("candidates") and not response.get("data", {}).get("usageMetadata")
            if (row["service"] == "gemini" and response.get("status") == 429 and error.get("status") == "RESOURCE_EXHAUSTED"
                    and "free_tier" in message and "limit: 0" in message and no_generation):
                adjustments.append({"unit": row["unit"], "at": now(), "budget_usd": 0.0,
                                    "original_reservation_usd": row["reserved_usd"],
                                    "basis": "Explicit zero free-tier request/input quota rejection; no generated content or token usage. Zero generated-token valuation, not an invoice claim."})
        write_json(DATA / "budget_adjustments.json", adjustments)
    return adjustments
