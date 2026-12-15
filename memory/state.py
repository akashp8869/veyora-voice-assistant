# memory/state.py
from typing import TypedDict, Optional


class AgentState(TypedDict, total=False):
    # ─── conversation identity ───
    thread_id: str
    messages: list                  # capped at 30 in output_guard_node
    user_input: str
    output_mode: str                # "text" | "voice"

    # ─── durable slots (persisted across turns) ───
    is_verified: bool
    customer_id: Optional[str]      # "51" ... "70"
    order_id: Optional[str]         # "ORD-9101" ...
    asset_id: Optional[str]         # "AST-5101" ...
    warranty_status: Optional[str]  # "IN_WARRANTY" | "OUT_OF_WARRANTY"
    pending_ticket: Optional[dict]  # {"asset_id", "issue", "warranty_status"}

    # ─── NEW: mid-verification memory ───
    pending_phone: Optional[str]    # 10-digit phone captured this turn, waiting for customer ID
    pending_cid: Optional[str]      # 2-digit customer ID captured this turn, waiting for phone

    # ─── routing ───
    route: Optional[str]            # "order" | "policy" | "service" | "escalation"

    # ─── transient (flushed at end of turn in output_guard_node) ───
    retrieved_chunks: list
    tool_results: list

    # ─── output ───
    draft_response: Optional[str]
    final_answer: Optional[str]