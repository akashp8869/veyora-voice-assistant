"""
Run the full demo scenario suite against a running voice assistant.

Usage (from voice_assistant/):
    python demo/run_demo.py
    python demo/run_demo.py --url http://localhost:8100
    python demo/run_demo.py --scenario S3_order_full_flow
    python demo/run_demo.py > demo/report.txt
"""
import argparse
import json
import sys
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
DEFAULT_URL = "http://localhost:8100"


def run_turn(base, thread_id, message):
    try:
        r = requests.post(
            f"{base}/chat",
            json={"thread_id": thread_id, "message": message},
            timeout=60,
        )
        r.raise_for_status()
        return r.json()
    except requests.RequestException as e:
        return {"answer": f"[ERROR] {e}", "route": "error", "_error": True}


def print_turn(msg, result, expected_route):
    answer = result.get("answer", "(no answer)")
    route = result.get("route", "(no route)")
    warranty = result.get("warranty_status")
    blocked = result.get("blocked")

    if expected_route == "__blocked__":
        ok = bool(blocked) or "can't help" in answer.lower()
    else:
        ok = (route == expected_route) and not result.get("_error")

    mark = "PASS" if ok else "FAIL"
    print(f"  [{mark}] user  : {msg}")
    print(f"         route : {route}" + (f"  warranty={warranty}" if warranty else ""))
    tail = "..." if len(answer) > 200 else ""
    print(f"         answer: {answer[:200]}{tail}")
    print()
    return ok


def run_scenario(base, scenario):
    print("=" * 72)
    print(f"{scenario['id']} - {scenario['title']}")
    print("-" * 72)
    if scenario.get("showcase_note"):
        print(f"Note: {scenario['showcase_note']}")
        print()

    all_ok = True
    for turn in scenario["turns"]:
        result = run_turn(base, scenario["thread_id"], turn["message"])
        ok = print_turn(turn["message"], result, turn.get("expected_route", ""))
        all_ok = all_ok and ok
    return all_ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default=DEFAULT_URL)
    ap.add_argument("--scenario", help="only run one scenario by id")
    args = ap.parse_args()

    try:
        r = requests.get(f"{args.url}/health", timeout=5)
        r.raise_for_status()
    except Exception as e:
        print(f"[!] Cannot reach {args.url}: {e}")
        print("    Start the server:  uvicorn main:app --reload --port 8100")
        sys.exit(1)

    data = json.loads((HERE / "scenarios.json").read_text(encoding="utf-8"))
    scenarios = data["scenarios"]
    if args.scenario:
        scenarios = [s for s in scenarios if s["id"] == args.scenario]
        if not scenarios:
            print(f"No scenario with id {args.scenario}")
            sys.exit(1)

    results = []
    for sc in scenarios:
        results.append((sc["id"], run_scenario(args.url, sc)))

    print("=" * 72)
    print("SUMMARY")
    print("=" * 72)
    for sid, ok in results:
        print(f"  [{'PASS' if ok else 'FAIL'}]  {sid}")
    total = len(results)
    passed = sum(1 for _, ok in results if ok)
    print()
    print(f"  {passed}/{total} scenarios passed")
    sys.exit(0 if passed == total else 1)


if __name__ == "__main__":
    main()
