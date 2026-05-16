"""Report export routes."""

from __future__ import annotations

from datetime import date

from fastapi import APIRouter, Depends
from fastapi.responses import Response, StreamingResponse
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.analytics_service import sales_dataframe
from app.services.report_service import build_pdf_report, dataframe_to_csv_bytes


router = APIRouter(prefix="/api/reports", tags=["reports"])


@router.get("/csv")
def export_csv(
    start_date: date | None = None,
    end_date: date | None = None,
    category: str | None = None,
    region: str | None = None,
    db: Session = Depends(get_db),
) -> Response:
    df = sales_dataframe(db, start_date, end_date, category, region)
    content = dataframe_to_csv_bytes(df)
    return Response(
        content=content,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=sales_report.csv"},
    )


@router.get("/pdf")
def export_pdf(
    start_date: date | None = None,
    end_date: date | None = None,
    category: str | None = None,
    region: str | None = None,
    db: Session = Depends(get_db),
) -> StreamingResponse:
    filters = {"start_date": start_date, "end_date": end_date, "category": category, "region": region}
    df = sales_dataframe(db, start_date, end_date, category, region)
    pdf_buffer = build_pdf_report(db, df, filters)
    return StreamingResponse(
        pdf_buffer,
        media_type="application/pdf",
        headers={"Content-Disposition": "attachment; filename=sales_report.pdf"},
    )

