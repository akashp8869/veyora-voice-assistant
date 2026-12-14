from langgraph.graph import StateGraph, END
from memory.state import AgentState
from memory.checkpointer import get_checkpointer
from guardrails.output_guard import apply as output_guard_apply
from .supervisor import supervisor_node, route_decision
from .order_agent import order_agent_node
from .policy_agent import policy_agent_node
from .service_agent import service_agent_node

MAX_HISTORY = 30


def escalation_node(state):
    state["draft_response"] = (
        "I'll escalate this to a human support agent. "
        "They'll follow up within 24 hours. "
        "Is there anything else I can note down for them?"
    )
    return state


def output_guard_node(state):
    route = state.get("route")
    warranty = state.get("warranty_status")
    allow_cost = (route != "service") or (warranty == "IN_WARRANTY")

    final = output_guard_apply(state.get("draft_response") or "", allow_cost=allow_cost)
    state["final_answer"] = final

    state["retrieved_chunks"] = []
    state["tool_results"] = []

    msgs = (state.get("messages") or []) + [{"role": "assistant", "content": final}]
    state["messages"] = msgs[-MAX_HISTORY:]

    return state


def build_graph():
    b = StateGraph(AgentState)
    b.add_node("supervisor", supervisor_node)
    b.add_node("order_agent", order_agent_node)
    b.add_node("policy_agent", policy_agent_node)
    b.add_node("service_agent", service_agent_node)
    b.add_node("escalation", escalation_node)
    b.add_node("output_guard", output_guard_node)

    b.set_entry_point("supervisor")
    b.add_conditional_edges("supervisor", route_decision, {
        "order": "order_agent",
        "policy": "policy_agent",
        "service": "service_agent",
        "escalation": "escalation",
    })
    for n in ["order_agent", "policy_agent", "service_agent", "escalation"]:
        b.add_edge(n, "output_guard")
    b.add_edge("output_guard", END)

    return b.compile(checkpointer=get_checkpointer())


_graph = None


def get_graph():
    global _graph
    if _graph is None:
        _graph = build_graph()
    return _graph
