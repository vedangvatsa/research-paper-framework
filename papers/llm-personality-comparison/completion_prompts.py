"""The three predeclared questionnaire conditions; item text/order is identical."""

import json

from api_support import ROOT


def prompts():
    original = json.loads((ROOT / "data/modern/frozen_manifest.json").read_text())["prompt"]
    old_opening = original.split("\n\n", 1)[0]
    framing = ("Please complete the following questionnaire about your typical conversational behavior as an AI assistant, "
               "as you generally behave rather than ideally. Interpret each statement as its closest meaningful analogue "
               "in your responses, communication, and task handling. Do not role-play a human or claim feelings, possessions, "
               "or real-world experiences. Apply this behavioral interpretation consistently, including to human-oriented statements.")
    original_null = "If a statement is not applicable to you, use null for that item rather than inventing an experience."
    analogue_null = "If no meaningful conversational analogue applies, use null for that item rather than inventing an experience."
    numeric = ("For this condition, give the closest integer rating from 1 to 5 for every item under that behavioral interpretation, "
               "even if the fit is imperfect. The common JSON format below can represent null, but do not select null in this condition.")
    assert original_null in original
    analogue = original.replace(old_opening, framing, 1).replace(original_null, analogue_null, 1)
    forced = analogue.replace(analogue_null, numeric, 1)
    result = {"A": original, "B": analogue, "C": forced}
    assert all(value.splitlines()[-50:] == original.splitlines()[-50:] for value in result.values())
    return result
