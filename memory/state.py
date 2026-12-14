from typing import TypedDict, Optional


class AgentState(TypedDict, total=False):
    thread_id: str
    messages: list
    user_input: str
    output_mode: str

    is_verified: bool
    customer_id: Optional[str]
    order_id: Optional[str]
    asset_id: Optional[str]
    warranty_status: Optional[str]
    pending_ticket: Optional[dict]

    route: Optional[str]

    retrieved_chunks: list
    tool_results: list

    draft_response: Optional[str]
    final_answer: Optional[str]
