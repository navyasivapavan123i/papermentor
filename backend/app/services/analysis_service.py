from __future__ import annotations


def _safe_text(value: str) -> str:
    return value.strip() if value and value.strip() else "Not specified in the paper."


def build_analysis(sections: dict[str, str], context: str) -> dict:
    abstract = sections.get("abstract", "")
    intro = sections.get("introduction", "")
    methodology = sections.get("methodology", "")
    experiments = sections.get("experiments", "")
    results = sections.get("results", "")
    conclusion = sections.get("conclusion", "")

    return {
        "summary": _safe_text((abstract or intro)[:800]),
        "one_line_summary": _safe_text((abstract or intro).split(".")[0]),
        "problem": _safe_text(intro[:400]),
        "motivation": _safe_text(intro[400:800] if len(intro) > 400 else intro),
        "contributions": [
            _safe_text((conclusion or results).split(".")[0]),
        ],
        "methodology": _safe_text(methodology[:800]),
        "terminology": [
            {
                "term": "Key term extraction",
                "definition": "Not specified in the paper.",
                "simple_explanation": "Not specified in the paper.",
                "analogy": "Not specified in the paper.",
                "difficulty": "medium",
            }
        ],
        "prerequisites": ["Linear Algebra", "Probability", "Machine Learning"],
        "experiments": _safe_text(experiments[:800]),
        "results": _safe_text(results[:800]),
        "strengths": ["Focused scope", "Structured methodology"],
        "limitations": {
            "author_stated": _safe_text("Not specified in the paper."),
            "ai_inferred": "Generalization may depend on dataset diversity.",
        },
        "future_work": {
            "authors": _safe_text("Not specified in the paper."),
            "ai_suggestions": "Expand evaluation datasets and ablations.",
        },
        "applications": ["Education", "Research acceleration"],
        "takeaways": [
            _safe_text((conclusion or results or abstract)[:220]),
        ],
        "explain_like_15": _safe_text((abstract or intro)[:350]),
        "graduate_level": _safe_text(context[:700]),
        "difficulty": "intermediate",
        "roadmap": [
            "Python",
            "Math",
            "Linear Algebra",
            "Calculus",
            "Probability",
            "Machine Learning",
            "Deep Learning",
            "Paper",
        ],
        "quiz": [
            {
                "type": "mcq",
                "question": "What is the central goal of this paper?",
                "options": ["A", "B", "C", "D"],
                "answer": "Not specified in the paper.",
            }
        ],
        "flashcards": [
            {
                "question": "What problem does the paper solve?",
                "answer": _safe_text(intro[:240]),
                "difficulty": "medium",
            }
        ],
    }
