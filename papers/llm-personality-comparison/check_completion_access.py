#!/usr/bin/env python3
"""Check only credential metadata, without generation or credential output."""

import json
from datetime import datetime, timezone

from api_support import ROOT, now, request, write_json
from frontier_access import activate


def main():
    activate()
    response = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
    record = {"checked_at": now(), "status": response["status"], "inference_requested": False}
    if response["status"] == 200:
        account = response["data"]["data"]
        record.update({key: account.get(key) for key in ("usage", "limit", "limit_remaining")})
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    write_json(ROOT / "planning/completion_followup" / ("account-" + stamp + ".json"), record)
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
