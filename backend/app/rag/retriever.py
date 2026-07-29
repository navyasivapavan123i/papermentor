import json

from sqlalchemy.orm import Session

from app.models.entities import Chunk, Embedding
from app.services.embedder import cosine_similarity, generate_embeddings


def store_embeddings(db: Session, paper_id: int, chunks: list[Chunk]) -> None:
    vectors = generate_embeddings(chunk.text for chunk in chunks)
    for chunk, vector in zip(chunks, vectors, strict=True):
        db.add(Embedding(paper_id=paper_id, chunk_id=chunk.chunk_id, vector_json=json.dumps(vector)))
    db.commit()


def retrieve_context(db: Session, paper_id: int, query: str, top_k: int = 4) -> list[dict]:
    query_vec = generate_embeddings([query])[0]
    embeddings = db.query(Embedding).filter(Embedding.paper_id == paper_id).all()
    chunk_map = {row.chunk_id: row for row in db.query(Chunk).filter(Chunk.paper_id == paper_id).all()}

    scored: list[tuple[float, Chunk]] = []
    for row in embeddings:
        chunk = chunk_map.get(row.chunk_id)
        if not chunk:
            continue
        score = cosine_similarity(query_vec, json.loads(row.vector_json))
        scored.append((score, chunk))
    scored.sort(key=lambda item: item[0], reverse=True)

    results = []
    for score, chunk in scored[:top_k]:
        results.append(
            {
                "score": score,
                "text": chunk.text,
                "metadata": json.loads(chunk.metadata_json),
            }
        )
    return results
