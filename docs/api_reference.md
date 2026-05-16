# API Reference

Base URL:

```text
http://127.0.0.1:8000
```

## Upload

### `POST /api/upload/sales`

Form-data:

```text
file=<sales.csv>
```

Response:

```json
{
  "message": "File uploaded, cleaned, and saved successfully.",
  "rows_received": 36,
  "rows_saved": 36,
  "columns": ["order_id", "order_date", "product", "category", "region", "quantity", "sales", "profit"]
}
```

## Sales Row CRUD

- `GET /api/sales/{sale_id}`
- `PUT /api/sales/{sale_id}`
- `DELETE /api/sales/{sale_id}`

Example update request:

```json
{
  "region": "West",
  "sales": 12500.0,
  "profit": 2400.0
}
```

## Analytics

### `GET /api/analytics/summary`

Optional query parameters:

```text
start_date=2024-01-01
end_date=2024-12-31
category=Technology
region=North
```

Response:

```json
{
  "total_revenue": 100000.0,
  "total_orders": 20,
  "average_sales": 5000.0,
  "best_selling_category": "Technology",
  "total_profit": 20000.0,
  "profit_margin": 20.0
}
```

### Other Analytics Routes

- `GET /api/analytics/monthly-trend`
- `GET /api/analytics/top-products?limit=10`
- `GET /api/analytics/category-revenue`
- `GET /api/analytics/region-sales`
- `GET /api/analytics/profit`
- `GET /api/analytics/rows?limit=25`
- `GET /api/analytics/filters`

## Prediction

### `POST /api/predictions/sales`

Request:

```json
{
  "model_name": "linear_regression",
  "forecast_months": 3
}
```

Supported models:

```text
linear_regression
random_forest
```

Response:

```json
{
  "model_name": "linear_regression",
  "mae": 1234.56,
  "rmse": 1500.25,
  "predictions": [
    {
      "month": "2025-01",
      "predicted_sales": 45000.0
    }
  ]
}
```

## Reports

- `GET /api/reports/csv`
- `GET /api/reports/pdf`

Both routes accept the same filters as analytics routes.
