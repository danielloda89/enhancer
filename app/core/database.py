from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base, DeclarativeMeta, DeclarativeBase
from app.core.config import Settings

settings = Settings()
async_engine = create_async_engine(
    url=settings.db_url, pool_size=10, max_overflow=20, echo=True
)

session_factory = async_sessionmaker(
    async_engine, expire_on_commit=False, class_=AsyncSession
)


async def get_session():
    async with session_factory() as session:
        yield session


class Base(DeclarativeBase):
    pass
