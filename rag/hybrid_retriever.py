import re
from functools import lru_cache
import chromadb
import config
from .embedder import embed


@lru_cache(maxsize=1)
def _client():
    return chromadb.PersistentClient(path=config.CHROMA_DIR)


def _collections():
    client = _client()
    return (
        client.get_or_create_collection(config.COLL_RECURSIVE),
        client.get_or_create_collection(config.COLL_SEMANTIC),
    )


def _tokenize(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def _lexical_boost(query_tokens, doc):
    doc_tokens = _tokenize(doc)
    if not doc_tokens:
        return 0.0
    return len(query_tokens & doc_tokens) / len(query_tokens | doc_tokens)


def retrieve(query: str, k: int = 8, where=None):
    rec, sem = _collections()
    q_emb = embed(query)[0]
    q_tokens = _tokenize(query)

    candidates = []
    for coll in (rec, sem):
        try:
            r = coll.query(query_embeddings=[q_emb], n_results=k, where=where,
                           include=["documents", "metadatas", "distances"])
        except Exception:
            r = coll.query(query_embeddings=[q_emb], n_results=k,
                           include=["documents", "metadatas", "distances"])
        for doc, meta, dist in zip(r["documents"][0], r["metadatas"][0], r["distances"][0]):
            candidates.append({
                "text": doc,
                "meta": meta,
                "dense_distance": dist,
                "lex_boost": _lexical_boost(q_tokens, doc),
                "source": coll.name,
            })

    seen = {}
    for c in candidates:
        key = c["text"][:200]
        if key not in seen or c["lex_boost"] > seen[key]["lex_boost"]:
            seen[key] = c
    uniq = list(seen.values())

    for c in uniq:
        c["rrf"] = 1.0 / (1 + c["dense_distance"]) + 0.3 * c["lex_boost"]

    uniq.sort(key=lambda x: x["rrf"], reverse=True)
    return uniq[:k]
