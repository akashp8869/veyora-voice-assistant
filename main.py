
import asyncio
import os
import tempfile
import uuid
from contextlib import asynccontextmanager
from typing import Optional
from fastapi.middleware.cors import CORSMiddleware

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from guardrails.input_guard import check as input_check
from agents.graph import get_graph
from voice.stt import transcribe_bytes
from voice.tts import synthesize


# Generated audio is temporary and expires after 5 minutes.
AUDIO_PREFIX = "veyora_tts_"
AUDIO_TTL_SECONDS = 300
AUDIO_CLEANUP_INTERVAL = 60


def _cleanup_expired_audio():
    """Delete generated audio files older than the configured TTL."""
    temp_dir = tempfile.gettempdir()
    now = __import__("time").time()

    try:
        with os.scandir(temp_dir) as entries:
            for entry in entries:
                if not entry.is_file():
                    continue

                if not (
                    entry.name.startswith(AUDIO_PREFIX)
                    and entry.name.endswith(".mp3")
                ):
                    continue

                try:
                    if now - entry.stat().st_mtime > AUDIO_TTL_SECONDS:
                        os.remove(entry.path)
                        print(f"[audio cleanup] Deleted expired file: {entry.name}")
                except FileNotFoundError:
                    pass
                except OSError as e:
                    print(f"[audio cleanup] Could not delete {entry.name}: {e}")

    except OSError as e:
        print(f"[audio cleanup] Directory scan failed: {e}")


async def _audio_cleanup_loop():
    """Periodically clean up audio files abandoned by clients."""
    while True:
        await asyncio.sleep(AUDIO_CLEANUP_INTERVAL)
        await asyncio.to_thread(_cleanup_expired_audio)


@asynccontextmanager
async def lifespan(app: FastAPI):
    cleanup_task = asyncio.create_task(_audio_cleanup_loop())
    yield
    cleanup_task.cancel()

    try:
        await cleanup_task
    except asyncio.CancelledError:
        pass


app = FastAPI(
    title="Appliance Voice Assistant",
    lifespan=lifespan,
)

frontend_origins = os.getenv(
    "FRONTEND_ORIGINS",
    "http://localhost:5173"
).split(",")


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        origin.strip().rstrip("/")
        for origin in frontend_origins
        if origin.strip()
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    thread_id: Optional[str] = None
    mode: str = "text"
    message: str


def _ensure_thread(thread_id: Optional[str]) -> str:
    if thread_id and thread_id.strip():
        return thread_id.strip()
    return f"thr-{uuid.uuid4()}"

import time
from psycopg import OperationalError, InterfaceError

def _get_state_with_retry(graph, cfg, max_attempts=2):
    """Retry a failed checkpoint read after a database connection drops."""

    for attempt in range(max_attempts):
        try:
            return graph.get_state(cfg)

        except (OperationalError, InterfaceError) as exc:
            if attempt == max_attempts - 1:
                print(
                    f"[database] Checkpoint read failed after "
                    f"{max_attempts} attempts: {exc}"
                )
                raise HTTPException(
                    status_code=503,
                    detail="Database temporarily unavailable. Please retry."
                )

            print(
                f"[database] Connection failed. Retrying checkpoint read: {exc}"
            )
            time.sleep(1)

def _run_turn(thread_id: str, user_text: str, mode: str) -> dict:
    ok, block = input_check(thread_id, user_text)

    if not ok:
        return {
            "answer": block,
            "blocked": True,
            "thread_id": thread_id,
        }

    graph = get_graph()
    cfg = {"configurable": {"thread_id": thread_id}}

    prev = _get_state_with_retry(graph, cfg).values or {}

    state_in = dict(prev)
    state_in.update({
        "thread_id": thread_id,
        "output_mode": mode,
        "user_input": user_text,
        "messages": (prev.get("messages") or []) + [
            {"role": "user", "content": user_text}
        ],
    })

    try:
        final = graph.invoke(state_in, cfg)

    except Exception as exc:
        response = getattr(exc, "response", None)
        status_code = (
            getattr(exc, "status_code", None)
            or getattr(response, "status_code", None)
        )

        if status_code == 429 or "rate limit" in str(exc).lower():
            print(f"[LLM] Rate limit reached: {exc}")

            raise HTTPException(
                status_code=503,
                detail=(
                    "The AI service is temporarily unavailable because "
                    "its request limit has been reached. "
                    "Please try again in 10–15 minutes."
                ),
                headers={"Retry-After": "900"},
            ) from exc

        raise

    return {
        "thread_id": thread_id,
        "answer": final.get("final_answer"),
        "route": final.get("route"),
        "warranty_status": final.get("warranty_status"),
    }


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/chat")
def chat(req: ChatRequest):
    tid = _ensure_thread(req.thread_id)
    return _run_turn(tid, req.message, "text")


@app.post("/chat/voice")
async def chat_voice(
    audio: UploadFile = File(...),
    thread_id: Optional[str] = Form(None),
):
    tid = _ensure_thread(thread_id)

    # Original user audio is read into memory only.
    # It is not saved to disk or PostgreSQL.
    data = await audio.read()
    await audio.close()

    try:
        text = await asyncio.to_thread(
            transcribe_bytes,
            data,
            audio.filename or "audio.wav",
        )
    except Exception as e:
        raise HTTPException(400, "STT failed: " + str(e))

    # Keep conversation text in the LangGraph PostgreSQL checkpoint.
    result = await asyncio.to_thread(
        _run_turn,
        tid,
        text,
        "voice",
    )

    audio_url = None

    if result.get("answer"):
        audio_path = None

        try:
            # Create a uniquely named temporary MP3 file.
            fd, audio_path = tempfile.mkstemp(
                prefix=AUDIO_PREFIX,
                suffix=".mp3",
            )
            os.close(fd)

            # Generate speech into that temporary file.
            await asyncio.to_thread(
                synthesize,
                result["answer"],
                audio_path,
            )

            audio_url = "/audio/" + os.path.basename(audio_path)

        except Exception as e:
            print(f"[tts] failed: {e}")

            if audio_path and os.path.exists(audio_path):
                try:
                    os.remove(audio_path)
                except OSError:
                    pass

    return {
        "thread_id": tid,
        "transcript": text,
        "answer": result.get("answer"),
        "route": result.get("route"),
        "warranty_status": result.get("warranty_status"),
        "audio_url": audio_url,
    }


@app.get("/audio/{name}")
def get_audio(name: str):
    safe = os.path.basename(name)

    if safe != name or not (
        safe.startswith(AUDIO_PREFIX) and safe.endswith(".mp3")
    ):
        raise HTTPException(400, "Invalid audio filename")

    path = os.path.join(tempfile.gettempdir(), safe)

    if not os.path.isfile(path):
        raise HTTPException(404, "Audio not found or expired")

    return FileResponse(path, media_type="audio/mpeg")


@app.delete("/audio/{name}")
def delete_audio(name: str):
    safe = os.path.basename(name)

    if safe != name or not (
        safe.startswith(AUDIO_PREFIX) and safe.endswith(".mp3")
    ):
        raise HTTPException(400, "Invalid audio filename")

    path = os.path.join(tempfile.gettempdir(), safe)

    try:
        os.remove(path)
        return {"deleted": True, "filename": safe}
    except FileNotFoundError:
        return {"deleted": True, "message": "Already deleted"}
    except OSError as e:
        raise HTTPException(500, "Could not delete audio file")
