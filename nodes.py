from state import AdvisorState
from utils import get_model_from_gcp
from langgraph.prebuilt import ToolNode
from langchain_core.messages import SystemMessage, HumanMessage, RemoveMessage
from prompts import SYSTEM_PROMPT, SUMMARY_PROMPT
from tools import (
    get_all_products,
    get_product
)


all_tools = [get_product, get_all_products]


def get_model_with_tools(tools):
    llm = get_model_from_gcp()
    return llm.bind_tools(tools=tools)


def assistant(state: AdvisorState):
    llm_with_tools = get_model_with_tools(tools=all_tools)

    summary = state.get("summary", "")

    system_prompt = SYSTEM_PROMPT

    if summary:
        system_prompt += f"\n\nPrevious conversation summary:\n{summary}"

    reply = llm_with_tools.invoke(
        [SystemMessage(content=system_prompt)] + state["messages"]
    )

    return {"messages": [reply]}


def summarize_conversation(state: AdvisorState):
    messages = state["messages"]
    summary = state.get("summary", "")

    cut_index = len(messages) - 6

    while cut_index > 0 and not isinstance(
        messages[cut_index], HumanMessage
    ):
        cut_index -= 1

    if cut_index <= 0:
        return {}

    messages_to_summarize = messages[:cut_index]

    llm = get_model_from_gcp()

    response = llm.invoke(
        [
            SystemMessage(
                content=SUMMARY_PROMPT.format(summary=summary)
            )
        ]
        + messages_to_summarize
        + [
            HumanMessage(
                content="Summarize the conversation above in no more "
                        "than 120 words. Return only the updated summary."
            )
        ]
    )

    return {
        "summary": response.text,
        "messages": [
            RemoveMessage(id=message.id)
            for message in messages_to_summarize
        ]
    }


def route_after_assistant(state: AdvisorState):
    last_message = state["messages"][-1]

    if last_message.tool_calls:
        return "tools"

    if len(state["messages"]) >= 12:
        return "summarize"

    return "__end__"


def get_tool_node() -> ToolNode:
    """This method returns the tool node."""
    return ToolNode(tools=all_tools)


def capture_customer_info(state: AdvisorState):
    # todo: need to add right logic over here
    return state