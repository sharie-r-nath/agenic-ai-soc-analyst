from models.llm_provider import get_llm


def _content(response):
    return response.content if hasattr(response, "content") else str(response)


def recommendation_agent(state):
    llm = get_llm()
    if llm is None:
        state["recommendations"] = ["Review alert details", "Validate affected entity", "Escalate if confirmed"]
        state["suggested_actions"] = [{"action": "create_ticket", "target": state.get("alert_id", "UNKNOWN"), "requires_approval": True}]
        return state

    prompt = f"""
You are a SOC Recommendation Agent.

Alert:
{state['alert']}

Incident Type: {state['incident_type']}
Severity: {state['severity']}
Reason: {state['severity_reason']}
Playbook Context:
{state['playbook_context']}

Return concise output in this exact format:
Recommendations:
- <recommendation 1>
- <recommendation 2>

Suggested Actions:
- action=<create_ticket|block_ip|disable_user|isolate_host|monitor>; target=<target>; reason=<reason>
"""
    result = _content(llm.invoke(prompt))

    recommendations = []
    suggested_actions = []
    section = None
    for line in result.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.lower().startswith("recommendations"):
            section = "recommendations"
            continue
        if stripped.lower().startswith("suggested actions"):
            section = "actions"
            continue
        if stripped.startswith("-") and section == "recommendations":
            recommendations.append(stripped[1:].strip())
        elif stripped.startswith("-") and section == "actions":
            suggested_actions.append({"action_text": stripped[1:].strip(), "requires_approval": True})

    state["recommendations"] = recommendations or [result.strip()]
    state["suggested_actions"] = suggested_actions or [{"action_text": "create_ticket", "requires_approval": True}]
    return state
