from graph.builder import build_graph


def test_graph_execution():

    graph = build_graph()

    result = graph.invoke({
        "query": "Autonomous AI agents",
        "research_notes": [],
        "draft_answer": "",
        "review_feedback": "",
        "final_answer": ""
    })

    assert "final_answer" in result