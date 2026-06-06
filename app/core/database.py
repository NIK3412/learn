from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession, create_async_engine, AsyncEngine
from typing import AsyncGenerator
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

from app.core.config import settings

engine: AsyncEngine = create_async_engine(url=settings.db_url, echo=settings.db_echo)
async_session = async_sessionmaker(bind=engine, expire_on_commit=False, class_=AsyncSession)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with async_session() as session:
            yield session

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
