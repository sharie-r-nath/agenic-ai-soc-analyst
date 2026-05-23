from langgraph.graph import END, StateGraph

from agents.state import SOCState
from agents.alert_parser_agent import alert_parser_agent
from agents.playbook_rag_agent import playbook_rag_agent
from agents.analysis_agent import analysis_agent
from agents.severity_agent import severity_agent
from agents.recommendation_agent import recommendation_agent
from agents.approval_agent import approval_agent
from agents.mcp_action_agent import mcp_action_agent
from agents.report_agent import report_agent


def route_after_approval(state: SOCState):
    if state.get("approved_actions"):
        return "execute_actions"
    return "generate_report"


def build_soc_graph():
    graph = StateGraph(SOCState)

    graph.add_node("parse_alert", alert_parser_agent)
    graph.add_node("retrieve_playbook", playbook_rag_agent)
    graph.add_node("analyze_incident", analysis_agent)
    graph.add_node("assign_severity", severity_agent)
    graph.add_node("recommend_actions", recommendation_agent)
    graph.add_node("human_approval", approval_agent)
    graph.add_node("execute_actions", mcp_action_agent)
    graph.add_node("generate_report", report_agent)

    graph.set_entry_point("parse_alert")
    graph.add_edge("parse_alert", "retrieve_playbook")
    graph.add_edge("retrieve_playbook", "analyze_incident")
    graph.add_edge("analyze_incident", "assign_severity")
    graph.add_edge("assign_severity", "recommend_actions")
    graph.add_edge("recommend_actions", "human_approval")
    graph.add_conditional_edges(
        "human_approval",
        route_after_approval,
        {
            "execute_actions": "execute_actions",
            "generate_report": "generate_report",
        },
    )
    graph.add_edge("execute_actions", "generate_report")
    graph.add_edge("generate_report", END)

    return graph.compile()
