def require_verified(state):
    if not state.get("is_verified"):
        return False, ("Before I can access your account, I need to verify you. "
                       "Please share the registered phone number and an order ID.")
    return True, None
