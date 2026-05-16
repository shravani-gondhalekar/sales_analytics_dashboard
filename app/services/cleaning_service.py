"""Data cleaning logic for uploaded sales files."""

from __future__ import annotations

import pandas as pd

from app.utils.column_mapper import map_columns


CANONICAL_COLUMNS = [
    "order_id",
    "order_date",
    "product",
    "category",
    "region",
    "quantity",
    "sales",
    "profit",
]


class SalesDataValidationError(ValueError):
    """Raised when an uploaded file cannot be converted into sales data."""


def clean_sales_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        raise SalesDataValidationError("Uploaded file is empty.")

    df = df.copy()
    df.rename(columns=map_columns(list(df.columns)), inplace=True)
    df = coalesce_duplicate_columns(df)

    missing_required = {"order_date", "sales"} - set(df.columns)
    if missing_required:
        required = ", ".join(sorted(missing_required))
        raise SalesDataValidationError(f"Missing required columns: {required}.")

    df = add_default_columns(df)
    df = df[CANONICAL_COLUMNS]
    df = df.drop_duplicates()

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["order_date"])

    for column in ["sales", "profit", "quantity"]:
        df[column] = clean_numeric_column(df[column])

    df["quantity"] = df["quantity"].fillna(1).clip(lower=1).round().astype(int)
    df["sales"] = df["sales"].fillna(df["sales"].median()).fillna(0).astype(float)
    df["profit"] = df["profit"].fillna(0).astype(float)

    for column in ["order_id", "product", "category", "region"]:
        df[column] = df[column].fillna("Unknown").astype(str).str.strip()
        df.loc[df[column] == "", column] = "Unknown"

    unknown_order_ids = df["order_id"].eq("Unknown")
    if unknown_order_ids.any():
        df.loc[unknown_order_ids, "order_id"] = [
            f"ORD-GEN-{index + 1:05d}" for index in range(unknown_order_ids.sum())
        ]

    df["order_date"] = df["order_date"].dt.date
    return df.reset_index(drop=True)


def coalesce_duplicate_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Merge duplicate column names by taking the first non-empty value per row."""
    if df.columns.is_unique:
        return df

    merged = pd.DataFrame(index=df.index)
    for column in dict.fromkeys(df.columns):
        matching_columns = df.loc[:, df.columns == column]
        if matching_columns.shape[1] == 1:
            merged[column] = matching_columns.iloc[:, 0]
        else:
            merged[column] = matching_columns.bfill(axis=1).iloc[:, 0]

    return merged


def add_default_columns(df: pd.DataFrame) -> pd.DataFrame:
    defaults = {
        "order_id": "Unknown",
        "product": "Unknown Product",
        "category": "Uncategorized",
        "region": "Unknown Region",
        "quantity": 1,
        "profit": 0.0,
    }

    for column, default in defaults.items():
        if column not in df.columns:
            df[column] = default

    return df


def clean_numeric_column(series: pd.Series) -> pd.Series:
    cleaned = (
        series.astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("$", "", regex=False)
        .str.replace("\u20b9", "", regex=False)
        .str.strip()
    )
    return pd.to_numeric(cleaned, errors="coerce")
