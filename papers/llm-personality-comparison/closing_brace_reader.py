"""Independent raw token reading of the narrow missing-final-brace format."""

import json
import re
from decimal import Decimal

from independent_reader import Reader, SyntaxFailure, extract_literal_ratings as previous_read


def read_unclosed_bare_map(text, finish_reason):
    if str(finish_reason).lower() not in ("stop", "complete", "stop_sequence"):
        return None
    text = text or ""
    reader = Reader(text, 0)
    result = {}
    try:
        reader.expect("{")
        for position in range(50):
            kind, token = reader.token()
            if kind != "string" or not re.fullmatch(r'"[1-9][0-9]?"', token):
                return None
            key = json.loads(token)
            if key in result:
                return None
            reader.expect(":")
            start = reader.position
            value = reader.value()
            literal = text[start:reader.position].strip()
            if literal in ("null", '"null"'):
                result[key] = None
            elif re.fullmatch(r'"[1-5]"|[1-5]', literal):
                result[key] = int(value)
            else:
                return None
            if position < 49:
                reader.expect(",")
        if text[reader.position:].strip() or set(result) != {str(i) for i in range(1, 51)}:
            return None
        return result
    except (SyntaxFailure, ValueError, TypeError):
        return None


def extract_literal_ratings(text, finish_reason):
    original = previous_read(text, finish_reason)
    return original if original is not None else read_unclosed_bare_map(text, finish_reason)
