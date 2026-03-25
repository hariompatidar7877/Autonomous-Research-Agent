from langgraph.graph import StateGraph, END

from agents.researcher import ResearcherAgent
from agents.reviewer import ReviewerAgent
from graph.state import GraphState
from memory.checkpointer import get_checkpointer


researcher = ResearcherAgent()
reviewer = ReviewerAgent()


def researcher_node(state):

    return researcher.run(state)


def reviewer_node(state):

    return reviewer.run(state)


def build_graph():

    builder = StateGraph(GraphState)

    builder.add_node("researcher", researcher_node)
    builder.add_node("reviewer", reviewer_node)

    builder.set_entry_point("researcher")

    builder.add_edge("researcher", "reviewer")

    builder.add_edge("reviewer", END)

    memory = get_checkpointer()

    graph = builder.compile(checkpointer=memory)

    return graph