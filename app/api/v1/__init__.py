"""
v1 API routes.
"""
from fastapi import APIRouter
from .phonics_router import router as phonics_router

api_v1_router = APIRouter()
api_v1_router.include_router(phonics_router)
