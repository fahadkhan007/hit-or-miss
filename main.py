from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.session import engine, init_db
from app.services.embedder import get_embedder
from app.services.vector_store import close_qdrant, ensure_collection


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    get_embedder()
    await ensure_collection()
    yield
    await close_qdrant()
    await engine.dispose()
    
    

app = FastAPI(title="HIT-OR-MISS", lifespan=lifespan)




@app.get("/")
async def read_root():
    return {"Hello": "World"}