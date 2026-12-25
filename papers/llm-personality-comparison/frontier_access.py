"""Activate the user's replacement router credential without changing frozen clients."""

import os

from api_support import ROOT


def activate():
    path = ROOT / ".env.router"
    if path.exists():
        os.environ["OPENROUTER_API_KEY"] = path.read_text().strip()
