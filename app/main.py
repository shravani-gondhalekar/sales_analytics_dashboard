"""FastAPI entry point for the Sales Analytics Dashboard."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from app.api.routes import analytics, health, predictions, reports, sales, upload
from app.core.config import settings
from app.db.database import Base, engine
from app.models import sales as sales_models


sales_models  # Keeps model imports visible for table creation.

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name, version="1.0.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health.router)
    app.include_router(upload.router)
    app.include_router(sales.router)
    app.include_router(analytics.router)
    app.include_router(predictions.router)
    app.include_router(reports.router)

    app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")

    @app.on_event("startup")
    def on_startup() -> None:
        Base.metadata.create_all(bind=engine)

    @app.get("/", response_class=HTMLResponse)
    def dashboard() -> HTMLResponse:
        return HTMLResponse((FRONTEND_DIR / "index.html").read_text(encoding="utf-8"))

    return app


app = create_app()
