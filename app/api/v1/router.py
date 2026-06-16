from __future__ import annotations

from fastapi import APIRouter

from app.api.v1.properties import router as properties_router
from app.api.v1.recommendations import router as recommendations_router
from app.api.v1.retrofits import router as retrofits_router

api_router = APIRouter()
api_router.include_router(properties_router, prefix="/properties", tags=["properties"])
api_router.include_router(retrofits_router, prefix="/retrofits", tags=["retrofits"])
api_router.include_router(recommendations_router, prefix="/recommendations", tags=["recommendations"])

