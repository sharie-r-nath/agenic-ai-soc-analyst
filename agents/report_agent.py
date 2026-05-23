from pathlib import Path

OUTPUT_DIR = Path("outputs/reports")


def report_agent(state):
    recommendations = "\n".join(f"- {item}" for item in state.get("recommendations", []))
    suggested_actions = "\n".join(f"- {item}" for item in state.get("suggested_actions", []))
    approved_actions = "\n".join(f"- {item}" for item in state.get("approved_actions", [])) or "None approved yet"
    action_results = "\n".join(f"- {item}" for item in state.get("action_results", [])) or "No action executed"

    report = f"""
# SOC Incident Report

Alert ID: {state.get('alert_id', 'UNKNOWN')}
Event Type: {state.get('event_type', 'unknown')}

## Incident Type
{state.get('incident_type', 'Unknown')}

## Severity
{state.get('severity', 'Unknown')}

## Why
{state.get('why_suspicious', '')}

## Severity Reason
{state.get('severity_reason', '')}

## Recommendations
{recommendations}

## Suggested Actions - Human Approval Required
{suggested_actions}

## Approved Actions
{approved_actions}

## Action Results
{action_results}
""".strip()

    state["final_report"] = report
    return state
