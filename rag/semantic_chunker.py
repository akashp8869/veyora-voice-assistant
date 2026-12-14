import re
from .embedder import embed

BATCH = 32


def _batched_embed(sentences):
    vecs = []
    for i in range(0, len(sentences), BATCH):
        vecs.extend(embed(sentences[i:i + BATCH]))
    return vecs


def semantic_chunks(text: str, max_chars: int = 1200, sim_threshold: float = 0.70, min_chars: int = 200):
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    if not sentences:
        return []

    capped = sentences[:300]
    vecs = _batched_embed(capped)

    def cos(a, b):
        return sum(x * y for x, y in zip(a, b))

    chunks = []
    cur = [capped[0]]
    for i in range(1, len(capped)):
        sim = cos(vecs[i - 1], vecs[i])
        cur_text = " ".join(cur)
        if sim >= sim_threshold and len(cur_text) + len(capped[i]) <= max_chars:
            cur.append(capped[i])
        else:
            chunks.append(" ".join(cur))
            cur = [capped[i]]
    if cur:
        chunks.append(" ".join(cur))

    # merge sub-min_chars chunks into neighbours
    merged = []
    for c in chunks:
        if merged and len(c) < min_chars and len(merged[-1]) + len(c) + 1 <= max_chars:
            merged[-1] = merged[-1] + " " + c
        else:
            merged.append(c)

    return [{"text": c, "start": i} for i, c in enumerate(merged)]
