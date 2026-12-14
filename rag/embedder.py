# rag/embedder.py — Environment-aware BGE-M3 embeddings + Postgres query logging
"""
BGE-M3 embeddings with backend selection and optional PostgreSQL monitoring.

Backend selection (priority):
  1. EMBED_BACKEND=local|cloudflare|auto
  2. Default when unset = "local"  (always local unless you opt into cloudflare)
  3. When "auto": ENVIRONMENT=production -> cloudflare, else local

Monitoring (off by default):
  ENABLE_QUERY_EVAL=true writes one row per embed() call to embed_query_logs.
  Choose destination with EVAL_LOG_BACKEND=postgres|jsonl|both.
"""
from __future__ import annotations

import json
import math
import os
import time
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

# ---------- Configuration ----------
ENVIRONMENT = os.getenv("ENVIRONMENT", "development").strip().lower()

# >>> DEFAULT IS NOW "local" <<<
EMBED_BACKEND = os.getenv("EMBED_BACKEND", "local").strip().lower()

EMBED_MODEL = os.getenv("EMBED_MODEL", "BAAI/bge-m3")

CF_ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID", "").strip()
CF_API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN", "").strip()
CF_BASE_URL = os.getenv("CLOUDFLARE_BASE_URL",
                        "https://api.cloudflare.com/client/v4").rstrip("/")
CF_MODEL = os.getenv("CLOUDFLARE_EMBED_MODEL", "@cf/baai/bge-m3")

# Monitoring
ENABLE_QUERY_EVAL = os.getenv("ENABLE_QUERY_EVAL", "false").strip().lower() == "true"
POSTGRES_URL = os.getenv("POSTGRES_URL", "").strip()
EVAL_LOG_BACKEND = os.getenv(
    "EVAL_LOG_BACKEND",
    "postgres" if POSTGRES_URL else "jsonl",
).strip().lower()
EVAL_PG_TABLE = os.getenv("EVAL_PG_TABLE", "embed_query_logs")

EVAL_LOG_DIR = Path(os.getenv("EVAL_LOG_DIR", "./logs/embed_queries"))
EVAL_LOG_MAX_BYTES = int(os.getenv("EVAL_LOG_MAX_BYTES", str(10 * 1024 * 1024)))
EVAL_TEXT_PREVIEW_CHARS = int(os.getenv("EVAL_TEXT_PREVIEW_CHARS", "200"))


# ---------- Backend resolution ----------
def _resolve_backend() -> str:
    if EMBED_BACKEND in ("local", "cloudflare"):
        return EMBED_BACKEND
    # explicit "auto": smart switch by ENVIRONMENT
    return "cloudflare" if ENVIRONMENT == "production" else "local"


_ACTIVE_BACKEND = _resolve_backend()


# ---------- Local backend ----------
@lru_cache(maxsize=1)
def _local_model():
    print(f"[embedder] loading local model {EMBED_MODEL} ...")
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(EMBED_MODEL)


def _embed_local(texts: list[str]) -> list[list[float]]:
    return _local_model().encode(
        texts, normalize_embeddings=True, show_progress_bar=False
    ).tolist()


# ---------- Cloudflare backend ----------
def _normalize(vecs: list[list[float]]) -> list[list[float]]:
    out = []
    for v in vecs:
        n = math.sqrt(sum(x * x for x in v))
        out.append(v if n < 1e-12 else [x / n for x in v])
    return out


def _embed_cloudflare(texts: list[str]) -> list[list[float]]:
    if not CF_ACCOUNT_ID or not CF_API_TOKEN:
        raise RuntimeError(
            "Cloudflare credentials missing. Set CLOUDFLARE_ACCOUNT_ID "
            "and CLOUDFLARE_API_TOKEN in .env"
        )
    import requests
    url = f"{CF_BASE_URL}/accounts/{CF_ACCOUNT_ID}/ai/run/{CF_MODEL}"
    r = requests.post(
        url,
        headers={
            "Authorization": f"Bearer {CF_API_TOKEN}",
            "Content-Type": "application/json",
        },
        json={"text": texts},
        timeout=60,
    )
    r.raise_for_status()
    data = r.json()["result"]["data"]
    return _normalize([list(map(float, vec)) for vec in data])


# ---------- Vector stats ----------
def _vector_stats(vecs: list[list[float]]) -> dict:
    if not vecs:
        return {"dim": 0, "mean": None, "std": None,
                "zero_count": 0, "first_norm": None}
    dim = len(vecs[0])
    flat = [x for v in vecs for x in v]
    n = len(flat)
    if n == 0:
        return {"dim": dim, "mean": None, "std": None,
                "zero_count": 0, "first_norm": None}
    mean = sum(flat) / n
    var = sum((x - mean) ** 2 for x in flat) / n
    std = math.sqrt(var)
    zero = sum(1 for v in vecs if all(abs(x) < 1e-9 for x in v))
    norm0 = math.sqrt(sum(x * x for x in vecs[0]))
    return {
        "dim": dim,
        "mean": round(mean, 6),
        "std": round(std, 6),
        "zero_count": zero,
        "first_norm": round(norm0, 4),
    }


# ---------- PostgreSQL logger (lazy) ----------
_pg_pool = None
_pg_table_ready = False

_DDL = """
CREATE TABLE IF NOT EXISTS {table} (
    id            BIGSERIAL PRIMARY KEY,
    ts            TIMESTAMPTZ NOT NULL DEFAULT now(),
    environment   TEXT,
    backend       TEXT NOT NULL,
    model         TEXT,
    n_texts       INT  NOT NULL,
    text_previews JSONB,
    dim           INT,
    mean          DOUBLE PRECISION,
    std           DOUBLE PRECISION,
    zero_count    INT,
    first_norm    DOUBLE PRECISION,
    latency_ms    DOUBLE PRECISION,
    success       BOOLEAN NOT NULL,
    error         TEXT
);
CREATE INDEX IF NOT EXISTS ix_{table}_ts      ON {table} (ts DESC);
CREATE INDEX IF NOT EXISTS ix_{table}_success ON {table} (success);
CREATE INDEX IF NOT EXISTS ix_{table}_backend ON {table} (backend);
"""


def _get_pg_pool():
    global _pg_pool, _pg_table_ready
    if _pg_pool is None:
        from psycopg_pool import ConnectionPool
        _pg_pool = ConnectionPool(
            conninfo=POSTGRES_URL, min_size=0, max_size=4, open=True,
        )
    if not _pg_table_ready:
        with _pg_pool.connection() as conn:
            with conn.cursor() as cur:
                cur.execute(_DDL.format(table=EVAL_PG_TABLE))
            conn.commit()
        _pg_table_ready = True
    return _pg_pool


def _log_to_postgres(record: dict) -> None:
    try:
        pool = _get_pg_pool()
        with pool.connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    f"""
                    INSERT INTO {EVAL_PG_TABLE}
                        (environment, backend, model, n_texts, text_previews,
                         dim, mean, std, zero_count, first_norm,
                         latency_ms, success, error)
                    VALUES (%s,%s,%s,%s,%s::jsonb,%s,%s,%s,%s,%s,%s,%s,%s)
                    """,
                    (
                        record["environment"],
                        record["backend"],
                        record["model"],
                        record["n_texts"],
                        json.dumps(record["text_previews"]),
                        record["dim"],
                        record["mean"],
                        record["std"],
                        record["zero_count"],
                        record["first_norm"],
                        record["latency_ms"],
                        record["success"],
                        record["error"],
                    ),
                )
            conn.commit()
    except Exception as e:
        print(f"[embedder] postgres log error: {e}")


def _log_to_jsonl(record: dict) -> None:
    try:
        EVAL_LOG_DIR.mkdir(parents=True, exist_ok=True)
        day = datetime.now(timezone.utc).strftime("%Y%m%d")
        path = EVAL_LOG_DIR / f"embed_{day}.jsonl"
        if path.exists() and path.stat().st_size > EVAL_LOG_MAX_BYTES:
            rotated = path.with_suffix(".jsonl.old")
            if rotated.exists():
                rotated.unlink()
            path.rename(rotated)
        with path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    except Exception as e:
        print(f"[embedder] jsonl log error: {e}")


def _log_query(record: dict) -> None:
    if EVAL_LOG_BACKEND == "postgres":
        _log_to_postgres(record)
    elif EVAL_LOG_BACKEND == "jsonl":
        _log_to_jsonl(record)
    elif EVAL_LOG_BACKEND == "both":
        _log_to_postgres(record)
        _log_to_jsonl(record)


# ---------- Public API ----------
def embed(texts):
    if isinstance(texts, str):
        texts = [texts]

    started = time.time()
    backend = _ACTIVE_BACKEND
    vecs: list[list[float]] = []
    error: str | None = None

    try:
        if backend == "local":
            vecs = _embed_local(texts)
        elif backend == "cloudflare":
            vecs = _embed_cloudflare(texts)
        else:
            raise RuntimeError(f"Unknown backend: {backend}")
    except Exception as e:
        error = f"{type(e).__name__}: {e}"
        raise
    finally:
        if ENABLE_QUERY_EVAL:
            latency_ms = round((time.time() - started) * 1000, 2)
            stats = _vector_stats(vecs) if not error else {
                "dim": 0, "mean": None, "std": None,
                "zero_count": 0, "first_norm": None,
            }
            record = {
                "environment": ENVIRONMENT,
                "backend": backend,
                "model": EMBED_MODEL if backend == "local" else CF_MODEL,
                "n_texts": len(texts),
                "text_previews": [t[:EVAL_TEXT_PREVIEW_CHARS] for t in texts],
                "dim": stats["dim"],
                "mean": stats["mean"],
                "std": stats["std"],
                "zero_count": stats["zero_count"],
                "first_norm": stats["first_norm"],
                "latency_ms": latency_ms,
                "success": error is None,
                "error": error,
            }
            _log_query(record)

    return vecs


def backend_info() -> dict:
    return {
        "environment": ENVIRONMENT,
        "backend": _ACTIVE_BACKEND,
        "model": EMBED_MODEL if _ACTIVE_BACKEND == "local" else CF_MODEL,
        "query_eval_enabled": ENABLE_QUERY_EVAL,
        "eval_log_backend": EVAL_LOG_BACKEND,
        "eval_pg_table": EVAL_PG_TABLE,
        "eval_log_dir": str(EVAL_LOG_DIR),
        "cloudflare_base_url": CF_BASE_URL,
    }


if __name__ == "__main__":
    print("Backend info:")
    for k, v in backend_info().items():
        print(f"  {k}: {v}")
    v = embed("What is the warranty policy?")
    print(f"\nOK — dim={len(v[0])}, first five={v[0][:5]}")