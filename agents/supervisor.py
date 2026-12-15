from .llm import heavy_llm, extract_json


# _SYSTEM = (
#     "You are the routing supervisor for an appliance e-commerce voice assistant.\n"
#     "Classify the user's latest message into exactly ONE of these routes:\n"
#     '- "order"      - order status, tracking, delivery timeline, shipment\n'
#     '- "policy"     - product specs, troubleshooting, warranty policy, returns, refunds, FAQs\n'
#     '- "service"    - book a repair, raise a service ticket, warranty claim\n'
#     '- "escalation" - explicit request for a human / complaint about prior unresolved issue\n\n'
#     'Respond ONLY with JSON: {"route": "<one of the four>", "reason": "<short>"}'
# )


_SYSTEM = (
    "You are the routing supervisor for an appliance e-commerce voice assistant.\n"
    "Classify the user's latest message into exactly ONE of these routes:\n"
    '- "order"      - order status, tracking, delivery timeline, shipment\n'
    '- "policy"     - product specs, troubleshooting, warranty policy, returns, refunds, FAQs, '
    'greetings ("hi", "hello", "hey", "good morning") and general chit-chat\n'
    '- "service"    - book a repair, raise a service ticket, warranty claim, '
    'OR explicit verification request with a phone number\n'
    '- "escalation" - explicit request for a human / complaint about prior unresolved issue\n\n'
    'IMPORTANT: Greetings must route to "policy", NOT "service". '
    'A bare greeting is not a verification request.\n\n'
    'Respond ONLY with JSON: {"route": "<one of the four>", "reason": "<short>"}'
)

# _SYSTEM = (
#     "You are the routing supervisor for an appliance e-commerce voice assistant.\n"
#     "Classify the user's latest message into exactly ONE of these routes:\n"
#     '- "order"      - order status/tracking/shipment for a SPECIFIC order '
#     '(only when the user is already verified, or gives a full order id)\n'
#     '- "policy"     - product specs, troubleshooting, warranty/return/refund policy, '
#     'delivery ETAs, general FAQs, procedure questions, greetings\n'
#     '- "service"    - book a repair, raise a service ticket, warranty claim, '
#     'OR account verification (user provides phone number / customer ID, '
#     'says "verify me", "confirm my identity", "log me in")\n'
#     '- "escalation" - explicit request for a human / complaint\n\n'
#     "CRITICAL RULES:\n"
#     "- If the message includes a phone number or customer ID, ALWAYS route to 'service' "
#     "  — the user is verifying. Do NOT route to 'order' or 'policy' even if the "
#     "  message also mentions 'order', 'warranty', 'ticket', etc.\n"
#     "- Only route to 'order' when the user is ALREADY verified AND asks about a "
#     "  specific order (typically with an ORD-#### id).\n"
#     "- Verification takes priority over everything else.\n\n"
#     'Respond ONLY with JSON: {"route": "<one of the four>", "reason": "<short>"}'
# )

def supervisor_node(state):
    llm = heavy_llm()
    history = state.get("messages", [])[-6:]
    hist_text = "\n".join(m["role"] + ": " + m["content"] for m in history)
    prompt = (
        _SYSTEM
        + "\n\nConversation so far:\n" + hist_text
        + "\n\nUser: " + state["user_input"]
        + "\nJSON:"
    )
    resp = llm.invoke(prompt).content.strip()
    route = extract_json(resp).get("route", "policy")
    if route not in {"order", "policy", "service", "escalation"}:
        route = "policy"
    state["route"] = route
    return state


def route_decision(state):
    return state.get("route", "policy")
