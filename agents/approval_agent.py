def approval_agent(state):
    # Streamlit/UI should populate approved_actions before execution.
    # If not approved, this stays empty and execution is skipped.
    return {
        "approved_actions": state.get("approved_actions", [])
    }