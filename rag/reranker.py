def rerank(query: str, candidates, threshold: float = 0.25):
    if not candidates:
        return []
    kept = [c for c in candidates if c.get("rrf", 0) >= threshold]
    return kept if kept else candidates[:3]
