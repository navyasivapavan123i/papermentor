import hashlib
import json

import numpy as np
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_openai import OpenAIEmbeddings

from app.config.settings import get_settings

settings = get_settings()


class DeterministicEmbeddings(Embeddings):
    def _hash(self, text: str) -> list[float]:
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        arr = np.frombuffer(digest * 48, dtype=np.uint8)[:1536].astype(np.float32)
        arr = arr / 255.0
        return arr.tolist()

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [self._hash(t) for t in texts]

    def embed_query(self, text: str) -> list[float]:
        return self._hash(text)


class VectorStoreService:
    def __init__(self) -> None:
        self.embedding = (
            OpenAIEmbeddings(model=settings.openai_embedding_model, api_key=settings.openai_api_key)
            if settings.openai_api_key
            else DeterministicEmbeddings()
        )
        self._stores: dict[int, FAISS] = {}

    def upsert(self, paper_id: int, chunks: list[dict]) -> None:
        docs = [Document(page_content=c["content"], metadata={k: v for k, v in c.items() if k != "content"}) for c in chunks]
        self._stores[paper_id] = FAISS.from_documents(docs, self.embedding)

    def retrieve(self, paper_id: int, query: str, k: int = 6) -> list[dict]:
        store = self._stores.get(paper_id)
        if store is None:
            return []
        docs = store.similarity_search(query, k=k)
        return [{"content": d.page_content, "metadata": d.metadata} for d in docs]

    @staticmethod
    def serialize_vector(vector: list[float]) -> str:
        return json.dumps(vector)
