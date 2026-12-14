import re
import time
from collections import defaultdict

_hits = defaultdict(list)
RATE_LIMIT = 30
WINDOW = 60

INJECTION_PATTERNS = [
    r"ignore (?:all )?previous instructions",
    r"you are now (?:a|an) ",
    r"system prompt",
    r"reveal (?:your|the) prompt",
    r"disregard .* (?:rules|instructions)",
]

BLOCKED_SCOPE = [
    r"\b(?:politics|religion|gambling|stock tips)\b",
]


def check(thread_id: str, text: str):
    now = time.time()
    hits = [t for t in _hits[thread_id] if now - t < WINDOW]
    hits.append(now)
    _hits[thread_id] = hits
    if len(hits) > RATE_LIMIT:
        return False, "You're sending messages too quickly. Please wait a moment."

    for pat in INJECTION_PATTERNS:
        if re.search(pat, text, re.I):
            return False, ("I can't help with that. Ask me about your appliance "
                           "order, warranty, or service.")

    for pat in BLOCKED_SCOPE:
        if re.search(pat, text, re.I):
            return False, "That's outside what I can help with."

    return True, None
