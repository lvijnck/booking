from contextlib import asynccontextmanager
from typing import Optional
from datetime import datetime

from app.core.config import settings
from app.db.database import init_db, get_session
from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi_pagination import add_pagination

from app.api.v1.routes import router as v1_router


@asynccontextmanager
async def lifespan_create_db_schema(app: FastAPI):
    # Startup
    await init_db()

    yield
    # Shutdown
    # Add any cleanup code here if needed


app = FastAPI(
    title="Booking backend",
    version=settings.VERSION,
    lifespan=lifespan_create_db_schema,
)


# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add pagination
add_pagination(app)
app.include_router(v1_router)

@app.get("/", status_code=status.HTTP_200_OK)
async def root():
    return {"status": "healthy", "version": settings.VERSION}
