import app.models  # noqa: F401, I001
from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel import SQLModel

from app.core.config import settings

engine=create_async_engine(
    url=settings.DATABASE_URL,
    connect_args={"statement_cache_size":0},
)

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
        

        


