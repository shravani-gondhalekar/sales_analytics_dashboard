"""CSV and PDF report generation."""

from __future__ import annotations

from io import BytesIO, StringIO

import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import pandas as pd
import seaborn as sns

from app.services.analytics_service import dashboard_summary, monthly_sales_trend, top_products


def dataframe_to_csv_bytes(df: pd.DataFrame) -> bytes:
    output = StringIO()
    export_frame = df.copy()
    if "order_date" in export_frame.columns:
        export_frame["order_date"] = export_frame["order_date"].astype(str)
    export_frame.to_csv(output, index=False)
    return output.getvalue().encode("utf-8")


def build_pdf_report(db, df: pd.DataFrame, filters: dict) -> BytesIO:
    sns.set_theme(style="whitegrid")
    buffer = BytesIO()
    summary = dashboard_summary(db, **filters, persist=False)

    with PdfPages(buffer) as pdf:
        summary_fig = create_summary_page(summary)
        pdf.savefig(summary_fig, bbox_inches="tight")
        plt.close(summary_fig)

        if not df.empty:
            trend_fig = create_monthly_trend_page(df)
            pdf.savefig(trend_fig, bbox_inches="tight")
            plt.close(trend_fig)

            products_fig = create_top_products_page(df)
            pdf.savefig(products_fig, bbox_inches="tight")
            plt.close(products_fig)

    buffer.seek(0)
    return buffer


def create_summary_page(summary: dict):
    fig, ax = plt.subplots(figsize=(11, 8.5))
    ax.axis("off")
    lines = [
        "Sales Analytics Dashboard Report",
        "",
        f"Total Revenue: {summary['total_revenue']:,.2f}",
        f"Total Orders: {summary['total_orders']}",
        f"Average Sales: {summary['average_sales']:,.2f}",
        f"Best-Selling Category: {summary['best_selling_category']}",
        f"Total Profit: {summary['total_profit']:,.2f}",
        f"Profit Margin: {summary['profit_margin']:.2f}%",
    ]
    ax.text(0.05, 0.9, "\n".join(lines), fontsize=18, va="top", family="DejaVu Sans")
    return fig


def create_monthly_trend_page(df: pd.DataFrame):
    trend = pd.DataFrame(monthly_sales_trend(df))
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.lineplot(data=trend, x="month", y="sales", marker="o", ax=ax, color="#0f766e")
    ax.set_title("Monthly Sales Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales")
    ax.tick_params(axis="x", rotation=35)
    return fig


def create_top_products_page(df: pd.DataFrame):
    products = pd.DataFrame(top_products(df, limit=8))
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.barplot(data=products, x="sales", y="product", ax=ax, color="#2563eb")
    ax.set_title("Top Products by Revenue")
    ax.set_xlabel("Sales")
    ax.set_ylabel("Product")
    return fig

