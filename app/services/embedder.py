from functools import lru_cache

from sentence_transformers import SentenceTransformer
from starlette.concurrency import run_in_threadpool


class Embedder:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name, device="cpu")
        self.dim = self.model.get_embedding_dimension()

    def encode(self, text: str) -> list[float]:
        return self.model.encode(text, normalize_embeddings=True).tolist()

    def encode_batch(self, texts: list[str], batch_size: int = 32) -> list[list[float]]:
        return self.model.encode(
            texts, batch_size=batch_size, normalize_embeddings=True
        ).tolist()

    async def aencode(self, text: str) -> list[float]:
        return await run_in_threadpool(self.encode, text)


@lru_cache
def get_embedder() -> Embedder:
    return Embedder()