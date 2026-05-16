"""Analytics API routes."""

from __future__ import annotations

from datetime import date

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.sales import SummaryResponse
from app.services.analytics_service import (
    dashboard_summary,
    filter_options,
    latest_sales_rows,
    monthly_sales_trend,
    profit_analysis,
    revenue_by_category,
    sales_by_region,
    sales_dataframe,
    top_products,
)


router = APIRouter(prefix="/api/analytics", tags=["analytics"])


@router.get("/summary", response_model=SummaryResponse)
def get_summary(
    start_date: date | None = None,
    end_date: date | None = None,
    category: str | None = None,
    region: str | None = None,
    db: Session = Depends(get_db),
) -> dict:
    return dashboard_summary(db, start_date, end_date, category, region)


@router.get("/monthly-trend")
def get_monthly_trend(
    start_date: date | None = None,
    end_date: date | None = None,
    category: str | None = None,
    region: str | None = None,
    db: Session = Depends(get_db),
) -> list[dict]:
    df = sales_dataframe(db, start_date, end_date, category, region)
    return monthly_sales_trend(df)


@router.get("/top-products")
def get_top_products(
    limit: int = Query(default=10, ge=1, le=25),
    start_date: date | None = None,
    end_date: date | None = None,
    category: str | None = None,
    region: str | None = None,
    db: Session = Depends(get_db),
) -> list[dict]:
    df = sales_dataframe(db, start_date, end_date, category, region)
    return top_products(df, limit)


@router.get("/category-revenue")
def get_category_revenue(
    start_date: date | None = None,
    end_date: date | None = None,
    region: str | None = None,
    db: Session = Depends(get_db),
) -> list[dict]:
    df = sales_dataframe(db, start_date, end_date, None, region)
    return revenue_by_category(df)


@router.get("/region-sales")
def get_region_sales(
    start_date: date | None = None,
    end_date: date | None = None,
    category: str | None = None,
    db: Session = Depends(get_db),
) -> list[dict]:
    df = sales_dataframe(db, start_date, end_date, category, None)
    return sales_by_region(df)


@router.get("/profit")
def get_profit_analysis(
    start_date: date | None = None,
    end_date: date | None = None,
    category: str | None = None,
    region: str | None = None,
    db: Session = Depends(get_db),
) -> list[dict]:
    df = sales_dataframe(db, start_date, end_date, category, region)
    return profit_analysis(df)


@router.get("/rows")
def get_latest_rows(
    limit: int = Query(default=25, ge=1, le=100),
    start_date: date | None = None,
    end_date: date | None = None,
    category: str | None = None,
    region: str | None = None,
    db: Session = Depends(get_db),
) -> list[dict]:
    df = sales_dataframe(db, start_date, end_date, category, region)
    return latest_sales_rows(df, limit)


@router.get("/filters")
def get_filter_options(db: Session = Depends(get_db)) -> dict:
    return filter_options(db)

