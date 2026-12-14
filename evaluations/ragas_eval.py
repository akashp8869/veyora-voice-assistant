import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rag.hybrid_retriever import retrieve
from rag.reranker import rerank
from agents.llm import light_llm


def answer(q):
    cands = rerank(q, retrieve(q, k=8))
    ctx = "\n\n".join(c["text"] for c in cands) if cands else ""
    prompt = (
        "Answer strictly from context.\n\nContext:\n" + ctx
        + "\n\nQ: " + q + "\nA:"
    )
    return light_llm().invoke(prompt).content.strip(), [c["text"] for c in cands]


def run(bench_dir: Path):
    try:
        from ragas import evaluate
        from ragas.metrics import faithfulness, context_precision, context_recall
        from datasets import Dataset
    except ImportError:
        print("Install eval deps:  pip install -r requirements-eval.txt")
        return

    for f in sorted(bench_dir.glob("*.json")):
        items = json.loads(f.read_text())
        rows = {"question": [], "answer": [], "contexts": [], "ground_truth": []}
        for it in items:
            a, ctxs = answer(it["question"])
            rows["question"].append(it["question"])
            rows["answer"].append(a)
            rows["contexts"].append(ctxs)
            rows["ground_truth"].append(it.get("ground_truth", ""))
        ds = Dataset.from_dict(rows)
        result = evaluate(ds, metrics=[
            faithfulness, context_precision, context_recall,
        ])
        print("\n" + f.name + ":")
        for k, v in result.items():
            print("  " + k + ": " + format(v, ".3f"))


if __name__ == "__main__":
    run(ROOT / "evaluations" / "benchmark_dataset")
