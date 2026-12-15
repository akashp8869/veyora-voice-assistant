import re
import json
from .llm import heavy_llm, extract_json
from tools.django_client import get_client
from rag.hybrid_retriever import retrieve
from rag.reranker import rerank

_SYSTEM = (
    "You are a service-request assistant for home appliances.\n"
    "Decide the next action given the conversation state.\n\n"
    'Return JSON: {"action": "<ask_verify | ask_asset | ask_confirm | create_ticket | check_status | out_of_scope>", '
    '"asset_id": "<optional>", "issue": "<optional short description>", '
    '"confirmation": "<yes/no/unknown>"}'
)


def _policy_context(query):
    cands = rerank(query, retrieve(query + " warranty repair service policy", k=6))
    return "\n\n".join(c["text"] for c in cands) if cands else ""


def service_agent_node(state):
    user = state["user_input"]
    client = get_client()

    # step 1: verification
    if not state.get("is_verified"):
        # phone_m = re.search(r"\+?\d{10,13}", user)
        phone_m = re.search(
            r"(?<!\d)(?:\+?91[\s-]?)?((?:\d[\s-]?){9}\d)(?![\s-]?\d)",
            user
        )

        # case A — user did not include a phone
        if not phone_m:
            state["draft_response"] = (
                "I can help with a service request. First, please share "
                "the registered phone number so I can verify you."
            )
            return state

        # case B — phone provided; try verification
        res = client.verify_customer(phone_m.group(0), state.get("order_id"))

        if res.get("verified"):
            state["is_verified"] = True
            state["customer_id"] = res["customer"]["customer_id"]
            state["pending_phone"] = None   # ← clear after success
            state["pending_cid"] = None
            assets = res.get("assets", [])
            if assets:
                state["asset_id"] = assets[0]["asset_id"]
                state["warranty_status"] = (
                    "IN_WARRANTY" if assets[0]["is_active"] else "OUT_OF_WARRANTY"
                )
            state["draft_response"] = (
                f"Thanks {res['customer']['name']}, you're verified. "
                f"Your registered appliance is {state.get('asset_id', '')}. "
                "Please describe the issue you're facing."
            )
            return state

        # case C — phone provided but did not verify (unknown / wrong)
        err = (res or {}).get("error", "")
        if "no matching" in err.lower():
            state["pending_phone"] = None
            state["pending_cid"] = None
            state["is_verified"] = False

            state["draft_response"] = (
                "I couldn't find an account for that phone number. "
                "Please check it, or share the registered phone number so I can verify you."
            )
        else:
            state["pending_phone"] = None
            state["pending_cid"] = None
            state["is_verified"] = False

            state["draft_response"] = (
                "I couldn't verify that phone number. "
                "Please check it and try again, or share the registered phone number."
            )
        return state

    asset_id = state.get("asset_id")
    if not asset_id:
        m = re.search(r"\bAST-[A-Z0-9]{3,}\b", user, re.I)
        if m:
            asset_id = m.group(0).upper()
            state["asset_id"] = asset_id
        else:
            state["draft_response"] = (
                "Which appliance needs service? Please share the asset ID "
                "(for example AST-1001)."
            )
            return state

    try:
        elig = client.warranty_eligibility(asset_id)
        state["warranty_status"] = (
            "IN_WARRANTY" if elig["in_warranty"] else "OUT_OF_WARRANTY"
        )
    except Exception as e:
        state["warranty_status"] = None
        state["draft_response"] = f"I couldn't check the warranty for {asset_id}. ({e})"
        return state

    history = state.get("messages", [])[-6:]
    hist_text = "\n".join(m["role"] + ": " + m["content"] for m in history)
    prompt = (
        _SYSTEM
        + "\n\nContext:\n"
        + "- customer_id: " + str(state["customer_id"]) + "\n"
        + "- asset_id: " + asset_id + "\n"
        + "- warranty_status: " + str(state["warranty_status"]) + "\n"
        + "- pending_ticket: " + json.dumps(state.get("pending_ticket")) + "\n"
        + "- conversation:\n" + hist_text + "\n"
        + "- latest user turn: " + user
    )
    resp = heavy_llm().invoke(prompt).content.strip()
    plan = extract_json(resp) or {"action": "ask_confirm"}

    if plan.get("action") == "create_ticket" or (
        state.get("pending_ticket") and plan.get("confirmation") == "yes"
    ):
        pending = state.get("pending_ticket") or {}
        issue = pending.get("issue") or plan.get("issue") or "Customer-reported issue"
        warranty_status = state["warranty_status"]
        try:
            result = client.create_service_request({
                "customer_id": state["customer_id"],
                "asset_id": asset_id,
                "issue_description": issue,
                "warranty_status": warranty_status,
                "idempotency_key": (
                    state["thread_id"] + "-" + asset_id + "-" + issue[:20]
                ),
            })
            state["pending_ticket"] = None
            msg = (
                "I've raised service ticket " + result["ticket_id"]
                + ". A technician will contact you shortly."
            )
            if warranty_status == "OUT_OF_WARRANTY":
                msg += (
                    " Since this is out of warranty, the technician will "
                    "confirm any charges after inspecting the appliance."
                )
            state["draft_response"] = msg
            return state
        except Exception as e:
            state["draft_response"] = f"I couldn't create the ticket right now. ({e})"
            return state

    policy_ctx = _policy_context(user)
    issue = plan.get("issue") or user
    state["pending_ticket"] = {
        "asset_id": asset_id,
        "issue": issue,
        "warranty_status": state["warranty_status"],
    }
    disclosure = ""
    if state["warranty_status"] == "OUT_OF_WARRANTY":
        disclosure = (
            " Note: this appliance is out of warranty, so the technician will "
            "confirm charges after inspection - I can't estimate cost now."
        )
    state["draft_response"] = (
        "I have your request ready for asset " + asset_id + ": \"" + issue + "\". "
        "Shall I create the service ticket?" + disclosure
    )
    state["retrieved_chunks"] = [policy_ctx] if policy_ctx else []
    return state
