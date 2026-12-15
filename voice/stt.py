import io
from openai import OpenAI
import config


def transcribe_bytes(audio_bytes: bytes, filename: str = "audio.wav") -> str:
    client = OpenAI(api_key=config.GROQ_API_KEY, base_url=config.GROQ_BASE_URL)
    buf = io.BytesIO(audio_bytes)
    buf.name = filename
    # result = client.audio.transcriptions.create(model=config.STT_MODEL, file=buf)
    result = client.audio.transcriptions.create(
        model=config.STT_MODEL,
        file=buf,
        language="en",
    )
    return (getattr(result, "text", "") or "").strip()
