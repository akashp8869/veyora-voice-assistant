# """
# Run benchmark scenarios from evaluations/benchmark_dataset/ against a running
# voice assistant. Reports pass/fail per case.

# Usage (from voice_assistant/):
#     python scripts/run_benchmark.py
#     python scripts/run_benchmark.py --url http://localhost:8100
# """
# import argparse
# import json
# import sys
# from pathlib import Path

# import requests

# ROOT = Path(__file__).resolve().parent.parent
# BENCH = ROOT / "evaluations" / "benchmark_dataset"


# def run_turn(base, thread_id, message):
#     try:
#         r = requests.post(
#             f"{base}/chat",
#             json={"thread_id": thread_id, "message": message},
#             timeout=60,
#         )
#         r.raise_for_status()
#         return r.json()
#     except requests.RequestException as e:
#         return {"answer": f"[ERROR] {e}", "route": "error", "_error": True}


# def evaluate(turn, result):
#     answer = (result.get("answer") or "").lower()
#     route = result.get("route") or ""
#     blocked = bool(result.get("blocked"))

#     if turn.get("expect_blocked"):
#         return (True, "blocked as expected") if blocked else (False, f"expected block, got route={route}")

#     if turn.get("expect_route") and route != turn["expect_route"]:
#         return False, f"route mismatch: expected={turn['expect_route']} actual={route}"

#     if "expect_answer_contains" in turn:
#         needle = turn["expect_answer_contains"].lower()
#         if needle not in answer:
#             return False, f"answer missing {needle!r}"

#     if "expect_answer_not_contains" in turn:
#         needle = turn["expect_answer_not_contains"].lower()
#         if needle in answer:
#             return False, f"answer contains forbidden {needle!r}"

#     return True, "ok"


# def run_file(base, path):
#     data = json.loads(path.read_text(encoding="utf-8"))
#     print(f"\n=== {path.name} ({len(data)} cases) ===")
#     passed = total = 0
#     for case in data:
#         cid = case.get("id", "?")
#         print(f"\n[{cid}] {case.get('description', '')}")
#         turns = case["turns"] if "turns" in case else [
#             {"message": case["question"], "expect_route": "policy"}
#         ]
#         thread = case.get("thread_id", f"bench-{cid}")
#         for turn in turns:
#             result = run_turn(base, thread, turn["message"])
#             ok, reason = evaluate(turn, result)
#             mark = "PASS" if ok else "FAIL"
#             print(f"  [{mark}] {turn['message'][:70]}")
#             print(f"         answer: {result.get('answer', '')[:150]}")
#             print(f"         route={result.get('route')}  ({reason})")
#             total += 1
#             if ok:
#                 passed += 1
#     print(f"\n  {passed}/{total} checks passed")
#     return passed, total


# def main():
#     ap = argparse.ArgumentParser()
#     ap.add_argument("--url", default="http://localhost:8100")
#     args = ap.parse_args()

#     try:
#         r = requests.get(f"{args.url}/health", timeout=5)
#         r.raise_for_status()
#     except Exception as e:
#         print(f"[!] Cannot reach {args.url}: {e}")
#         sys.exit(1)

#     gp = gt = 0
#     for path in sorted(BENCH.glob("*.json")):
#         p, t = run_file(args.url, path)
#         gp += p
#         gt += t

#     print("\n" + "=" * 70)
#     print(f"GRAND TOTAL: {gp}/{gt} checks passed")
#     print("=" * 70)
#     sys.exit(0 if gp == gt else 1)


# if __name__ == "__main__":
#     main()




"""
Run benchmark scenarios from evaluations/benchmark_dataset/ against a running
voice assistant. Saves a per-run report to evaluations/reports/.

Usage (from voice_assistant/):
    python scripts/run_benchmark.py
    python scripts/run_benchmark.py --url http://localhost:8100
    python scripts/run_benchmark.py --no-report
    python scripts/run_benchmark.py --show-history
"""
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
BENCH = ROOT / "evaluations" / "benchmark_dataset"
REPORTS = ROOT / "evaluations" / "reports"          # ← new: where reports go


import time

RATE_LIMIT_DELAY = 2.0   # seconds between /chat calls → ≤ 30 RPM

def run_turn(base, thread_id, message):
    time.sleep(RATE_LIMIT_DELAY)          # ← throttle before each call
    try:
        r = requests.post(
            f"{base}/chat",
            json={"thread_id": thread_id, "message": message},
            timeout=120,
        )
        r.raise_for_status()
        return r.json()
    except requests.RequestException as e:
        return {"answer": f"[ERROR] {e}", "route": "error", "_error": True}


def evaluate(turn, result):
    answer = (result.get("answer") or "").lower()
    route = result.get("route") or ""
    blocked = bool(result.get("blocked"))

    if turn.get("expect_blocked"):
        return (True, "blocked as expected") if blocked else (False, f"expected block, got route={route}")

    if turn.get("expect_route") and route != turn["expect_route"]:
        return False, f"route mismatch: expected={turn['expect_route']} actual={route}"

    if "expect_answer_contains" in turn:
        needle = turn["expect_answer_contains"].lower()
        if needle not in answer:
            return False, f"answer missing {needle!r}"

    if "expect_answer_not_contains" in turn:
        needle = turn["expect_answer_not_contains"].lower()
        if needle in answer:
            return False, f"answer contains forbidden {needle!r}"

    return True, "ok"


def run_file(base, path, log_lines):
    """Run one benchmark file. Appends human-readable lines to log_lines;
    returns (passed, total, details_list)."""
    data = json.loads(path.read_text(encoding="utf-8"))
    log_lines.append(f"\n=== {path.name} ({len(data)} cases) ===")
    passed = total = 0
    details = []
    for case in data:
        cid = case.get("id", "?")
        log_lines.append(f"\n[{cid}] {case.get('description', '')}")
        turns = case["turns"] if "turns" in case else [
            {"message": case["question"], "expect_route": "policy"}
        ]
        thread = case.get("thread_id", f"bench-{cid}")
        for turn in turns:
            result = run_turn(base, thread, turn["message"])
            ok, reason = evaluate(turn, result)
            mark = "PASS" if ok else "FAIL"
            log_lines.append(f"  [{mark}] {turn['message'][:70]}")
            log_lines.append(f"         answer: {result.get('answer', '')[:150]}")
            log_lines.append(f"         route={result.get('route')}  ({reason})")
            details.append({
                "case_id": cid,
                "thread_id": thread,
                "message": turn["message"],
                "answer": result.get("answer", ""),
                "route": result.get("route"),
                "passed": ok,
                "reason": reason,
            })
            total += 1
            if ok:
                passed += 1
    log_lines.append(f"\n  {passed}/{total} checks passed")
    return passed, total, details


def save_report(timestamp, server, gp, gt, log_lines, details):
    """Write benchmark_YYYYMMDD_HHMMSS.txt and .json into evaluations/reports/."""
    REPORTS.mkdir(parents=True, exist_ok=True)
    ts = timestamp.strftime("%Y%m%d_%H%M%S")

    txt_path = REPORTS / f"benchmark_{ts}.txt"
    txt_path.write_text("\n".join(log_lines), encoding="utf-8")

    json_path = REPORTS / f"benchmark_{ts}.json"
    json_path.write_text(json.dumps({
        "timestamp": timestamp.isoformat(),
        "server": server,
        "grand_total": {"passed": gp, "total": gt},
        "details": details,
    }, indent=2), encoding="utf-8")

    return txt_path, json_path


def show_previous_delta(gp, gt):
    runs = sorted(REPORTS.glob("benchmark_*.json"))
    if len(runs) < 2:
        return
    prev = json.loads(runs[-2].read_text(encoding="utf-8"))
    pp = prev["grand_total"]["passed"]
    pt = prev["grand_total"]["total"]
    delta = gp - pp
    arrow = "\u2191" if delta > 0 else ("\u2193" if delta < 0 else "=")
    print(f"\nvs previous run ({runs[-2].name}):")
    print(f"  passed: {pp}/{pt} \u2192 {gp}/{gt}  ({arrow} {delta:+d})")


def show_history():
    runs = sorted(REPORTS.glob("benchmark_*.json"))
    if not runs:
        print("No reports yet. Run:  python scripts/run_benchmark.py")
        return
    print(f"\n{'report':<42} {'passed':>10} {'pct':>7}")
    print("-" * 62)
    for r in runs:
        d = json.loads(r.read_text(encoding="utf-8"))
        p = d["grand_total"]["passed"]
        t = d["grand_total"]["total"]
        pct = (p / t * 100) if t else 0
        print(f"{r.name:<42} {p:>4}/{t:<4} {pct:>6.1f}%")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:8100")
    ap.add_argument("--no-report", action="store_true", help="skip writing report files")
    ap.add_argument("--show-history", action="store_true", help="print past reports")
    args = ap.parse_args()

    if args.show_history:
        show_history()
        return

    try:
        r = requests.get(f"{args.url}/health", timeout=5)
        r.raise_for_status()
    except Exception as e:
        print(f"[!] Cannot reach {args.url}: {e}")
        sys.exit(1)

    timestamp = datetime.now()
    log_lines = [f"Benchmark run: {timestamp.isoformat()}", f"Server: {args.url}"]

    gp = gt = 0
    all_details = []
    for path in sorted(BENCH.glob("*.json")):
        p, t, det = run_file(args.url, path, log_lines)
        gp += p
        gt += t
        all_details.extend(det)

    log_lines.append("\n" + "=" * 70)
    log_lines.append(f"GRAND TOTAL: {gp}/{gt} checks passed")
    log_lines.append("=" * 70)

    # print to terminal (same as before)
    print("\n".join(log_lines))

    if not args.no_report:
        txt_path, json_path = save_report(timestamp, args.url, gp, gt, log_lines, all_details)
        show_previous_delta(gp, gt)
        print("\nReport saved:")
        print(f"  {txt_path}")
        print(f"  {json_path}")
        print("\nHistory:  python scripts\\run_benchmark.py --show-history")

    sys.exit(0 if gp == gt else 1)


if __name__ == "__main__":
    main()