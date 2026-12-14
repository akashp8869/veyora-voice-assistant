import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from agents.graph import get_graph


def ask(thread_id, msg):
    g = get_graph()
    cfg = {"configurable": {"thread_id": thread_id}}
    prev = g.get_state(cfg).values or {}
    state_in = dict(prev)
    state_in.update({
        "thread_id": thread_id,
        "output_mode": "text",
        "user_input": msg,
        "messages": (prev.get("messages") or []) + [{"role": "user", "content": msg}],
    })
    out = g.invoke(state_in, cfg)
    print("\nQ: " + msg)
    print("A: " + str(out.get("final_answer")))
    print("route=" + str(out.get("route")))


if __name__ == "__main__":
    ask("smoke-1", "What is the warranty policy for refrigerators?")
    ask("smoke-1", "Where is my order ORD-9081?")
