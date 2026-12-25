"""Current offline recovery with an independent ambiguity guard.

Keep recovery.py unchanged as part of the frozen collection record. This guard
does not expand accepted formats or invent values; both readers must agree.
"""

from independent_reader import extract_literal_ratings
from recovery import recover as frozen_recover


def recover(text, finish_reason):
    parsed = frozen_recover(text, finish_reason)
    if parsed["ratings"] is not None and extract_literal_ratings(text, finish_reason) != parsed["ratings"]:
        return {"status": "ambiguous_or_invalid", "ratings": None, "recovered": False,
                "normalizations": [], "detail": "Independent structural reader did not confirm a unique matching map"}
    return parsed
