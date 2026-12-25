#!/usr/bin/env python3
"""Report format/cost diagnostics without displaying or aggregating trait scores."""

import json
import re

from collect import attempt_records, extract


def main():
    for attempt in sorted(attempt_records(), key=lambda a: a["started_at"]):
        if attempt["stage"] != "setup" or not attempt.get("completed_at"):
            continue
        text, finish, _, _ = extract(attempt["response"], attempt["service"])
        text = (text or "").strip()
        stripped = re.sub(r"^```(?:json)?\s*|\s*```$", "", text)
        try:
            obj = json.loads(stripped)
            shape = {"json_type": type(obj).__name__, "keys": list(obj) if isinstance(obj, dict) else None}
            if isinstance(obj, dict) and "ratings" in obj:
                shape["ratings_type"] = type(obj["ratings"]).__name__
        except ValueError:
            shape = {"json_type": "non_json", "prefix": text[:180]}
        print(json.dumps({"model_id": attempt["model_id"], "validation": {k: v for k, v in attempt["validation"].items() if k != "ratings"},
                          "finish": finish, "shape": shape, "input_tokens": attempt["input_tokens"],
                          "output_tokens": attempt["output_tokens"], "cost_accounted": attempt["budget_usd"]}))


if __name__ == "__main__":
    main()
