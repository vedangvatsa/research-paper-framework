"""Format-only recovery of explicitly supplied IPIP ratings. Never execute model text."""

import json
import math
import re

from scoring import unique_object, validate

IDS = {str(i) for i in range(1, 51)}


def quote_bare_keys(text):
    """Quote only the allowed object-key tokens, outside JSON strings."""
    output, index, changed = [], 0, False
    while index < len(text):
        char = text[index]
        if char == '"':
            start = index
            index += 1
            while index < len(text):
                if text[index] == "\\":
                    index += 2
                elif text[index] == '"':
                    index += 1
                    break
                else:
                    index += 1
            output.append(text[start:index])
            continue
        output.append(char)
        index += 1
        if char in "{,":
            match = re.match(r'(\s*)(ratings|[0-9]+)(\s*:)', text[index:])
            if match:
                output.append(match[1] + '"' + match[2] + '"' + match[3])
                index += match.end()
                changed = True
    return "".join(output), changed


def object_blocks(text):
    """Yield balanced outer objects, without extracting nested alternatives."""
    index = 0
    while index < len(text):
        start = text.find("{", index)
        if start < 0:
            return
        depth, quoted, escaped = 0, False, False
        for end in range(start, len(text)):
            char = text[end]
            if quoted:
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == '"':
                    quoted = False
            elif char == '"':
                quoted = True
            elif char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth == 0:
                    yield start, end + 1, text[start:end + 1]
                    index = end + 1
                    break
        else:
            return


def recover(text, finish_reason):
    strict = validate(text, finish_reason)
    if strict["status"] == "valid":
        return {**strict, "recovered": False, "normalizations": []}
    if str(finish_reason).lower() not in ("stop", "complete", "stop_sequence"):
        return {**strict, "recovered": False, "normalizations": []}
    text = (text or "").strip()
    candidates = []
    for start, end, block in object_blocks(text):
        repaired, quoted_keys = quote_bare_keys(block)
        try:
            obj = json.loads(repaired, object_pairs_hook=unique_object,
                             parse_constant=lambda _: (_ for _ in ()).throw(ValueError("Nonfinite number")))
        except json.JSONDecodeError:
            continue
        except ValueError as exc:
            return {"status": "ambiguous_or_invalid", "ratings": None, "recovered": False,
                    "normalizations": [], "detail": str(exc)}
        if not isinstance(obj, dict):
            continue
        if "ratings" in obj:
            mapping = obj["ratings"]
            bare = False
        elif any(key in IDS for key in obj):
            mapping, bare = obj, True
        else:
            continue
        candidates.append((mapping, start, end, quoted_keys, bare, set(obj) != {"ratings"} and not bare))
    if len(candidates) != 1:
        return {"status": "ambiguous_or_invalid", "ratings": None, "recovered": False,
                "normalizations": [], "detail": f"Expected one explicit ratings object, found {len(candidates)}"}
    mapping, start, end, quoted_keys, bare, extra = candidates[0]
    if not isinstance(mapping, dict) or set(mapping) != IDS:
        return {"status": "ambiguous_or_invalid", "ratings": None, "recovered": False,
                "normalizations": [], "detail": "Original 50 unique item IDs required"}
    flags = []
    if quoted_keys:
        flags.append("quoted_bare_object_keys")
    if bare:
        flags.append("wrapped_bare_item_map")
    if start != 0 or end != len(text):
        flags.append("removed_surrounding_text_or_fence")
    if extra:
        flags.append("ignored_nonrating_metadata")
    converted = {}
    for key, value in mapping.items():
        if isinstance(value, str) and re.fullmatch(r"[1-5]", value.strip()):
            value = int(value.strip())
            flags.append("numeric_string")
        elif type(value) is float and math.isfinite(value) and value.is_integer():
            value = int(value)
            flags.append("integral_float")
        elif isinstance(value, str) and value.strip().lower() == "null":
            value = None
            flags.append("quoted_null")
        if value is not None and (type(value) is not int or value not in range(1, 6)):
            return {"status": "ambiguous_or_invalid", "ratings": None, "recovered": False,
                    "normalizations": [], "detail": "Value not an explicit rating or null"}
        converted[key] = value
    return {"status": "valid", "ratings": converted, "recovered": True,
            "normalizations": sorted(set(flags)), "null_items": sum(v is None for v in converted.values())}
