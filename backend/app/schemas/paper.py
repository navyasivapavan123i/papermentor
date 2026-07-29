from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    paper_id: int


class ChatRequest(BaseModel):
    paper_id: int
    session_id: int | None = None
    message: str = Field(min_length=1, max_length=4000)


class CompareRequest(BaseModel):
    left_paper_id: int
    right_paper_id: int


class AnalysisReport(BaseModel):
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
    explain_like_15: str
    graduate_level: str
    difficulty: str
    roadmap: list[str]
    quiz: list[dict]
    flashcards: list[dict]
