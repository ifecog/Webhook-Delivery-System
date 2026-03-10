from fastapi import APIRouter
from app.api.routes import endpoints_router, events_router, deliveries_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(endpoints_router)
api_router.include_router(events_router)
api_router.include_router(deliveries_router)