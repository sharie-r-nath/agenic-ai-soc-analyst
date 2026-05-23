import streamlit as st

from data_processor import load_data, get_basic_metrics
from graph.soc_graph import build_soc_graph
from agents.mcp_action_agent import mcp_action_agent
from agents.report_agent import report_agent


st.set_page_config(page_title="Agentic AI SOC Copilot", layout="wide")
st.title("Agentic AI SOC Copilot")

@st.cache_data
def load_alerts():
    return load_data("data/soc_alerts.xlsx")


df = load_alerts()

st.subheader("Raw SOC Alerts")
st.dataframe(df)

total_alerts, critical_alerts, high_alerts = get_basic_metrics(df)
col1, col2, col3 = st.columns(3)
col1.metric("Total Alerts", total_alerts)
col2.metric("Critical Alerts", critical_alerts)
col3.metric("High Alerts", high_alerts)

st.subheader("Agentic SOC Workflow")

if st.button("Reset SOC Session"):
    st.session_state.clear()
    st.rerun()

df["display_label"] = (
    df["alert_id"].astype(str)
    + " | "
    + df["event_type"].astype(str)
    + " | "
    + df["host"].astype(str)
    + " | "
    + df["severity"].astype(str)
)

selected_label = st.selectbox("Select alert from raw alerts", df["display_label"])
selected_alert = df[df["display_label"] == selected_label].iloc[0].to_dict()

if "soc_state" not in st.session_state:
    st.session_state.soc_state = None

if st.button("Run Agentic Analysis"):
    st.session_state.soc_state = None
    graph = build_soc_graph()

    initial_state = {
        "alert_id": str(selected_alert.get("alert_id", "UNKNOWN")),
        "alert": selected_alert,
        "approved_actions": [],
        "action_results": [],
    }
    with st.status("Running SOC agents...", expanded=True) as status:
        result = graph.invoke(initial_state)
        st.session_state.soc_state = result
        status.update(label="Analysis complete. Human approval required before action execution.", state="complete")

if st.session_state.soc_state:
    state = st.session_state.soc_state

    st.subheader("Generated SOC Incident Report")
    st.markdown(state.get("final_report", ""))

    st.subheader("Human-in-the-loop Approval")

    suggested = state.get("suggested_actions", [])
    approved = []

    for i, action in enumerate(suggested):
        action_text = action.get("action_text", str(action))
        if st.checkbox(f"Approve action {i + 1}: {action_text}", key=f"approve_{i}"):
            approved.append(action)


    if st.button("Deliver Approved Actions"):
        state["approved_actions"] = approved

        action_update = mcp_action_agent(state)
        state.update(action_update)

        report_update = report_agent(state)
        state.update(report_update)


        st.session_state.soc_state = state

        st.success("Approved actions delivered.")
        st.markdown(state.get("final_report", ""))
