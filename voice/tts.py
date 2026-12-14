from __future__ import annotations
import asyncio
import os
import tempfile
import config


def synthesize(text: str, out_path: str | None = None) -> str:
    if not text:
        raise ValueError("No text to synthesize")
    if out_path is None:
        fd, out_path = tempfile.mkstemp(suffix=".mp3")
        os.close(fd)

    if config.TTS_ENGINE == "edge":
        try:
            import edge_tts

            async def _run():
                comm = edge_tts.Communicate(text, voice=config.TTS_VOICE)
                await comm.save(out_path)

            asyncio.run(_run())
            return out_path
        except Exception as e:
            print(f"[tts] edge-tts failed: {e}, trying gTTS")
            try:
                from gtts import gTTS
                gTTS(text).save(out_path)
                return out_path
            except Exception as e2:
                raise RuntimeError(f"TTS failed: {e2}")

    raise RuntimeError(f"Unsupported TTS_ENGINE={config.TTS_ENGINE}")
