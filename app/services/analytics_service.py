"""Analytics calculations used by dashboard routes."""

from __future__ import annotations

from datetime import date

import pandas as pd
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.sales import AnalyticsSummary, UploadedSale


def build_sales_query(
    db: Session,
    start_date: date | None = None,
    end_date: date | None = None,
    category: str | None = None,
    region: str | None = None,
):
    query = db.query(UploadedSale)

    if start_date:
        query = query.filter(UploadedSale.order_date >= start_date)
    if end_date:
        query = query.filter(UploadedSale.order_date <= end_date)
    if category:
        query = query.filter(UploadedSale.category == category)
    if region:
        query = query.filter(UploadedSale.region == region)

    return query


def sales_dataframe(
    db: Session,
    start_date: date | None = None,
    end_date: date | None = None,
    category: str | None = None,
    region: str | None = None,
) -> pd.DataFrame:
    records = [
        row.to_dict()
        for row in build_sales_query(db, start_date, end_date, category, region)
        .order_by(UploadedSale.order_date.asc())
        .all()
    ]
    return pd.DataFrame(records)


def dashboard_summary(
    db: Session,
    start_date: date | None = None,
    end_date: date | None = None,
    category: str | None = None,
    region: str | None = None,
    persist: bool = True,
) -> dict:
    df = sales_dataframe(db, start_date, end_date, category, region)
    if df.empty:
        return empty_summary()

    total_revenue = float(df["sales"].sum())
    total_orders = int(df["order_id"].nunique())
    average_sales = float(df["sales"].mean())
    total_profit = float(df["profit"].sum())
    best_selling_category = str(df.groupby("category")["sales"].sum().idxmax())
    profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0.0

    summary = {
        "total_revenue": round(total_revenue, 2),
        "total_orders": total_orders,
        "average_sales": round(average_sales, 2),
        "best_selling_category": best_selling_category,
        "total_profit": round(total_profit, 2),
        "profit_margin": round(profit_margin, 2),
    }

    if persist:
        db.add(
            AnalyticsSummary(
                period_start=start_date,
                period_end=end_date,
                category=category,
                region=region,
                total_revenue=summary["total_revenue"],
                total_orders=summary["total_orders"],
                average_sales=summary["average_sales"],
                best_selling_category=summary["best_selling_category"],
                total_profit=summary["total_profit"],
            )
        )
        db.commit()

    return summary


def monthly_sales_trend(df: pd.DataFrame) -> list[dict]:
    if df.empty:
        return []

    frame = df.copy()
    frame["order_date"] = pd.to_datetime(frame["order_date"])
    trend = (
        frame.groupby(frame["order_date"].dt.to_period("M"))
        .agg(sales=("sales", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique"))
        .reset_index()
    )
    trend["month"] = trend["order_date"].astype(str)
    return trend[["month", "sales", "profit", "orders"]].round(2).to_dict(orient="records")


def top_products(df: pd.DataFrame, limit: int = 10) -> list[dict]:
    if df.empty:
        return []

    result = (
        df.groupby("product")
        .agg(sales=("sales", "sum"), quantity=("quantity", "sum"))
        .sort_values("sales", ascending=False)
        .head(limit)
        .reset_index()
    )
    return result.round(2).to_dict(orient="records")


def revenue_by_category(df: pd.DataFrame) -> list[dict]:
    if df.empty:
        return []

    result = df.groupby("category", as_index=False)["sales"].sum().sort_values("sales", ascending=False)
    return result.round(2).to_dict(orient="records")


def sales_by_region(df: pd.DataFrame) -> list[dict]:
    if df.empty:
        return []

    result = df.groupby("region", as_index=False)["sales"].sum().sort_values("sales", ascending=False)
    return result.round(2).to_dict(orient="records")


def profit_analysis(df: pd.DataFrame) -> list[dict]:
    if df.empty:
        return []

    result = (
        df.groupby("category")
        .agg(sales=("sales", "sum"), profit=("profit", "sum"))
        .reset_index()
        .sort_values("profit", ascending=False)
    )
    result["profit_margin"] = (result["profit"] / result["sales"] * 100).fillna(0)
    return result.round(2).to_dict(orient="records")


def filter_options(db: Session) -> dict:
    categories = [value[0] for value in db.query(UploadedSale.category).distinct().order_by(UploadedSale.category)]
    regions = [value[0] for value in db.query(UploadedSale.region).distinct().order_by(UploadedSale.region)]
    min_date, max_date = db.query(func.min(UploadedSale.order_date), func.max(UploadedSale.order_date)).one()
    total_rows = db.query(func.count(UploadedSale.id)).scalar() or 0

    return {
        "categories": categories,
        "regions": regions,
        "date_range": {
            "min": min_date.isoformat() if min_date else None,
            "max": max_date.isoformat() if max_date else None,
        },
        "total_rows": total_rows,
    }


def latest_sales_rows(df: pd.DataFrame, limit: int = 25) -> list[dict]:
    if df.empty:
        return []

    rows = df.sort_values("order_date", ascending=False).head(limit).copy()
    rows["order_date"] = rows["order_date"].astype(str)
    return rows[
        ["order_id", "order_date", "product", "category", "region", "quantity", "sales", "profit"]
    ].round(2).to_dict(orient="records")


def empty_summary() -> dict:
    return {
        "total_revenue": 0.0,
        "total_orders": 0,
        "average_sales": 0.0,
        "best_selling_category": "N/A",
        "total_profit": 0.0,
        "profit_margin": 0.0,
    }
