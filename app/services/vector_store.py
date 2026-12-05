from uuid import uuid4

from qdrant_client import AsyncQdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

from app.core.config import settings
from app.schema.cache import CacheCandidate, CachePayload

COLLECTION="semantic-cache"
DIM=384

client=AsyncQdrantClient(
    url=settings.QDRANT_ENDPOINT,
    api_key=settings.QDRANT_API_KEY
)

async def ensure_collection()->None:
    if not await client.collection_exists(COLLECTION):
        await client.create_collection(
            COLLECTION,
            vectors_config=VectorParams(size=DIM, distance=Distance.COSINE)
        )


async def search(vector: list[float], limit: int = 3) -> list[CacheCandidate]:
    res = await client.query_points(
        COLLECTION, query=vector, limit=limit, with_payload=True
    )
    return [
        CacheCandidate(
            point_id=str(p.id),
            score=p.score,
            payload=CachePayload(**p.payload), # type: ignore
        )
        for p in res.points
    ]


async def upsert(vector: list[float], payload: CachePayload) -> str:
    point_id = str(uuid4())
    await client.upsert(
        COLLECTION,
        points=[PointStruct(id=point_id, vector=vector, payload=payload.model_dump())],
    )
    return point_id


async def reset() -> None:
    """Wipe the cache. Used by the benchmark between runs."""
    await client.delete_collection(COLLECTION)
    await ensure_collection()


async def close_qdrant() -> None:
    await client.close()




