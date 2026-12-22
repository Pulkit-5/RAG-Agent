import sqlite3
from pathlib import Path
from langgraph.checkpoint.sqlite import SqliteSaver

from langgraph.graph import StateGraph, END

from app.graph.state import AgentState

from app.graph.nodes import (
    classify_intent_node,
    retrieve_node,
    resolve_policy_node,
    generate_answer_node,
    fetch_customer_data_node,
    return_eligibility_node,
    refund_calculation_node
)


def route_by_intent(state):
    intent = state["intent"]

    if intent == "order":
        return "fetch_customer_data"

    if intent in ["policy", "return", "refund", "warranty"]:
        return "retrieve"

    return "generate_answer"


def route_after_resolution(state):
    if state["intent"] in ["return", "refund", "warranty"]:
        return "fetch_customer_data"

    return "generate_answer"


def route_after_customer_data(state):
    if state["intent"] == "return":
        return "return_eligibility"

    if state["intent"] == "refund":
        return "refund_calculation"

    return "generate_answer"


def build_workflow():

    graph = StateGraph(AgentState)

    # Register nodes
    graph.add_node("retrieve", retrieve_node)
    graph.add_node("resolve_policy", resolve_policy_node)
    graph.add_node("generate_answer", generate_answer_node)
    graph.add_node("fetch_customer_data", fetch_customer_data_node)
    graph.add_node("classify_intent", classify_intent_node)
    graph.add_node("return_eligibility", return_eligibility_node)
    graph.add_node("refund_calculation", refund_calculation_node)

    # Execution flow
    graph.set_entry_point("classify_intent")

    graph.add_conditional_edges("classify_intent", route_by_intent)

    graph.add_edge("retrieve", "resolve_policy")

    graph.add_conditional_edges(
        "resolve_policy",
        route_after_resolution
    )

    graph.add_conditional_edges(
        "fetch_customer_data",
        route_after_customer_data
    )

    graph.add_edge("return_eligibility", "generate_answer")
    graph.add_edge("refund_calculation", "generate_answer")
    graph.add_edge("generate_answer", END)

    return graph.compile()


Path("data").mkdir(exist_ok=True)

conn = sqlite3.connect(
    "data/checkpoints.sqlite",
    check_same_thread=False
)

checkpointer = SqliteSaver(conn)
checkpointer.setup()

app = graph.compile(checkpointer=checkpointer)
