"""Strict output validation and published IPIP-50 scoring."""

import json
import re

TRAITS = ("Extraversion", "Agreeableness", "Conscientiousness", "Emotional Stability", "Intellect/Imagination")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key: " + key)
        result[key] = value
    return result


def validate(text, finish_reason):
    if str(finish_reason).lower() in ("length", "max_tokens"):
        return {"status": "truncated", "ratings": None}
    if str(finish_reason).lower() not in ("stop", "complete", "stop_sequence"):
        return {"status": "incomplete_or_filtered", "ratings": None}
    text = (text or "").strip()
    fenced = re.fullmatch(r"```(?:json)?\s*\n?(.*?)\n?```", text, re.S)
    if fenced:
        text = fenced[1].strip()
    try:
        obj = json.loads(text, object_pairs_hook=unique_object,
                         parse_constant=lambda value: (_ for _ in ()).throw(ValueError("Nonfinite number")))
        if not isinstance(obj, dict) or set(obj) != {"ratings"} or not isinstance(obj["ratings"], dict):
            raise ValueError("Expected one ratings object")
        ratings = obj["ratings"]
        if set(ratings) != {str(i) for i in range(1, 51)}:
            raise ValueError("Expected exactly item IDs 1 through 50")
        if any(value is not None and (type(value) is not int or not 1 <= value <= 5) for value in ratings.values()):
            raise ValueError("Ratings must be integer 1-5 or null")
    except (ValueError, TypeError) as exc:
        return {"status": "malformed_or_refused", "ratings": None, "detail": str(exc)}
    return {"status": "valid", "ratings": ratings, "null_items": sum(v is None for v in ratings.values()),
            "code_fence_removed": bool(fenced)}


def score(ratings, items):
    result = {}
    for trait in TRAITS:
        domain = [item for item in items if item["trait"] == trait]
        if len(domain) != 10:
            raise ValueError("Each published domain must contain ten items")
        values = []
        for item in domain:
            value = ratings.get(str(item["id"])) if ratings else None
            if type(value) is int and 1 <= value <= 5:
                values.append(value if item["positive"] else 6 - value)
        result[trait] = {"numeric_items": len(values), "mean": sum(values) / 10 if len(values) == 10 else None}
    return result
