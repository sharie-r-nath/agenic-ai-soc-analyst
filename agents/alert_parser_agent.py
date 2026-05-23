def alert_parser_agent(state):
    alert = state["alert"]

    return {
        "alert_id": str(alert.get("alert_id", state.get("alert_id", "UNKNOWN"))),
        "event_type": str(alert.get("event_type", "unknown")),
    }