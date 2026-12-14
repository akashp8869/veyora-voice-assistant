# agents/llm.py
import json
import re
from langchain_openai import ChatOpenAI
import config


def _mk(model, temperature=0.1):
    return ChatOpenAI(
        model=model,
        api_key=config.GROQ_API_KEY,
        base_url=config.GROQ_BASE_URL,
        temperature=temperature,
        max_retries=10,        # survives 429 bursts (per-minute)
        timeout=60,
    )


def _is_rate_limit(exc: Exception) -> bool:
    """Detect any flavour of rate-limit error across langchain/openai versions."""
    name = type(exc).__name__
    msg = str(exc).lower()
    return (
        "RateLimit" in name
        or "429" in msg
        or "rate_limit" in msg
        or "requests per day" in msg
        or "requests per minute" in msg
    )


class FallbackLLM:
    """Try heavy model first; on 429 fall back to light. Sticky per-process."""

    def __init__(self, heavy, light):
        self._heavy = heavy
        self._light = light
        self._use_light = False

    def invoke(self, prompt, *args, **kwargs):
        if self._use_light:
            return self._light.invoke(prompt, *args, **kwargs)
        try:
            return self._heavy.invoke(prompt, *args, **kwargs)
        except Exception as e:
            if _is_rate_limit(e):
                print(
                    f"[llm] heavy model rate-limited ({type(e).__name__}); "
                    f"falling back to light for this process"
                )
                self._use_light = True
                return self._light.invoke(prompt, *args, **kwargs)
            raise


_cached_heavy = None


def heavy_llm():
    """Heavy with automatic fallback to light on rate limit."""
    global _cached_heavy
    if _cached_heavy is None:
        _cached_heavy = FallbackLLM(
            _mk(config.LLM_HEAVY, 0.1),
            _mk(config.LLM_LIGHT, 0.1),
        )
    return _cached_heavy


def light_llm():
    return _mk(config.LLM_LIGHT, 0.0)


def extract_json(text: str) -> dict:
    """Extract the first balanced {...} block, tolerating ```json fences."""
    if not text:
        return {}
    text = re.sub(r"```(?:json)?\s*", "", text).replace("```", "")
    start = text.find("{")
    if start < 0:
        return {}
    depth = 0
    for i in range(start, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                try:
                    return json.loads(text[start:i + 1])
                except Exception:
                    return {}
    return {}