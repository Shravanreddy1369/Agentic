from langgraph.graph import StateGraph, END
from agents.agent_a import agent_a
from agents.agent_b import agent_b
from agents.agent_c import agent_c


def build_graph():
    graph = StateGraph(dict)

    # Add nodes
    graph.add_node("agent_a", agent_a)
    graph.add_node("agent_b", agent_b)
    graph.add_node("agent_c", agent_c)

    # Starting node
    graph.set_entry_point("agent_a")

    # Flow sequence
    graph.add_edge("agent_a", "agent_b")
    graph.add_edge("agent_b", "agent_c")

    # Decision after agent_c
    def decide(state):
        status = state.get("validation_report", {}).get("status", "").lower()

        # If validation passed → stop workflow
        if status == "pass":
            return END

        # If retries reached max → stop workflow
        if state.get("retry_count", 0) >= 5:
            return END

        # Retry agent_b
        state["retry_count"] = state.get("retry_count", 0) + 1
        return "agent_b"

    # Conditional flow from agent_c
    graph.add_conditional_edges("agent_c", decide)

    return graph.compile()
