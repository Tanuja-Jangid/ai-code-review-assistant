from pydantic import BaseModel, Field
from typing import List


class ResearchRequest(BaseModel):
    question: str = Field(..., min_length=5, description="Research question from user")


class ResearchResponse(BaseModel):
    question: str
    plan: List[str]
    findings: List[str]
    summary: str
    action_points: List[str]
    confidence_score: float
