from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from scalar_fastapi import get_scalar_api_reference

from app.db.session import engine, init_db
from app.routers.chat import router as chat_router
from app.routers.stats import router as stats_router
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


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
app.include_router(stats_router)



@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.get("/health")
async def health():
    return {"status":"ok"}


@app.get("/scalar", include_in_schema=False)
async def scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )