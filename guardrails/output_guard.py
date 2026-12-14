import re

COST_PATTERNS = [
    r"\b(?:repair|service|fix|technician)\s+cost[s]?\b.*?(?:rs\.?|inr|\u20b9)\s*\d+",
    r"(?:approximately|around|about)\s*(?:rs\.?|inr|\u20b9)\s*\d+\s*(?:for|to)\s+(?:repair|service|fix)",
    r"(?:rs\.?|inr|\u20b9)\s*\d+\s+(?:for|to)\s+(?:repair|service|fix)",
]

PII_PATTERNS = [
    (re.compile(r"\b\d{10}\b"), "[redacted-phone]"),
    (re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"), "[redacted-email]"),
    (re.compile(r"\b\d{4}\s?\d{4}\s?\d{4}\b"), "[redacted-id]"),
]

COST_BLOCK_MSG = (
    "For out-of-warranty repairs, I can't estimate cost before a technician "
    "inspection. I've noted your request; the service centre will confirm charges."
)


def apply(text: str, allow_cost: bool = False) -> str:
    if not text:
        return text
    if not allow_cost:
        for pat in COST_PATTERNS:
            if re.search(pat, text, re.I):
                return COST_BLOCK_MSG
    for pat, repl in PII_PATTERNS:
        text = pat.sub(repl, text)
    return text.strip()
