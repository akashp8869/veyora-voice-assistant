from .llm import light_llm
from rag.hybrid_retriever import retrieve
from rag.reranker import rerank


def policy_agent_node(state):
    user = state["user_input"]
    cands = rerank(user, retrieve(user, k=8))

    if not cands:
        state["draft_response"] = (
            "I don't have enough grounded information to answer that reliably. "
            "Would you like me to escalate to a human agent?"
        )
        return state

    ctx = "\n\n---\n\n".join(c["text"] for c in cands)
    llm = light_llm()
    prompt = (
        "You are a helpful appliance assistant. Answer STRICTLY from the context.\n"
        "If the answer isn't in the context, say so - do not invent warranty terms, "
        "prices, or specs. Keep answers short and conversational (voice-friendly).\n\n"
        "Context:\n" + ctx + "\n\n"
        "Question: " + user + "\n"
        "Answer:"
    )
    state["draft_response"] = llm.invoke(prompt).content.strip()
    state["retrieved_chunks"] = [c["meta"] for c in cands]
    return state
