from fastapi.testclient import TestClient

from app.main import app
from app.db.database import Base, engine
from app.models.entities import Paper
from app.db.database import SessionLocal


client = TestClient(app)


def setup_module():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def test_history_and_paper_lifecycle():
    db = SessionLocal()
    paper = Paper(title="Test Paper", authors="A", year="2024", filename="a.pdf", content="Introduction\nThis is a test")
    db.add(paper)
    db.commit()
    db.refresh(paper)
    paper_id = paper.id
    db.close()

    history = client.get("/history")
    assert history.status_code == 200
    assert any(item["id"] == paper_id for item in history.json())

    analyze = client.post("/analyze", json={"paper_id": paper_id})
    assert analyze.status_code == 200
    assert "analysis" in analyze.json()

    chat = client.post("/chat", json={"paper_id": paper_id, "message": "Summarize section"})
    assert chat.status_code == 200
    assert "answer" in chat.json()

    detail = client.get(f"/paper/{paper_id}")
    assert detail.status_code == 200

    delete = client.delete(f"/paper/{paper_id}")
    assert delete.status_code == 200
