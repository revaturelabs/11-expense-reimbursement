from fastapi import APIRouter
from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.expenses import router as expenses_router

api_router = APIRouter()
api_router.include_router(auth_router)
api_router.include_router(expenses_router)
