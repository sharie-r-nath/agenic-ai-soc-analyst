from models.llm_provider import get_llm


def _content(response):
    return response.content if hasattr(response, "content") else str(response)


def analysis_agent(state):
    llm = get_llm()
    if llm is None:
        state["incident_type"] = "Mock Incident"
        state["why_suspicious"] = "Mock mode: LLM provider is not connected."
        return state

    prompt = f"""
You are an AI SOC Incident Analysis Agent.

Analyze the selected SOC alert using only the alert and SOC playbook context.

Alert:
{state['alert']}

Event Type:
{state['event_type']}

Relevant SOC Playbook Context:
{state['playbook_context']}

Return exactly this format:
Incident Type: <one most relevant incident type>
Why Suspicious: <concise explanation>
"""
    result = _content(llm.invoke(prompt))

    incident_type = "Unknown"
    why = result.strip()
    for line in result.splitlines():
        if line.lower().startswith("incident type:"):
            incident_type = line.split(":", 1)[1].strip()
        elif line.lower().startswith("why suspicious:"):
            why = line.split(":", 1)[1].strip()

    state["incident_type"] = incident_type
    state["why_suspicious"] = why
    return state
