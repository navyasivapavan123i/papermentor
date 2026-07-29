from __future__ import annotations

import json
from pathlib import Path

from sqlalchemy.orm import Session

from app.models.entities import Chunk, Paper
from app.parsers.pdf_parser import parse_paper
from app.rag.chunker import split_document
from app.rag.retriever import retrieve_context, store_embeddings
from app.services.analysis_service import build_analysis


class PaperExplainerAgent:
    def __init__(self, db: Session):
        self.db = db

    def extract_pdf(self, file_path: Path):
        return parse_paper(file_path)

    def split_document(self, sections: dict, paper_meta: dict):
        return split_document(sections, paper_meta)

    def generate_embeddings(self, paper_id: int, chunk_rows: list[Chunk]):
        store_embeddings(self.db, paper_id, chunk_rows)

    def retrieve_context(self, paper_id: int, query: str):
        return retrieve_context(self.db, paper_id, query)

    def summarize(self, sections: dict, context: str):
        return build_analysis(sections, context)

    def analyze_paper(self, paper_id: int) -> dict:
        paper = self.db.query(Paper).filter(Paper.id == paper_id).first()
        if not paper:
            raise ValueError("Paper not found")

        sections = json.loads(paper.analysis_json).get("sections") if paper.analysis_json else None
        if not sections:
            sections = {"full_text": paper.content}

        chunks = self.split_document(
            sections,
            {"paper_title": paper.title, "author": paper.authors, "year": paper.year},
        )

        self.db.query(Chunk).filter(Chunk.paper_id == paper_id).delete()
        chunk_rows: list[Chunk] = []
        for item in chunks:
            row = Chunk(
                paper_id=paper_id,
                chunk_id=item.chunk_id,
                heading=item.metadata["heading"],
                section=item.metadata["section"],
                page=item.metadata["page"],
                text=item.text,
                metadata_json=json.dumps(item.metadata),
            )
            self.db.add(row)
            chunk_rows.append(row)
        self.db.commit()

        self.generate_embeddings(paper_id, chunk_rows)
        context_rows = self.retrieve_context(paper_id, "summary key findings methodology")
        context = "\n\n".join(item["text"] for item in context_rows)
        report = self.summarize(sections, context)

        paper.analysis_json = json.dumps({"sections": sections, "report": report})
        self.db.add(paper)
        self.db.commit()
        return report

    def answer_questions(self, paper_id: int, question: str) -> dict:
        context_rows = self.retrieve_context(paper_id, question)
        if not context_rows:
            return {"answer": "Not specified in the paper.", "context": []}
        snippets = [item["text"] for item in context_rows]
        answer = snippets[0][:500] if snippets[0].strip() else "Not specified in the paper."
        return {"answer": answer, "context": context_rows}

    def compare_papers(self, left: Paper, right: Paper) -> dict:
        return {
            "left_title": left.title,
            "right_title": right.title,
            "similarity_summary": "Both papers should be compared based on retrieved context.",
            "left_focus": left.content[:280] or "Not specified in the paper.",
            "right_focus": right.content[:280] or "Not specified in the paper.",
        }
