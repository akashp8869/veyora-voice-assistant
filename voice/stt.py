# """
# Speech-to-text via Groq Whisper with phone-number normalization.

# Whisper spells digit sequences as words ("nine eight zero zero") even with
# language="en". We:
#   1. Force language="en" (already in your code)
#   2. Pass a prompt telling Whisper to expect phone numbers, output digits
#   3. Post-process any remaining spelled-out digit runs into compact digits
#   4. Normalize Indian phone numbers (+91 followed by last 10 digits)
# """
# import io
# import re

# from openai import OpenAI
# import config


# _DIGIT_WORDS = {
#     "zero": "0", "oh": "0", "o": "0",
#     "one": "1", "won": "1",
#     "two": "2", "to": "2", "too": "2",
#     "three": "3",
#     "four": "4", "for": "4",
#     "five": "5",
#     "six": "6",
#     "seven": "7",
#     "eight": "8", "ate": "8",
#     "nine": "9",
# }


# def _collapse_digit_run(tokens: list[str]) -> list[str]:
#     """Join consecutive digit-word tokens into one numeric string."""
#     out: list[str] = []
#     buf: list[str] = []

#     for tok in tokens:
#         clean = tok.lower().strip(".,!?;:")
#         if clean in _DIGIT_WORDS:
#             buf.append(_DIGIT_WORDS[clean])
#         elif clean == "plus":
#             if buf:
#                 out.append("".join(buf))
#                 buf = []
#             buf.append("+")
#         else:
#             if buf:
#                 out.append("".join(buf))
#                 buf = []
#             out.append(tok)

#     if buf:
#         out.append("".join(buf))

#     return out


# def _normalize_indian_phone(raw: str) -> str:
#     """Turn a raw digit run into +91XXXXXXXXXX (last 10 digits kept)."""
#     digits = re.sub(r"\D", "", raw)
#     if len(digits) < 10:
#         return raw
#     # return "+91" + digits[-10:]
#     return digits[-10:]


# def _normalize_transcript(text: str) -> str:
#     """Convert spelled-out digits and phone-shaped runs to compact form."""
#     if not text:
#         return text

#     # 1. Word-digits → digits ("nine one nine eight zero zero" → "919800")
#     tokens = _collapse_digit_run(text.split())
#     text = " ".join(tokens)

#     # 2. Standalone 10–15 digit run → normalize as +91 phone
#     def _maybe_phone(m: re.Match) -> str:
#         raw = m.group(0)
#         digits = re.sub(r"\D", "", raw)
#         if 10 <= len(digits) <= 15:
#             return _normalize_indian_phone(raw)
#         return raw

#     text = re.sub(r"\+?\d{10,15}", _maybe_phone, text)

#     return text.strip()


# def transcribe_bytes(audio_bytes: bytes, filename: str = "audio.wav") -> str:
#     client = OpenAI(api_key=config.GROQ_API_KEY, base_url=config.GROQ_BASE_URL)
#     buf = io.BytesIO(audio_bytes)
#     buf.name = filename
#     result = client.audio.transcriptions.create(
#         model=config.STT_MODEL,
#         file=buf,
#         language="en",
#         # prompt = (
#         #     "This is a customer support call about home appliances. "
#         #     "Phone numbers are 10 digits with sequential zeros — for example "
#         #     "'seven nine zero zero zero eight five zero five one' (7900085051). "
#         #     "CUSTOMER IDs are 2-digit numbers — for example 'five one' (51). "
#         #     "When the customer reads a phone number digit-by-digit, COUNT each digit "
#         #     "carefully — do NOT drop any zeros. Phone numbers always have 10 digits. "
#         #     "Customer IDs always have 2 digits (51 through 70). "
#         #     "Always output phone numbers as compact 10-digit strings (e.g., 7900085051) "
#         #     "and customer IDs as 2-digit strings (e.g., 51). "
#         #     "ORDER ID: Format as ORD-XXXX (ORD followed by a hyphen and 4 digits). "
#         #     "Example: 'O R D nine one zero one' or 'O.R.D. 9101' = ORD-9101. "
#         #     "Convert spoken O R D into ORD, remove spaces and dots, "
#         #     "and preserve all four digits. "
#         #     "Output identifiers in compact format. Never spell out digits. "
#         #     "Do not confuse phone numbers, Customer IDs, and Order IDs."
#         # ),
#         prompt = (
#             "This is a home appliance customer support call. "
#             "Phone numbers always have 10 digits. Example: 'seven nine zero zero zero eight five zero five one' = 7900085051. COUNT every digit carefully; do NOT drop zeros. "
#             "CUSTOMER IDs always have 2 digits (51 through 70). Example: 'five one' = 51. "
#             "Output phone numbers as compact 10-digit strings and customer IDs as 2-digit strings. "
#             "ORDER ID: Format as ORD-XXXX (ORD followed by a hyphen and 4 digits). Example: 'O R D nine one zero one' or 'O.R.D. 9101' = ORD-9101. Convert spoken O R D into ORD, remove spaces and dots, and preserve all four digits. "
#             "Output identifiers in compact format. Never spell out digits. Do not confuse phone numbers, Customer IDs, and Order IDs."
#         ),
#     )
#     text = (getattr(result, "text", "") or "").strip()
#     normalized = _normalize_transcript(text)
    
#     # Log if a phone-like pattern is short (possible dropped digit)
#     import re as _re
#     m = _re.search(r"\b\d{8,9}\b", normalized)
#     if m:
#         print(f"[stt] WARNING: short digit run {m.group(0)} ({len(m.group(0))} digits) — "
#               f"possible dropped digit in phone number")
    
#     return normalized



"""
Speech-to-text via Groq Whisper with safe phone-number normalization.

1. Transcribe English audio.
2. Convert spoken digit words into numeric digits.
3. Normalize Indian phone numbers to exactly 10 digits.
4. Support optional +91 country code.
5. Never silently truncate invalid phone numbers.
"""

import io
import re

from openai import OpenAI
import config


_DIGIT_WORDS = {
    "zero": "0",
    "oh": "0",
    "o": "0",
    "one": "1",
    "won": "1",
    "two": "2",
    "to": "2",
    "too": "2",
    "three": "3",
    "four": "4",
    "for": "4",
    "five": "5",
    "six": "6",
    "seven": "7",
    "eight": "8",
    "ate": "8",
    "nine": "9",
}


def _collapse_digit_run(tokens: list[str]) -> list[str]:
    """Convert consecutive spoken digit words into a numeric string."""

    output = []
    buffer = []

    for token in tokens:
        clean = token.lower().strip(".,!?;:")

        if clean in _DIGIT_WORDS:
            buffer.append(_DIGIT_WORDS[clean])

        elif clean == "plus":
            if buffer:
                output.append("".join(buffer))
                buffer = []

            output.append("+")

        else:
            if buffer:
                output.append("".join(buffer))
                buffer = []

            output.append(token)

    if buffer:
        output.append("".join(buffer))

    return output


def _normalize_phone_number(raw: str) -> str:
    """
    Normalize a phone number.

    Accepted:
        7900085052
        7900-085052
        +91 7900085052
        917900085052

    Returns:
        Exactly 10 digits if valid.
        Original input if invalid.
    """

    digits = re.sub(r"\D", "", raw)

    # Indian country code followed by 10 digits.
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]

    # Accept only exactly 10 digits.
    if len(digits) == 10:
        return digits

    return raw


def _normalize_transcript(text: str) -> str:
    """Convert spoken digits and normalize phone-shaped numbers."""

    if not text:
        return text

    # Step 1: Convert spoken digit words into numeric strings.
    tokens = _collapse_digit_run(text.split())
    text = " ".join(tokens)

    # Step 2: Find phone numbers containing optional separators.
    phone_pattern = re.compile(
        r"(?<!\d)"
        r"(?:\+?91[\s().-]*)?"
        r"(?:\d[\s().-]*){9}\d"
        r"(?!\d)"
    )

    def replace_phone(match: re.Match) -> str:
        raw = match.group(0)
        return _normalize_phone_number(raw)

    text = phone_pattern.sub(replace_phone, text)

    return text.strip()


def transcribe_bytes(
    audio_bytes: bytes,
    filename: str = "audio.wav"
) -> str:

    client = OpenAI(
        api_key=config.GROQ_API_KEY,
        base_url=config.GROQ_BASE_URL
    )

    audio_buffer = io.BytesIO(audio_bytes)
    audio_buffer.name = filename

    result = client.audio.transcriptions.create(
        model=config.STT_MODEL,
        file=audio_buffer,
        language="en",
        # prompt=(
        #     "Home appliance customer support call. "
        #     "Phone numbers contain exactly 10 digits. "
        #     "Count every spoken digit carefully and preserve zeros. "
        #     "Customer IDs contain exactly 2 digits, from 51 to 70. "
        #     "Convert spoken digit sequences into numeric digits. "
        #     "Order IDs use format ORD-XXXX with exactly 4 digits. "
        #     "Do not confuse phone numbers, Customer IDs, and Order IDs."
        # ),

        prompt = (
        "This is a customer support call about home appliances. "
        "Phone numbers are 10 digits with sequential zeros — for example "
        "'seven nine zero zero zero eight five zero five one' (7900085051). "
        "CUSTOMER IDs are 2-digit numbers — for example 'five one' (51). "
        "When the customer reads a phone number digit-by-digit, COUNT each digit "
        "carefully — do NOT drop any zeros. Phone numbers always have 10 digits. "
        "Always output phone numbers as compact 10-digit strings (e.g., 7900085051) "
        "and preserve all four digits. "
        "Output identifiers in compact format. Never spell out digits. "
        "Do not confuse phone numbers, Customer IDs, and Order IDs."
        ),
    )

    original_text = (getattr(result, "text", "") or "").strip()

    normalized_text = _normalize_transcript(original_text)

    print("[stt] Original transcript:", repr(original_text))
    print("[stt] Normalized transcript:", repr(normalized_text))

    # Diagnostic warning only. Do not guess missing digits.
    short_number = re.search(r"(?<!\d)\d{8,9}(?!\d)", normalized_text)

    if short_number:
        print(
            "[stt] WARNING: Possible incomplete phone number:",
            short_number.group(0)
        )

    return normalized_text
