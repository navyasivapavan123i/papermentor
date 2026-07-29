import json
import os
from pathlib import Path
from uuid import uuid4

from fastapi import HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.paper_explainer_agent import PaperExplainerAgent
from app.config.settings import get_settings
from app.models.models import Chat, Chunk, Paper, Session
from app.parsers.pdf_parser import PDFParser
from app.rag.chunker import IntelligentChunker
from app.rag.vector_store import VectorStoreService

settings = get_settings()


class PaperService:
    def __init__(self) -> None:
        self.parser = PDFParser()
        self.chunker = IntelligentChunker()
        self.vector_store = VectorStoreService()
        self.agent = PaperExplainerAgent(self.vector_store)
        self.upload_dir = Path("uploads")
        self.upload_dir.mkdir(exist_ok=True)

    async def upload(self, file: UploadFile, user_id: int, db: AsyncSession) -> Paper:
        suffix = Path(file.filename or "").suffix.lower()
        if suffix not in settings.allowed_file_extensions:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Only PDF files are supported")

        data = await file.read()
        max_size = settings.max_upload_size_mb * 1024 * 1024
        if len(data) > max_size:
            raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail="File too large")

        safe_name = f"{uuid4().hex}.pdf"
        file_path = self.upload_dir / safe_name
        file_path.write_bytes(data)

        parsed = self.parser.extract(str(file_path))
        chunks = self.chunker.chunk_with_section(parsed.sections or {"Full Paper": parsed.text}, parsed.metadata)

        paper = Paper(
            user_id=user_id,
            title=parsed.metadata.get("title", "Untitled"),
            filename=safe_name,
            abstract=parsed.sections.get("Abstract") if parsed.sections else None,
        )
        db.add(paper)
        await db.flush()

        for c in chunks:
            db.add(
                Chunk(
                    paper_id=paper.id,
                    chunk_id=c["chunk_id"],
                    page=c["page"],
                    heading=c["heading"],
                    section=c["section"],
                    content=c["content"],
                    author=c["author"],
                    year=c["year"],
                )
            )

        await db.commit()
        await db.refresh(paper)
        self.vector_store.upsert(paper.id, chunks)
        return paper

    async def analyze(self, paper_id: int, db: AsyncSession) -> dict:
        paper = await self._paper_or_404(paper_id, db)
        analysis = self.agent.summarize(paper_id)
        session = Session(paper_id=paper_id, summary_json=json.dumps(analysis))
        db.add(session)
        await db.commit()
        return analysis

    async def chat(self, paper_id: int, question: str, db: AsyncSession) -> str:
        _ = await self._paper_or_404(paper_id, db)
        answer = self.agent.answer_questions(paper_id, question)
        session = await self._latest_session(paper_id, db)
        if session:
            db.add(Chat(session_id=session.id, role="user", content=question))
            db.add(Chat(session_id=session.id, role="assistant", content=answer))
            await db.commit()
        return answer

    async def history(self, user_id: int, db: AsyncSession) -> list[Paper]:
        result = await db.execute(select(Paper).where(Paper.user_id == user_id).order_by(Paper.created_at.desc()))
        return list(result.scalars().all())

    async def get_paper(self, paper_id: int, db: AsyncSession) -> Paper:
        return await self._paper_or_404(paper_id, db)

    async def delete_paper(self, paper_id: int, db: AsyncSession) -> None:
        paper = await self._paper_or_404(paper_id, db)
        await db.delete(paper)
        await db.commit()
        file_path = self.upload_dir / paper.filename
        if file_path.exists():
            os.remove(file_path)

    async def compare(self, left_paper_id: int, right_paper_id: int, db: AsyncSession) -> str:
        left = await self._paper_or_404(left_paper_id, db)
        right = await self._paper_or_404(right_paper_id, db)

        left_ctx = self._collect_paper_context(left.id, db)
        right_ctx = self._collect_paper_context(right.id, db)
        return self.agent.compare_papers(await left_ctx, await right_ctx)

    async def _paper_or_404(self, paper_id: int, db: AsyncSession) -> Paper:
        result = await db.execute(select(Paper).where(Paper.id == paper_id))
        paper = result.scalar_one_or_none()
        if not paper:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Paper not found")
        return paper

    async def _latest_session(self, paper_id: int, db: AsyncSession) -> Session | None:
        result = await db.execute(select(Session).where(Session.paper_id == paper_id).order_by(Session.created_at.desc()))
        return result.scalars().first()

    async def _collect_paper_context(self, paper_id: int, db: AsyncSession) -> str:
        result = await db.execute(select(Chunk).where(Chunk.paper_id == paper_id))
        chunks = result.scalars().all()
        return "\n".join(c.content for c in chunks[:30])
