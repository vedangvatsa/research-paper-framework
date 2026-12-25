"""Narrow offline recovery for one omitted final brace, with all values present."""

import re

from validated_recovery import recover as previous_recover

PAIR = r'"([1-9][0-9]?)"\s*:\s*("[1-5]"|[1-5]|"null"|null)'
WHOLE = re.compile(r'\s*\{\s*' + PAIR + r'(?:\s*,\s*' + PAIR + r'){49}\s*\Z')
PAIRS = re.compile(PAIR)


def recover(text, finish_reason):
    previous = previous_recover(text, finish_reason)
    if previous["ratings"] is not None or str(finish_reason).lower() not in ("stop", "complete", "stop_sequence"):
        return previous
    text = text or ""
    if not WHOLE.fullmatch(text):
        return previous
    pairs = PAIRS.findall(text)
    if len(pairs) != 50 or {key for key, _ in pairs} != {str(i) for i in range(1, 51)}:
        return previous
    repaired = previous_recover(text.rstrip() + "}", finish_reason)
    if repaired["ratings"] is None:
        return previous
    from closing_brace_reader import read_unclosed_bare_map
    if read_unclosed_bare_map(text, finish_reason) != repaired["ratings"]:
        return previous
    return {**repaired, "recovered": True, "normalizations": sorted(set(repaired.get("normalizations", [])) | {"closed_missing_final_brace"}),
            "detail": "Only one final brace added; all fifty original IDs and ratings already present"}
