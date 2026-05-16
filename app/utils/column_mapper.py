"""Column name normalization for common sales datasets."""

from __future__ import annotations

import re


COLUMN_ALIASES = {
    "order_id": {"order_id", "orderid", "order_number", "order_no", "order"},
    "order_date": {"order_date", "orderdate", "date", "sales_date", "transaction_date"},
    "product": {"product", "product_name", "item", "item_name", "sku"},
    "category": {"category", "product_category", "segment"},
    "region": {"region", "state", "market", "territory", "location"},
    "quantity": {"quantity", "qty", "units", "units_sold"},
    "sales": {"sales", "revenue", "amount", "sale_amount", "total_sales"},
    "profit": {"profit", "margin", "gross_profit", "net_profit"},
}


def normalize_column_name(name: str) -> str:
    cleaned = name.strip().lower()
    cleaned = re.sub(r"[^a-z0-9]+", "_", cleaned)
    return cleaned.strip("_")


def map_columns(columns: list[str]) -> dict[str, str]:
    normalized = {column: normalize_column_name(column) for column in columns}
    rename_map: dict[str, str] = {}
    has_region_column = "region" in normalized.values()

    for original, normalized_name in normalized.items():
        if normalized_name == "state" and has_region_column:
            continue

        for canonical_name, aliases in COLUMN_ALIASES.items():
            if normalized_name in aliases:
                rename_map[original] = canonical_name
                break

    return rename_map
