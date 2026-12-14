import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_BASE_URL = os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1")
LLM_HEAVY = os.getenv("LLM_HEAVY", "openai/gpt-oss-120b")
LLM_LIGHT = os.getenv("LLM_LIGHT", "openai/gpt-oss-20b")
STT_MODEL = os.getenv("STT_MODEL", "whisper-large-v3-turbo")

TTS_ENGINE = os.getenv("TTS_ENGINE", "edge")
TTS_VOICE = os.getenv("TTS_VOICE", "en-US-AriaNeural")

DJANGO_API_URL = os.getenv("DJANGO_API_URL", "http://localhost:8000")
DJANGO_API_TOKEN = os.getenv("DJANGO_API_TOKEN", "0632456c1f53929a7035c670bec3a7f6735a7941")

CHROMA_DIR = os.getenv("CHROMA_DIR", str(BASE_DIR / "chroma_db"))
KB_DIR = os.getenv("KB_DIR", str(BASE_DIR / "knowledge_base"))
EMBED_MODEL = os.getenv("EMBED_MODEL", "BAAI/bge-m3")

# PostgreSQL checkpointer

POSTGRES_URL = os.getenv("POSTGRES_URL", "").strip()

if not POSTGRES_URL:
    raise ValueError("POSTGRES_URL environment variable is missing")

COLL_RECURSIVE = "kb_recursive"
COLL_SEMANTIC = "kb_semantic"
