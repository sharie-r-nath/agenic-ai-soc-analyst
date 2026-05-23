from models.llm_provider import get_llm


def _content(response):
    return response.content if hasattr(response, "content") else str(response)


def severity_agent(state):
    llm = get_llm()
    if llm is None:
        state["severity"] = str(state["alert"].get("severity", "Medium"))
        state["severity_reason"] = "Mock mode: used alert severity."
        return state

    prompt = f"""
You are a SOC Severity Assessment Agent.

Alert:
{state['alert']}

Incident Type:
{state['incident_type']}

Why Suspicious:
{state['why_suspicious']}

Relevant Playbook Context:
{state['playbook_context']}

Assign severity as one of: Low, Medium, High, Critical.
Return exactly:
Severity: <Low|Medium|High|Critical>
Severity Reason: <short reason>
"""
    result = _content(llm.invoke(prompt))

    severity = str(state["alert"].get("severity", "Medium"))
    reason = result.strip()
    for line in result.splitlines():
        if line.lower().startswith("severity:"):
            severity = line.split(":", 1)[1].strip()
        elif line.lower().startswith("severity reason:"):
            reason = line.split(":", 1)[1].strip()

    state["severity"] = severity
    state["severity_reason"] = reason
    return state
