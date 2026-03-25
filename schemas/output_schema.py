from pydantic import BaseModel
from typing import List


class FinalResearchOutput(BaseModel):

    topic: str
    key_points: List[str]
    summary: str
    references: List[str]