import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rag.ingest_pipeline import build_index

if __name__ == "__main__":
    kb = ROOT / "knowledge_base"
    print("Indexing documents from " + str(kb))
    build_index(kb)
