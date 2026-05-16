"""Health check route."""

from fastapi import APIRouter


router = APIRouter(prefix="/api", tags=["health"])


@router.get("/health")
def health_check() -> dict:
    return {"status": "ok", "message": "Sales Analytics Dashboard API is running"}

