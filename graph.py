from langgraph.graph import StateGraph, START, END
from state import AdvisorState
from nodes import (
    assistant,
    get_tool_node,
    summarize_conversation,
    route_after_assistant
)


def create_graph():
    graph = StateGraph(AdvisorState)

    graph.add_node("assistant", assistant)
    graph.add_node("tools", get_tool_node())
    graph.add_node("summarize", summarize_conversation)

    graph.add_edge(START, "assistant")

    graph.add_conditional_edges(
        "assistant",
        route_after_assistant,
        {
            "tools": "tools",
            "summarize": "summarize",
            "__end__": END
        }
    )

    graph.add_edge("tools", "assistant")
    graph.add_edge("summarize", END)

    return graph