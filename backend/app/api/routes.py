from __future__ import annotations

import json
from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, Request, UploadFile
from sqlalchemy.orm import Session

from app.agents.paper_explainer_agent import PaperExplainerAgent
from app.config.settings import settings
from app.db.database import get_db
from app.models.entities import Chat, Paper, Session as ChatSession
from app.parsers.pdf_parser import parse_paper
from app.schemas.paper import AnalyzeRequest, ChatRequest, CompareRequest
from app.utils.security import ensure_dir, sanitize_filename, validate_pdf_filename, validate_upload_size
from app.middleware.rate_limit import InMemoryRateLimiter

router = APIRouter()
rate_limiter = InMemoryRateLimiter()
UPLOAD_DIR = Path("uploads")
ensure_dir(str(UPLOAD_DIR))


@router.post("/upload")
async def upload_paper(request: Request, file: UploadFile = File(...), db: Session = Depends(get_db)):
    rate_limiter.check(request)
    if not validate_pdf_filename(file.filename or ""):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    contents = await file.read()
    if not validate_upload_size(len(contents), settings.max_upload_size_mb):
        raise HTTPException(status_code=413, detail="File too large")

    safe_name = sanitize_filename(file.filename or "paper.pdf")
    output = UPLOAD_DIR / safe_name
    output.write_bytes(contents)

    parsed = parse_paper(output)
    paper = Paper(
        title=parsed.title,
        authors=parsed.authors,
        year=parsed.year,
        filename=safe_name,
        content=parsed.full_text,
        analysis_json=json.dumps({"sections": parsed.sections}),
    )
    db.add(paper)
    db.commit()
    db.refresh(paper)
    return {"paper_id": paper.id, "title": paper.title}


@router.post("/analyze")
def analyze(payload: AnalyzeRequest, request: Request, db: Session = Depends(get_db)):
    rate_limiter.check(request)
    agent = PaperExplainerAgent(db)
    try:
        report = agent.analyze_paper(payload.paper_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return {"paper_id": payload.paper_id, "analysis": report}


@router.post("/chat")
def chat(payload: ChatRequest, request: Request, db: Session = Depends(get_db)):
    rate_limiter.check(request)
    if not db.query(Paper).filter(Paper.id == payload.paper_id).first():
        raise HTTPException(status_code=404, detail="Paper not found")

    session_id = payload.session_id
    if session_id is None:
        chat_session = ChatSession(paper_id=payload.paper_id)
        db.add(chat_session)
        db.commit()
        db.refresh(chat_session)
        session_id = chat_session.id

    db.add(Chat(session_id=session_id, role="user", content=payload.message))

    agent = PaperExplainerAgent(db)
    result = agent.answer_questions(payload.paper_id, payload.message)

    db.add(Chat(session_id=session_id, role="assistant", content=result["answer"]))
    db.commit()
    return {"session_id": session_id, **result}


@router.get("/history")
def history(request: Request, db: Session = Depends(get_db)):
    rate_limiter.check(request)
    papers = db.query(Paper).order_by(Paper.id.desc()).all()
    return [
        {"id": paper.id, "title": paper.title, "authors": paper.authors, "year": paper.year}
        for paper in papers
    ]


@router.get("/paper/{paper_id}")
def get_paper(paper_id: int, request: Request, db: Session = Depends(get_db)):
    rate_limiter.check(request)
    paper = db.query(Paper).filter(Paper.id == paper_id).first()
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")
    analysis = json.loads(paper.analysis_json).get("report") if paper.analysis_json else None
    return {
        "id": paper.id,
        "title": paper.title,
        "authors": paper.authors,
        "year": paper.year,
        "analysis": analysis,
    }


@router.delete("/paper/{paper_id}")
def delete_paper(paper_id: int, request: Request, db: Session = Depends(get_db)):
    rate_limiter.check(request)
    paper = db.query(Paper).filter(Paper.id == paper_id).first()
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")
    db.delete(paper)
    db.commit()
    return {"status": "deleted", "paper_id": paper_id}


@router.post("/compare")
def compare(payload: CompareRequest, request: Request, db: Session = Depends(get_db)):
    rate_limiter.check(request)
    left = db.query(Paper).filter(Paper.id == payload.left_paper_id).first()
    right = db.query(Paper).filter(Paper.id == payload.right_paper_id).first()
    if not left or not right:
        raise HTTPException(status_code=404, detail="Paper not found")
    agent = PaperExplainerAgent(db)
    return agent.compare_papers(left, right)
