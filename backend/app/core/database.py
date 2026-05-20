# backend/app/core/database.py

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

from app.core.config import settings


# The async engine manages a pool of connections to PostgreSQL.
# pool_pre_ping=True tests connections before using them —
# protects against "server closed the connection unexpectedly" errors.
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.is_development,  # Logs SQL in dev, silent in prod
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
)

# Session factory — creates new AsyncSession objects on demand.
# expire_on_commit=False keeps model attributes accessible after commit
# without re-querying the DB (important for returning saved objects).
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    """
    Base class for all SQLAlchemy ORM models.
    All models inherit from this — it gives them the metadata registry
    that create_all() uses to generate DB tables.
    """
    pass


async def get_db():
    """
    FastAPI dependency that yields a database session.

    Usage in a route:
        async def my_route(db: AsyncSession = Depends(get_db)):
            ...

    The session is automatically closed after the request,
    and any uncommitted transaction is rolled back on exception.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()