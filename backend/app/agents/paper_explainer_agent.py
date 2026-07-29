import json

from app.prompts.paper_explainer_prompt import SYSTEM_PROMPT
from app.services.llm_service import LLMService


class PaperExplainerAgent:
    def __init__(self, vector_store) -> None:
        self.vector_store = vector_store
        self.llm = LLMService()

    def summarize(self, paper_id: int) -> dict:
        context = self._retrieve_context(paper_id, "full paper analysis")
        prompt = (
            "Using only this context, generate JSON with: summary, one_line_summary, problem, motivation, "
            "contributions, methodology, terminology, prerequisites, experiments, results, strengths, "
            "limitations (author_stated, ai_inferred), future_work (author_stated, ai_suggested), "
            "applications, takeaways, difficulty (score, level, estimated_reading_time_minutes), roadmap, "
            "quiz, flashcards. Context:
" + context
        )
        return json.loads(self.llm.ask(SYSTEM_PROMPT, prompt, json_mode=True))

    def explain_terminology(self, paper_id: int, term: str) -> str:
        context = self._retrieve_context(paper_id, term)
        return self.llm.ask(SYSTEM_PROMPT, f"Explain term '{term}' with definition, simple explanation, analogy, and difficulty using context:
{context}")

    def generate_quiz(self, paper_id: int) -> list[dict]:
        context = self._retrieve_context(paper_id, "quiz")
        raw = self.llm.ask(SYSTEM_PROMPT, f"Generate JSON array of MCQ, true_false, short_answer, coding questions if applicable using context:
{context}", json_mode=True)
        data = json.loads(raw)
        return data if isinstance(data, list) else data.get("quiz", [])

    def generate_flashcards(self, paper_id: int) -> list[dict]:
        context = self._retrieve_context(paper_id, "flashcards")
        raw = self.llm.ask(SYSTEM_PROMPT, f"Generate JSON array of flashcards with question, answer, difficulty from context:
{context}", json_mode=True)
        data = json.loads(raw)
        return data if isinstance(data, list) else data.get("flashcards", [])

    def answer_questions(self, paper_id: int, question: str) -> str:
        context = self._retrieve_context(paper_id, question)
        return self.llm.ask(SYSTEM_PROMPT, f"Answer only from retrieved context. Question: {question}
Context:
{context}")

    def compare_papers(self, left_context: str, right_context: str) -> str:
        prompt = (
            "Compare two papers with sections: problem, methodology, results, strengths, limitations, applicability. "
            "If missing info return Not specified in the paper.
"
            f"Paper A:
{left_context}
Paper B:
{right_context}"
        )
        return self.llm.ask(SYSTEM_PROMPT, prompt)

    def _retrieve_context(self, paper_id: int, query: str) -> str:
        chunks = self.vector_store.retrieve(paper_id, query)
        if not chunks:
            return "Not specified in the paper."
        return "

".join([f"[{c['metadata'].get('section','Unknown')}] {c['content']}" for c in chunks])
