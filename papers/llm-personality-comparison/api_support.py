"""Small HTTP client. Credentials stay out of returned records and logs."""

import json
import os
import re
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def now():
    return datetime.now(timezone.utc).isoformat()


def credentials():
    values = {}
    path = ROOT / ".env"
    if path.exists():
        for line in path.read_text().splitlines():
            if line.strip() and not line.lstrip().startswith("#"):
                key, value = line.split("=", 1)
                values[key.strip()] = value.strip().strip("\"'")
    for key in ("OPENROUTER_API_KEY", "GROQ_API_KEY", "COHERE_API_KEY"):
        if os.environ.get(key):
            values[key] = os.environ[key]
    return values


def redact(text):
    for value in credentials().values():
        if value:
            text = text.replace(value, "[REDACTED]")
    return re.sub(r"(?:sk-or-v1-|gsk_|cohere_)[A-Za-z0-9_-]+", "[REDACTED]", text)


def request(url, key_name=None, body=None, timeout=90):
    headers = {"Content-Type": "application/json", "User-Agent": "IPIP50Research/1.0"}
    if key_name:
        key = credentials().get(key_name)
        if not key:
            return {"status": 0, "data": {"error": "Missing credential"}}
        headers["Authorization"] = "Bearer " + key
    req = urllib.request.Request(
        url, headers=headers,
        data=None if body is None else json.dumps(body).encode(),
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            status, text = response.status, response.read().decode()
            safe_headers = {
                key: value for key, value in response.headers.items()
                if key.lower().startswith(("x-ratelimit", "ratelimit"))
                or key.lower() in ("retry-after", "date")
            }
    except urllib.error.HTTPError as exc:
        status, text = exc.code, exc.read().decode(errors="replace")
        safe_headers = {"retry-after": exc.headers.get("Retry-After")}
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return {"status": 0, "data": {"error": redact(str(exc))}}
    text = redact(text)
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        data = {"unparsed_body": text}
    return {"status": status, "data": data, "headers": safe_headers}


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w") as stream:
        stream.write(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n")
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(path)
