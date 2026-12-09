import app.models  # noqa: F401, I001
from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import SQLModel

from app.core.config import settings
from app.models import RequestLog

engine=create_async_engine(
    url=settings.DATABASE_URL,
    connect_args={"statement_cache_size":0},
)

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
        


async def get_session():
    async with AsyncSession(engine, expire_on_commit=False) as session:
        yield session
    
    
    
async def log_request(entry: RequestLog)->None:
    async with AsyncSession(engine) as session:
        session.add(entry)
        await session.commit()
        


