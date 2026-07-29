import hashlib
from typing import Iterable
import numpy as np


def _hash_vector(text: str, dim: int = 256) -> list[float]:
    digest = hashlib.sha256(text.encode("utf-8")).digest()
    values = [digest[i % len(digest)] / 255.0 for i in range(dim)]
    return values


def generate_embeddings(texts: Iterable[str]) -> list[list[float]]:
    return [_hash_vector(text) for text in texts]


def cosine_similarity(a: list[float], b: list[float]) -> float:
    vec_a = np.array(a)
    vec_b = np.array(b)
    denom = float(np.linalg.norm(vec_a) * np.linalg.norm(vec_b))
    if denom == 0:
        return 0.0
    return float(np.dot(vec_a, vec_b) / denom)
