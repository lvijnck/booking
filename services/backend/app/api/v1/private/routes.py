from fastapi import APIRouter

from app.api.v1.private.location.routes import router as location_router

# Initializer routers
router = APIRouter()
router.include_router(location_router, prefix="/location")