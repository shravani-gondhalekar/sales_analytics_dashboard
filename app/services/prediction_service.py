"""Simple sales forecasting with scikit-learn."""

from __future__ import annotations

import math

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import train_test_split


def forecast_sales(df: pd.DataFrame, forecast_months: int, model_name: str) -> dict:
    monthly = prepare_monthly_sales(df)
    if len(monthly) < 3:
        raise ValueError("At least 3 months of sales data are required for prediction.")

    x = monthly[["month_index"]]
    y = monthly["sales"]

    model = build_model(model_name)

    if len(monthly) >= 6:
        x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.25, shuffle=False)
    else:
        x_train, x_test, y_train, y_test = x, x, y, y

    model.fit(x_train, y_train)
    y_pred = model.predict(x_test)

    mae = float(mean_absolute_error(y_test, y_pred))
    rmse = float(math.sqrt(mean_squared_error(y_test, y_pred)))

    model.fit(x, y)
    last_month = monthly["month"].max()
    future_indexes = pd.DataFrame(
        {"month_index": range(int(monthly["month_index"].max()) + 1, int(monthly["month_index"].max()) + forecast_months + 1)}
    )
    predicted_values = np.maximum(model.predict(future_indexes), 0)

    predictions = []
    for offset, predicted_sales in enumerate(predicted_values, start=1):
        month = (last_month + offset).strftime("%Y-%m")
        predictions.append({"month": month, "predicted_sales": round(float(predicted_sales), 2)})

    return {
        "model_name": model_name,
        "mae": round(mae, 2),
        "rmse": round(rmse, 2),
        "predictions": predictions,
        "input_months": int(len(monthly)),
    }


def prepare_monthly_sales(df: pd.DataFrame) -> pd.DataFrame:
    frame = df.copy()
    frame["order_date"] = pd.to_datetime(frame["order_date"])
    monthly = frame.groupby(frame["order_date"].dt.to_period("M"))["sales"].sum().reset_index()
    monthly.rename(columns={"order_date": "month"}, inplace=True)
    monthly = monthly.sort_values("month").reset_index(drop=True)
    monthly["month_index"] = range(len(monthly))
    return monthly


def build_model(model_name: str):
    if model_name == "random_forest":
        return RandomForestRegressor(n_estimators=80, random_state=42)
    return LinearRegression()
