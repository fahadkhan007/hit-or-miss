import asyncio, time
from app.schema.cache import CachePayload
from app.services import vector_store
from app.services.embedder import get_embedder


async def main():
    e = get_embedder()
    await vector_store.ensure_collection()

    stored = "What is the refund policy for orders under $50?"
    await vector_store.upsert(
        e.encode(stored),
        CachePayload(prompt=stored, answer="dummy answer", created_at=time.time()),
    )

    for q in [
        "What is the refund policy for orders over $50?",
        "How do refunds work for cheap orders?",
        "What is the capital of France?",
    ]:
        t = time.perf_counter()
        hits = await vector_store.search(e.encode(q))
        ms = (time.perf_counter() - t) * 1000
        print(f"{hits[0].score:.3f}  {ms:.0f} ms  |  {q}")

    await vector_store.reset()
    await vector_store.close_qdrant()


asyncio.run(main())