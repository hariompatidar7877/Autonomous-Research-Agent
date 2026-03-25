from langgraph.graph import StateGraph, END

from agents.researcher import ResearcherAgent
from agents.reviewer import ReviewerAgent
from agents.supervisor import SupervisorAgent

from graph.state import GraphState
from memory.checkpointer import get_checkpointer
from feedback_loop.refinement_cycle import refinement_cycle


researcher = ResearcherAgent()
reviewer = ReviewerAgent()
supervisor = SupervisorAgent()


def researcher_node(state):

    return researcher.run(state)


def reviewer_node(state):

    return reviewer.run(state)


def supervisor_node(state):

    decision = supervisor.route(state)

    return {"next_step": decision}


def build_workflow():

    builder = StateGraph(GraphState)

    builder.add_node("researcher", researcher_node)
    builder.add_node("reviewer", reviewer_node)
    builder.add_node("supervisor", supervisor_node)

    builder.set_entry_point("researcher")

    builder.add_edge("researcher", "reviewer")

    builder.add_conditional_edges(
        "reviewer",
        refinement_cycle,
        {
            "researcher": "researcher",
            "final": END
        }
    )

    memory = get_checkpointer()

    graph = builder.compile(checkpointer=memory)

    return graph