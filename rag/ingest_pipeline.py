from __future__ import annotations
import hashlib
from pathlib import Path
import chromadb
import config
from .embedder import embed
from .recursive_chunker import split_markdown
from .semantic_chunker import semantic_chunks


def _stable_id(doc_id: str, chunk_text: str, idx: int) -> str:
    h = hashlib.md5((doc_id + chunk_text[:80] + str(idx)).encode()).hexdigest()[:10]
    return f"{doc_id}-{h}"


def _iter_docs(kb_dir: Path):
    for p in sorted(kb_dir.rglob("*.md")):
        if "datasets" in p.parts:
            continue          # skip — lives in Django/Postgres, not RAG
        doc_id = p.stem.split("_")[0]
        yield doc_id, p.read_text(encoding="utf-8")


def build_index(kb_dir: Path | None = None):
    kb_dir = kb_dir or Path(config.KB_DIR)
    client = chromadb.PersistentClient(path=config.CHROMA_DIR)

    for name in (config.COLL_RECURSIVE, config.COLL_SEMANTIC):
        try:
            client.delete_collection(name)
        except Exception:
            pass
    rec_coll = client.create_collection(config.COLL_RECURSIVE)
    sem_coll = client.create_collection(config.COLL_SEMANTIC)

    total = 0
    for doc_id, text in _iter_docs(kb_dir):
        rec = split_markdown(text)
        sem = semantic_chunks(text)

        for tag, chunks, coll in [("rec", rec, rec_coll), ("sem", sem, sem_coll)]:
            if not chunks:
                continue
            texts = [c["text"] for c in chunks]
            emb = embed(texts)
            ids = [_stable_id(doc_id, t, i) for i, t in enumerate(texts)]
            metas = [{"doc_id": doc_id, "chunk_type": tag, "chunk_idx": i}
                     for i in range(len(texts))]
            coll.add(ids=ids, embeddings=emb, documents=texts, metadatas=metas)

        total += 1
        print(f"  indexed {doc_id}  (recursive={len(rec)}, semantic={len(sem)})")

    print(f"Done. Indexed {total} documents.")

def update_single_doc(doc_path: Path):
    """
    Update ONE document in the existing ChromaDB collections.

    - Deletes all chunks with matching doc_id (from both collections)
    - Re-chunks and re-embeds the file
    - Re-inserts with the same stable IDs

    Leaves all other docs untouched. Fast — one file, one embed batch.
    """
    doc_path = Path(doc_path)
    if not doc_path.exists():
        raise FileNotFoundError(f"File not found: {doc_path}")

    doc_id = doc_path.stem.split("_")[0]
    text = doc_path.read_text(encoding="utf-8")

    client = chromadb.PersistentClient(path=config.CHROMA_DIR)

    # Ensure collections exist (idempotent)
    rec_coll = client.get_or_create_collection(config.COLL_RECURSIVE)
    sem_coll = client.get_or_create_collection(config.COLL_SEMANTIC)

    # Delete existing chunks for this doc_id (across BOTH collections)
    before = {
        "recursive": rec_coll.count(),
        "semantic": sem_coll.count(),
    }
    for coll in (rec_coll, sem_coll):
        try:
            coll.delete(where={"doc_id": doc_id})
        except Exception as e:
            # no existing chunks for this doc — ok, we're just adding new ones
            print(f"  [skip delete in {coll.name}] {e}")

    # Re-chunk
    rec = split_markdown(text)
    sem = semantic_chunks(text)

    # Re-embed + insert
    added = {"recursive": 0, "semantic": 0}
    for tag, chunks, coll in [("rec", rec, rec_coll), ("sem", sem, sem_coll)]:
        if not chunks:
            continue
        texts = [c["text"] for c in chunks]
        emb = embed(texts)
        ids = [_stable_id(doc_id, t, i) for i, t in enumerate(texts)]
        metas = [
            {"doc_id": doc_id, "chunk_type": tag, "chunk_idx": i}
            for i in range(len(texts))
        ]
        coll.add(ids=ids, embeddings=emb, documents=texts, metadatas=metas)

        if tag == "rec":
            added["recursive"] = len(chunks)
        else:
            added["semantic"] = len(chunks)

    after = {
        "recursive": rec_coll.count(),
        "semantic": sem_coll.count(),
    }

    print(f"  updated {doc_id}:")
    print(f"    recursive: {before['recursive']} → {after['recursive']} "
          f"(replaced with {added['recursive']} chunks)")
    print(f"    semantic : {before['semantic']} → {after['semantic']} "
          f"(replaced with {added['semantic']} chunks)")

    return {
        "doc_id": doc_id,
        "recursive_chunks": added["recursive"],
        "semantic_chunks": added["semantic"],
    }


if __name__ == "__main__":
    build_index()
