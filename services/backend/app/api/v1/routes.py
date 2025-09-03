from fastapi import APIRouter

from app.api.v1.private.routes import router as private_router

# Initializer routers
router = APIRouter(prefix="/v1")
router.include_router(private_router, prefix="/private")
