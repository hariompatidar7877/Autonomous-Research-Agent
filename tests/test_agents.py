from agents.researcher import ResearcherAgent


def test_researcher():

    agent = ResearcherAgent()

    state = {
        "query": "LangGraph architecture",
        "research_notes": [],
        "draft_answer": "",
        "review_feedback": "",
        "final_answer": ""
    }

    result = agent.run(state)

    assert "draft_answer" in result