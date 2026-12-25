#!/usr/bin/env python3
"""Read direct-provider model metadata without inference or credential output."""

import json
import urllib.error
import urllib.request

from api_support import ROOT, credentials, now, redact, request, write_json


def google_models():
    key = credentials().get("GEMINI_API_KEY")
    if not key:
        return {"status": 0, "models": [], "error": "Missing credential"}
    req = urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/models?pageSize=1000",
        headers={"x-goog-api-key": key, "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=45) as response:
            value = json.loads(redact(response.read().decode()))
            return {"status": response.status, "models": value.get("models", []),
                    "has_more": bool(value.get("nextPageToken"))}
    except urllib.error.HTTPError as exc:
        value = json.loads(redact(exc.read().decode(errors="replace")))
        return {"status": exc.code, "models": [], "error": value.get("error", {}).get("message", "HTTP failure")}
    except (urllib.error.URLError, OSError) as exc:
        return {"status": 0, "models": [], "error": redact(str(exc))}


def main():
    openai = request("https://api.openai.com/v1/models", "OPENAI_API_KEY")
    data = openai["data"]
    record = {"checked_at": now(), "inference_requests": 0,
              "openai": {"status": openai["status"], "models": data.get("data", []),
                         "error": data.get("error", {}).get("message")},
              "gemini": google_models()}
    write_json(ROOT / "planning/direct_access.json", record)
    print(json.dumps({"checked_at": record["checked_at"], "inference_requests": 0,
                      "openai": {"status": record["openai"]["status"], "error": record["openai"]["error"],
                                 "recent_models": [m["id"] for m in record["openai"]["models"] if any(s in m["id"] for s in ("astra", "luna", "gpt-6", "gpt-5.6"))]},
                      "gemini": {"status": record["gemini"]["status"], "error": record["gemini"].get("error"),
                                 "models": [m["name"] for m in record["gemini"]["models"] if "generateContent" in m.get("supportedGenerationMethods", [])],
                                 "has_more": record["gemini"].get("has_more")}}, indent=2))


if __name__ == "__main__":
    main()
