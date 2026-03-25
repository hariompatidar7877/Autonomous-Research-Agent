from pydantic import BaseModel
from typing import List


class ResearchState(BaseModel):
    query: str
    research_notes: List[str] = []
    draft_answer: str = ""
    review_feedback: str = ""
    final_answer: str = ""