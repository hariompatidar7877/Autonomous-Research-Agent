from typing import TypedDict, List


class GraphState(TypedDict):

    query: str
    research_notes: List[str]
    draft_answer: str
    review_feedback: str
    final_answer: str