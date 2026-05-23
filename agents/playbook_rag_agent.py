from rag.playbook_retriever import retrieve_relevant_soc_actions


def playbook_rag_agent(state):
    return {
        "playbook_context": retrieve_relevant_soc_actions(
            state["alert"],
            top_k=3
        )
    }