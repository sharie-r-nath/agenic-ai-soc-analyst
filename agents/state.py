from typing import Any, Dict, List, TypedDict


class SOCState(TypedDict, total=False):
    alert_id: str
    alert: Dict[str, Any]
    event_type: str
    playbook_context: str
    incident_type: str
    severity: str
    severity_reason: str
    why_suspicious: str
    recommendations: List[str]
    suggested_actions: List[Dict[str, Any]]
    approved_actions: List[Dict[str, Any]]
    action_results: List[Dict[str, Any]]
    final_report: str
