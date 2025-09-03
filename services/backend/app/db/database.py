from app.core.config import settings
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel


def get_engine():
    engine = create_async_engine(settings.DATABASE_URL, echo=False, future=True)
    return engine


# Asynchronous session maker for SQLModel
def get_async_session_maker():
    return sessionmaker(get_engine(), expire_on_commit=False, autocommit=False, autoflush=False, class_=AsyncSession)


# Dependency for getting a session
async def get_session():
    async_session_maker = get_async_session_maker()
    async with async_session_maker() as session:
        yield session

# Function to initialize tables
async def init_db():
    async with get_engine().begin() as conn:
        # Setup models
        await conn.run_sync(SQLModel.metadata.create_all)