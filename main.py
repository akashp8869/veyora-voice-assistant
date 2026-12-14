import asyncio
import os
import tempfile
import uuid
from typing import Optional

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from guardrails.input_guard import check as input_check
from agents.graph import get_graph
from voice.stt import transcribe_bytes
from voice.tts import synthesize

app = FastAPI(title="Appliance Voice Assistant")


class ChatRequest(BaseModel):
    thread_id: Optional[str] = None    # optional — auto-generated if omitted
    mode: str = "text"
    message: str


def _ensure_thread(thread_id: Optional[str]) -> str:
    """Use provided thread_id; otherwise generate a fresh UUID-based one."""
    if thread_id and thread_id.strip():
        return thread_id.strip()
    return f"thr-{uuid.uuid4()}"


def _run_turn(thread_id: str, user_text: str, mode: str) -> dict:
    ok, block = input_check(thread_id, user_text)
    if not ok:
        return {"answer": block, "blocked": True, "thread_id": thread_id}

    graph = get_graph()
    cfg = {"configurable": {"thread_id": thread_id}}
    prev = graph.get_state(cfg).values or {}

    state_in = dict(prev)
    state_in.update({
        "thread_id": thread_id,
        "output_mode": mode,
        "user_input": user_text,
        "messages": (prev.get("messages") or []) + [
            {"role": "user", "content": user_text}
        ],
    })
    final = graph.invoke(state_in, cfg)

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
    data = await audio.read()
    try:
        text = transcribe_bytes(data, audio.filename or "audio.wav")
    except Exception as e:
        raise HTTPException(400, "STT failed: " + str(e))

    result = _run_turn(tid, text, "voice")

    audio_path = None
    if result.get("answer"):
        try:
            loop = asyncio.get_event_loop()
            audio_path = await loop.run_in_executor(None, synthesize, result["answer"])
        except Exception as e:
            print("[tts] failed: " + str(e))

    return {
        "thread_id": tid,
        "transcript": text,
        "answer": result.get("answer"),
        "route": result.get("route"),
        "warranty_status": result.get("warranty_status"),
        "audio_url": "/audio/" + os.path.basename(audio_path) if audio_path else None,
    }


@app.get("/audio/{name}")
def get_audio(name: str):
    safe = os.path.basename(name)
    path = os.path.join(tempfile.gettempdir(), safe)
    if not os.path.exists(path):
        raise HTTPException(404, "not found")
    return FileResponse(path, media_type="audio/mpeg")