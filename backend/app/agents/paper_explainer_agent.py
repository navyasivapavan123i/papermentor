import json
from typing import Any

from app.prompts.paper_explainer_prompt import SYSTEM_PROMPT
from app.services.llm_service import LLMService


class PaperExplainerAgent:
    def __init__(self, vector_store: Any) -> None:
        self.vector_store = vector_store
        self.llm = LLMService()

    def summarize(self, paper_id: int) -> dict[str, Any]:
        context = self._retrieve_context(paper_id, "full paper analysis")
        prompt = (
            "Using only this context, generate JSON with: summary, one_line_summary, problem, motivation, "
            "contributions, methodology, terminology, prerequisites, experiments, results, strengths, "
            "limitations (author_stated, ai_inferred), future_work (author_stated, ai_suggested), "
            "applications, takeaways, difficulty (score, level, estimated_reading_time_minutes), roadmap, "
            "quiz, flashcards. Context:\n"
            + context
        )
        return json.loads(self.llm.ask(SYSTEM_PROMPT, prompt, json_mode=True))

    def explain_terminology(self, paper_id: int, term: str) -> str:
        context = self._retrieve_context(paper_id, term)
        prompt = (
            f"Explain term '{term}' with definition, simple explanation, analogy, and difficulty using context:\n"
            f"{context}"
        )
        return self.llm.ask(SYSTEM_PROMPT, prompt)

    def generate_quiz(self, paper_id: int) -> list[dict[str, Any]]:
        context = self._retrieve_context(paper_id, "quiz")
        raw = self.llm.ask(
            SYSTEM_PROMPT,
            "Generate JSON array of MCQ, true_false, short_answer, coding questions if applicable using context:\n"
            + context,
            json_mode=True,
        )
        data = json.loads(raw)
        return data if isinstance(data, list) else data.get("quiz", [])

    def generate_flashcards(self, paper_id: int) -> list[dict[str, Any]]:
        context = self._retrieve_context(paper_id, "flashcards")
        raw = self.llm.ask(
            SYSTEM_PROMPT,
            "Generate JSON array of flashcards with question, answer, difficulty from context:\n" + context,
            json_mode=True,
        )
        data = json.loads(raw)
        return data if isinstance(data, list) else data.get("flashcards", [])

    def answer_questions(self, paper_id: int, question: str) -> str:
        context = self._retrieve_context(paper_id, question)
        prompt = f"Answer only from retrieved context. Question: {question}\nContext:\n{context}"
        return self.llm.ask(SYSTEM_PROMPT, prompt)

    def compare_papers(self, left_context: str, right_context: str) -> str:
        prompt = (
            "Compare two papers with sections: problem, methodology, results, strengths, limitations, applicability. "
            "If missing info return Not specified in the paper.\n"
            f"Paper A:\n{left_context}\nPaper B:\n{right_context}"
        )
        return self.llm.ask(SYSTEM_PROMPT, prompt)

    def _retrieve_context(self, paper_id: int, query: str) -> str:
        chunks = self.vector_store.retrieve(paper_id, query)
        if not chunks:
            return "Not specified in the paper."
        return "\n\n".join([f"[{c['metadata'].get('section', 'Unknown')}] {c['content']}" for c in chunks])
