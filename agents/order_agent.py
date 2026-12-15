import re
from .llm import light_llm
from tools.django_client import get_client
from rag.hybrid_retriever import retrieve
from rag.reranker import rerank


def _answer_with_context(question, context, facts=""):
    llm = light_llm()
    prompt = (
        "You are a helpful appliance e-commerce assistant. "
        "Answer using ONLY the context below. If insufficient, say you'll escalate.\n\n"
        "Facts (from backend APIs):\n" + facts + "\n\n"
        "Retrieved context:\n" + context + "\n\n"
        "User question: " + question + "\n"
        "Answer concisely:"
    )
    return llm.invoke(prompt).content.strip()


def order_agent_node(state):
    user = state["user_input"]
    client = get_client()

    # Gate 0: not verified → hand off to service flow (ask for phone + customer ID)
    if not state.get("is_verified"):
        state["draft_response"] = (
            "To check your order, I first need to verify you. "
            "Please share your registered phone number (10 digits) "
            "and your customer ID."
        )
        return state

    # Gate 1: extract order id (or use stored slot)
    m = re.search(r"\bORD-[A-Z0-9]{3,}\b", user, re.I)
    order_id = m.group(0).upper() if m else state.get("order_id")

    if order_id and state.get("is_verified"):
        try:
            status = client.order_status(order_id)
            shipment = client.order_shipment(order_id)
            facts = (
                "Order " + order_id
                + " status=" + str(status.get("status"))
                + ", courier=" + str(shipment.get("courier"))
                + ", tracking=" + str(shipment.get("tracking_number"))
                + ", delivery_date=" + str(shipment.get("delivery_date"))
            )
            policy_ctx = rerank(user, retrieve(user + " delivery policy", k=4))
            ctx = "\n\n".join(c["text"] for c in policy_ctx) if policy_ctx else ""
            state["draft_response"] = _answer_with_context(user, ctx, facts)
            state["order_id"] = order_id
            return state
        except Exception as e:
            state["draft_response"] = f"I couldn't fetch order {order_id} right now. ({e})"
            return state

    cands = rerank(user, retrieve(user + " delivery FAQ policy", k=6))
    ctx = "\n\n".join(c["text"] for c in cands) if cands else ""
    if ctx:
        state["draft_response"] = _answer_with_context(user, ctx)
    else:
        state["draft_response"] = (
            "I don't have that delivery info handy. "
            "I can connect you to a support agent if you'd like."
        )
    return state
