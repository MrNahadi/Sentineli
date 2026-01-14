"""
Main API router for v1 endpoints.
"""
from fastapi import APIRouter

# Import endpoint routers
from app.api.v1.data_ingestion import router as data_ingestion_router
# from app.api.v1.endpoints import shield, prophet, communication

api_router = APIRouter()

# Health check endpoint for API v1
@api_router.get("/health")
async def api_health():
    """API v1 health check."""
    return {"status": "healthy", "api_version": "v1"}

# Include endpoint routers
api_router.include_router(data_ingestion_router, prefix="/data", tags=["data-ingestion"])
# api_router.include_router(shield.router, prefix="/shield", tags=["climate-shield"])
# api_router.include_router(prophet.router, prefix="/prophet", tags=["market-prophet"])
# api_router.include_router(communication.router, prefix="/communication", tags=["communication"])