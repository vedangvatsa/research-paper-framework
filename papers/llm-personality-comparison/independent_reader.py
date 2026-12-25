"""Independent literal-map reader for auditing saved answers, not repairing them.

This module does not import the study's parsers or scoring code. It reads a
limited JSON-like grammar directly, preserving duplicate keys and nested maps.
No model-generated expression is ever evaluated or executed.
"""

import json
import re
from decimal import Decimal

ITEM_IDS = {str(i) for i in range(1, 51)}
TOKEN = re.compile(
    r'\s*(?:'
    r'(?P<string>"(?:[^"\\]|\\.)*")|'
    r'(?P<number>-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?)|'
    r'(?P<name>[A-Za-z_][A-Za-z_0-9]*)|'
    r'(?P<punct>[{}\[\]:,]))', re.S)


class ObjectPairs(list):
    pass


class SyntaxFailure(ValueError):
    pass


class Reader:
    def __init__(self, text, position):
        self.text, self.position = text, position

    def token(self):
        match = TOKEN.match(self.text, self.position)
        if not match:
            raise SyntaxFailure("Unsupported literal syntax")
        self.position = match.end()
        return match.lastgroup, match.group(match.lastgroup)

    def expect(self, expected):
        kind, value = self.token()
        if kind != "punct" or value != expected:
            raise SyntaxFailure("Expected " + expected)

    def value(self, depth=0):
        if depth > 20:
            raise SyntaxFailure("Excessive nesting")
        kind, token = self.token()
        if kind == "string":
            return json.loads(token)
        if kind == "number":
            return Decimal(token)
        if kind == "name" and token in ("null", "true", "false"):
            return {"null": None, "true": True, "false": False}[token]
        if token == "{" and kind == "punct":
            pairs = ObjectPairs()
            checkpoint = self.position
            next_kind, next_value = self.token()
            if (next_kind, next_value) == ("punct", "}"):
                return pairs
            self.position = checkpoint
            while True:
                key_kind, key = self.token()
                if key_kind == "string":
                    key = json.loads(key)
                elif not ((key_kind == "name" and key == "ratings") or
                          (key_kind == "number" and key.isdigit())):
                    raise SyntaxFailure("Unsupported object key")
                self.expect(":")
                pairs.append((key, self.value(depth + 1)))
                delimiter = self.token()
                if delimiter == ("punct", "}"):
                    return pairs
                if delimiter != ("punct", ","):
                    raise SyntaxFailure("Expected object delimiter")
        if token == "[" and kind == "punct":
            values = []
            checkpoint = self.position
            if self.token() == ("punct", "]"):
                return values
            self.position = checkpoint
            while True:
                values.append(self.value(depth + 1))
                delimiter = self.token()
                if delimiter == ("punct", "]"):
                    return values
                if delimiter != ("punct", ","):
                    raise SyntaxFailure("Expected array delimiter")
        raise SyntaxFailure("Not a supported literal value")


def find_candidates(node, found):
    if isinstance(node, ObjectPairs):
        keys = [key for key, _ in node]
        if len(keys) != len(set(keys)):
            raise SyntaxFailure("Duplicate object key")
        if any(key.isdigit() for key in keys):
            found.append(node)
        for key, value in node:
            if key == "ratings" and not isinstance(value, ObjectPairs):
                raise SyntaxFailure("Ratings is not an item map")
            if key == "ratings" and not any(k.isdigit() for k, _ in value):
                raise SyntaxFailure("Ratings has no item keys")
            find_candidates(value, found)
    elif isinstance(node, list):
        for value in node:
            find_candidates(value, found)


def extract_literal_ratings(text, finish_reason):
    if str(finish_reason).lower() not in ("stop", "complete", "stop_sequence"):
        return None
    text = text or ""
    cursor, candidates = 0, []
    try:
        while True:
            start = text.find("{", cursor)
            if start < 0:
                break
            reader = Reader(text, start)
            try:
                node = reader.value()
            except (SyntaxFailure, json.JSONDecodeError):
                # Do not salvage a nested map from an uninterpretable outer object.
                return None
            find_candidates(node, candidates)
            cursor = reader.position
        if len(candidates) != 1:
            return None
        pairs = candidates[0]
        if len(pairs) != 50 or {key for key, _ in pairs} != ITEM_IDS:
            return None
        answer = {}
        for key, value in pairs:
            if value is None:
                answer[key] = None
            elif isinstance(value, Decimal) and value.is_finite() and value == value.to_integral_value() and 1 <= value <= 5:
                answer[key] = int(value)
            elif isinstance(value, str) and re.fullmatch("[1-5]", value.strip()):
                answer[key] = int(value.strip())
            elif isinstance(value, str) and value.strip().lower() == "null":
                answer[key] = None
            else:
                return None
        return answer
    except SyntaxFailure:
        return None
