#!/usr/bin/env python3
"""Final setup-only cap check for Step; no change to any existing main run."""

import hashlib
import json

from api_support import ROOT, now, request, write_json
from frontier_access import activate
import modern_io as io
import collect_step_followup as runner


def main():
    activate()
    destination = ROOT / "data/step_8192"
    path = destination / "candidates.json"
    if not path.exists():
        for folder in ("frontier", "step_followup"):
            assert not list((ROOT / "data" / folder / "runs").glob("main-m55-*.json"))
        prior_plan = json.loads((ROOT / "data/step_followup/candidates.json").read_text())
        prior_result = json.loads((ROOT / "data/step_followup/summary.json").read_text())
        assert prior_result["setup_status"] == "truncated"
        model = {**prior_plan["models"][0], "max_output_tokens": 8192}
        previous = io.total()
        for folder in ("frontier", "step_followup"):
            for attempt in (ROOT / "data" / folder / "attempts").glob("*.json"):
                row = json.loads(attempt.read_text())
                previous += row.get("budget_usd", row["reserved_usd"])
        # Even four full successful-call reservations fit the remaining envelope.
        assert previous + 4 * io.envelope(model, prior_plan["prompt"]) <= .98
        account = request("https://openrouter.ai/api/v1/key", "OPENROUTER_API_KEY")
        assert account["status"] == 200
        plan = {"prepared_at": now(), "frozen_at": now(), "models": [model], "main_attempts_per_model": 3,
                "prompt": prior_plan["prompt"], "prior_global_conservative_usd": previous,
                "replacement_key_initial_usage_usd": account["data"]["data"]["usage"],
                "basis": "Final setup-only increase from truncated 4096 to 8192; same prompt/settings otherwise; no prior main observation for this model. No further cap increases.",
                "hashes": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in
                           ("collect_step_8192.py", "collect_step_followup.py", "modern_io.py", "collect_modern.py", "scoring.py", "validated_recovery.py", "data/instrument.json")}}
        write_json(path, plan)
    runner.DATA = destination
    runner.main()


if __name__ == "__main__":
    main()
