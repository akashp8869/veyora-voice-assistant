"""
Retrieval accuracy + RAGAS scoring. Saves history to evaluations/history/.

Usage (from voice_assistant/):
    python evaluations/log_accuracy.py
    python evaluations/log_accuracy.py --no-ragas
    python evaluations/log_accuracy.py --limit 4          # only first 4 policy questions
    python evaluations/log_accuracy.py --show-history
"""
import argparse
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path
from ragas import RunConfig

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv
load_dotenv(ROOT / ".env")

from rag.hybrid_retriever import retrieve
from rag.reranker import rerank
from agents.llm import light_llm

BENCH = HERE / "benchmark_dataset"
HIST = HERE / "history"


def retrieval_accuracy():
    policy_file = BENCH / "01_policy_benchmark.json"
    if not policy_file.exists():
        return None
    items = json.loads(policy_file.read_text(encoding="utf-8"))
    items = [it for it in items if "expected_doc_id" in it]
    if not items:
        return None

    hit_at = {1: 0, 3: 0, 5: 0, 8: 0}
    mrr_sum = 0.0
    details = []

    for it in items:
        q = it["question"]
        expected = it["expected_doc_id"]
        cands = rerank(q, retrieve(q, k=8))
        top_docs = [c["meta"]["doc_id"] for c in cands]

        rank = None
        for i, d in enumerate(top_docs, 1):
            if d == expected:
                rank = i
                break

        for k in hit_at:
            if rank and rank <= k:
                hit_at[k] += 1
        if rank:
            mrr_sum += 1.0 / rank

        details.append({
            "id": it.get("id"),
            "question": q,
            "expected": expected,
            "top3": top_docs[:3],
            "rank": rank,
        })

    n = len(items)
    return {
        "n": n,
        "hit@1": hit_at[1] / n,
        "hit@3": hit_at[3] / n,
        "hit@5": hit_at[5] / n,
        "hit@8": hit_at[8] / n,
        "mrr": mrr_sum / n,
        "details": details,
    }


def _extract_scores(result) -> dict:
    """
    Extract mean per-metric scores.

    Compatible with:
      - ragas 0.3 -> evaluate() returns a plain dict
      - ragas 0.4 -> evaluate() returns an EvaluationResult object with .to_pandas()
    """
    # ragas 0.3 — dict
    if isinstance(result, dict):
        return {k: float(v) for k, v in result.items()}

    # ragas 0.4 — EvaluationResult
    if hasattr(result, "to_pandas"):
        try:
            df = result.to_pandas()
            out = {}
            skip = {"user_input", "response", "retrieved_contexts",
                    "reference", "reference_contexts", "question"}
            for col in df.columns:
                if col in skip:
                    continue
                try:
                    out[col] = float(df[col].mean())
                except Exception:
                    pass
            return out
        except Exception as e:
            print(f"  _extract_scores: to_pandas failed ({e}); trying .scores")
            try:
                rows = list(result.scores)
                if rows and isinstance(rows[0], dict):
                    keys = set().union(*(r.keys() for r in rows))
                    out = {}
                    for k in keys:
                        vals = [r.get(k) for r in rows if isinstance(r.get(k), (int, float))]
                        if vals:
                            out[k] = sum(vals) / len(vals)
                    return out
            except Exception as e2:
                print(f"  _extract_scores: .scores also failed ({e2})")
            return {}

    # last resort — try dict-like
    try:
        return {k: float(v) for k, v in result.items()}
    except Exception:
        return {}


def ragas_accuracy(limit: int = 0):
    try:
        from ragas import evaluate
        from ragas.metrics import faithfulness, context_precision, context_recall
        from datasets import Dataset
        from ragas.llms import LangchainLLMWrapper
        from ragas.embeddings import LangchainEmbeddingsWrapper
        from langchain_openai import ChatOpenAI
        from langchain_huggingface import HuggingFaceEmbeddings
        from openai import RateLimitError
    except ImportError as e:
        print(f"  RAGAS deps missing ({e}). Run:  pip install -r requirements-eval.txt")
        return None

    policy_file = BENCH / "01_policy_benchmark.json"
    if not policy_file.exists():
        return None
    items = json.loads(policy_file.read_text(encoding="utf-8"))
    items = [it for it in items if "question" in it]
    if limit and limit > 0:
        items = items[:limit]
    if not items:
        return None

    print(f"  Evaluating {len(items)} policy questions...")

    judge_llm = LangchainLLMWrapper(ChatOpenAI(
        model=os.getenv("LLM_LIGHT", "openai/gpt-oss-20b"),
        api_key=os.getenv("GROQ_API_KEY"),
        base_url=os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1"),
        temperature=0,
        max_retries=10,
        max_tokens=8000,      # ← ADD THIS — output cap for judge; RAGAS needs long responses
        timeout=120,          # ← ADD THIS — judge can take 60-90s under rate-limit backoff
    ))
    judge_emb = LangchainEmbeddingsWrapper(HuggingFaceEmbeddings(
        model_name=os.getenv("EMBED_MODEL", "BAAI/bge-m3"),
    ))

    # Build the (question, answer, contexts, ground_truth) rows
    rows = {"question": [], "answer": [], "contexts": [], "ground_truth": []}
    for i, it in enumerate(items, 1):
        q = it["question"]
        print(f"    [{i}/{len(items)}] generating answer for: {q[:60]}")
        cands = rerank(q, retrieve(q, k=8))
        ctx = "\n\n".join(c["text"] for c in cands) if cands else ""
        prompt = "Answer strictly from context.\n\nContext:\n" + ctx + "\n\nQ: " + q + "\nA:"
        ans = light_llm().invoke(prompt).content.strip()
        rows["question"].append(q)
        rows["answer"].append(ans)
        rows["contexts"].append([c["text"] for c in cands])
        rows["ground_truth"].append(it.get("ground_truth", ""))

    ds = Dataset.from_dict(rows)

    # Retry loop around evaluate() — survives per-minute 429 bursts
    result = None
    last_err = None
    for attempt in range(4):
        try:
            result = evaluate(
                ds,
                metrics=[faithfulness, context_precision, context_recall],
                llm=judge_llm,
                embeddings=judge_emb,
                run_config=RunConfig(
                max_tokens=8000,
                timeout=180,
            ),
            )
            break
        except RateLimitError as e:
            last_err = e
            wait = 60 * (attempt + 1)   # 60, 120, 180, 240 s
            print(f"  Rate limited (attempt {attempt+1}/4). Sleeping {wait}s...")
            time.sleep(wait)
        except Exception as e:
            # Non-rate-limit errors are real bugs — don't swallow
            print(f"  RAGAS error: {type(e).__name__}: {e}")
            return None

    if result is None:
        print(f"  RAGAS skipped — rate limited after 4 retries")
        if last_err:
            print(f"  Last error: {last_err}")
        return None

    return _extract_scores(result)


def save_run(record):
    HIST.mkdir(parents=True, exist_ok=True)
    ts = record["timestamp"].replace(":", "-").replace(" ", "_")
    path = HIST / f"run_{ts}.json"
    path.write_text(json.dumps(record, indent=2), encoding="utf-8")
    return path


def show_history():
    if not HIST.exists() or not list(HIST.glob("run_*.json")):
        print("No history yet. Run: python evaluations/log_accuracy.py")
        return
    runs = sorted(HIST.glob("run_*.json"))
    print(f"\n{'timestamp':<22} {'Hit@1':>7} {'Hit@3':>7} {'MRR':>7} {'Faith':>7} {'CtxPrec':>8} {'CtxRec':>7}")
    print("-" * 78)
    for r in runs:
        d = json.loads(r.read_text(encoding="utf-8"))
        ret = d.get("retrieval") or {}
        rag = d.get("ragas") or {}
        print(f"{d['timestamp']:<22} "
              f"{ret.get('hit@1', 0):>7.3f} "
              f"{ret.get('hit@3', 0):>7.3f} "
              f"{ret.get('mrr', 0):>7.3f} "
              f"{rag.get('faithfulness', 0):>7.3f} "
              f"{rag.get('context_precision', 0):>8.3f} "
              f"{rag.get('context_recall', 0):>7.3f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-ragas", action="store_true", help="skip RAGAS (deterministic only)")
    ap.add_argument("--limit", type=int, default=0,
                    help="evaluate only first N policy questions (saves rate-limit budget)")
    ap.add_argument("--show-history", action="store_true", help="print past runs")
    args = ap.parse_args()

    if args.show_history:
        show_history()
        return

    record = {"timestamp": datetime.now().isoformat(timespec="seconds")}

    print("Computing deterministic retrieval accuracy...")
    ret = retrieval_accuracy()
    if ret:
        record["retrieval"] = {
            "hit@1": round(ret["hit@1"], 4),
            "hit@3": round(ret["hit@3"], 4),
            "hit@5": round(ret["hit@5"], 4),
            "hit@8": round(ret["hit@8"], 4),
            "mrr": round(ret["mrr"], 4),
            "n": ret["n"],
        }
        print(f"  Hit@1={ret['hit@1']:.3f}  Hit@3={ret['hit@3']:.3f}  "
              f"Hit@5={ret['hit@5']:.3f}  MRR={ret['mrr']:.3f}  (n={ret['n']})")

        misses = [d for d in ret["details"] if d["rank"] is None]
        if misses:
            print(f"  Misses ({len(misses)}):")
            for m in misses:
                print(f"    - {m['question']}")
                print(f"        expected={m['expected']}  got={m['top3']}")

    if not args.no_ragas:
        print("\nRunning RAGAS (LLM-judged)...")
        rag = ragas_accuracy(limit=args.limit)
        if rag:
            record["ragas"] = {k: round(v, 4) for k, v in rag.items()}
            for k, v in rag.items():
                print(f"  {k}: {v:.3f}")

    path = save_run(record)
    print(f"\nSaved: {path.relative_to(ROOT)}")

    runs = sorted(HIST.glob("run_*.json"))
    if len(runs) >= 2:
        prev = json.loads(runs[-2].read_text(encoding="utf-8"))
        print("\nvs previous run:")
        for section in ("retrieval", "ragas"):
            cur_s = record.get(section) or {}
            prev_s = prev.get(section) or {}
            for k in cur_s:
                if k in prev_s and isinstance(cur_s[k], (int, float)):
                    delta = cur_s[k] - prev_s[k]
                    arrow = "\u2191" if delta > 0.001 else ("\u2193" if delta < -0.001 else "=")
                    print(f"  {section}.{k}: {prev_s[k]:.3f} \u2192 {cur_s[k]:.3f}  ({arrow} {delta:+.3f})")


if __name__ == "__main__":
    main()