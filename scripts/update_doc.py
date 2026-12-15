"""
Update ONE document in the ChromaDB vector store.

Usage (from voice_assistant/):
    python scripts/update_doc.py knowledge_base/01_governance/VEY-VER-005_customer_verification_policy.md

Or update multiple at once:
    python scripts/update_doc.py knowledge_base/01_governance/VEY-VER-005_*.md knowledge_base/support/DOC-005*.md
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rag.ingest_pipeline import update_single_doc


def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/update_doc.py <path-to-doc.md> [<path> ...]")
        print("Example: python scripts/update_doc.py knowledge_base/01_governance/VEY-VER-005_customer_verification_policy.md")
        sys.exit(1)

    for arg in sys.argv[1:]:
        path = Path(arg)
        if not path.is_absolute():
            path = ROOT / path
        print(f"\nUpdating: {path.name}")
        try:
            update_single_doc(path)
        except Exception as e:
            print(f"  ERROR: {e}")


if __name__ == "__main__":
    main()