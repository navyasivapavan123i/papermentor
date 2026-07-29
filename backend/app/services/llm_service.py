import json

from openai import OpenAI
from tenacity import retry, stop_after_attempt, wait_exponential

from app.config.settings import get_settings

settings = get_settings()


class LLMService:
    def __init__(self) -> None:
        self.client = OpenAI(api_key=settings.openai_api_key) if settings.openai_api_key else None

    @retry(wait=wait_exponential(multiplier=1, min=1, max=8), stop=stop_after_attempt(3))
    def ask(self, system_prompt: str, user_prompt: str, json_mode: bool = False) -> str:
        if self.client is None:
            return self._fallback_response(json_mode)

        response = self.client.responses.create(
            model=settings.openai_model,
            input=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            text={"format": {"type": "json_object"}} if json_mode else None,
        )
        return response.output_text

    def _fallback_response(self, json_mode: bool) -> str:
        if not json_mode:
            return "Not specified in the paper."
        fallback = {
            "summary": "Not specified in the paper.",
            "one_line_summary": "Not specified in the paper.",
            "problem": "Not specified in the paper.",
            "motivation": "Not specified in the paper.",
            "contributions": ["Not specified in the paper."],
            "methodology": "Not specified in the paper.",
            "terminology": [],
            "prerequisites": [],
            "experiments": "Not specified in the paper.",
            "results": "Not specified in the paper.",
            "strengths": [],
            "limitations": {"author_stated": [], "ai_inferred": []},
            "future_work": {"author_stated": [], "ai_suggested": []},
            "applications": [],
            "takeaways": [],
            "difficulty": {"score": 0, "level": "unknown", "estimated_reading_time_minutes": 0},
            "roadmap": [],
            "quiz": [],
            "flashcards": [],
        }
        return json.dumps(fallback)
