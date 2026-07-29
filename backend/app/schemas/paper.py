from datetime import datetime

from pydantic import BaseModel, Field


class PaperOut(BaseModel):
    id: int
    title: str
    filename: str
    created_at: datetime


class AnalyzeRequest(BaseModel):
    paper_id: int


class CompareRequest(BaseModel):
    left_paper_id: int
    right_paper_id: int


class ChatRequest(BaseModel):
    paper_id: int
    question: str = Field(min_length=3, max_length=500)


class AnalysisOutput(BaseModel):
    summary: str
    one_line_summary: str
    problem: str
    motivation: str
    contributions: list[str]
    methodology: str
    terminology: list[dict]
    prerequisites: list[str]
    experiments: str
    results: str
    strengths: list[str]
    limitations: dict
    future_work: dict
    applications: list[str]
    takeaways: list[str]
    difficulty: dict
    roadmap: list[str]
    quiz: list[dict]
    flashcards: list[dict]
