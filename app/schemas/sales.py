"""Request and response schemas for the API."""

from datetime import date

from pydantic import BaseModel, Field


class UploadResponse(BaseModel):
    message: str
    rows_received: int
    rows_saved: int
    columns: list[str]


class SummaryResponse(BaseModel):
    total_revenue: float
    total_orders: int
    average_sales: float
    best_selling_category: str
    total_profit: float
    profit_margin: float


class SaleUpdate(BaseModel):
    order_id: str | None = None
    order_date: date | None = None
    product: str | None = None
    category: str | None = None
    region: str | None = None
    quantity: int | None = Field(default=None, ge=1)
    sales: float | None = Field(default=None, ge=0)
    profit: float | None = None


class PredictionRequest(BaseModel):
    forecast_months: int = Field(default=3, ge=1, le=12)
    model_name: str = Field(default="linear_regression", pattern="^(linear_regression|random_forest)$")


class PredictionPoint(BaseModel):
    month: str
    predicted_sales: float


class PredictionResponse(BaseModel):
    model_name: str
    mae: float
    rmse: float
    predictions: list[PredictionPoint]
