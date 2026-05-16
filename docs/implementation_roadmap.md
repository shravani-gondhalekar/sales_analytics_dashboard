# Implementation Roadmap

## Phase 1: Basic Working Version

Goal: prove the end-to-end flow.

- Create project folders.
- Configure FastAPI.
- Configure MySQL using SQLAlchemy.
- Create tables for uploaded sales data, analytics summaries, and prediction history.
- Build `/api/upload/sales`.
- Clean uploaded data with Pandas.
- Save cleaned rows into MySQL.
- Serve `frontend/index.html` from FastAPI.

Deliverable: upload `data/sample_sales.csv` and verify rows are saved.

## Phase 2: Analytics

Goal: convert stored rows into business insights.

- Create reusable filtering logic.
- Add summary cards API.
- Add monthly trend API.
- Add top products API.
- Add category revenue API.
- Add region sales API.
- Add profit margin API.
- Connect all APIs to Chart.js.
- Add dashboard table for recent rows.

Deliverable: dashboard refreshes when category, region, or date filters change.

## Phase 3: ML Prediction

Goal: add a simple explainable forecasting feature.

- Aggregate sales by month.
- Create `month_index` as a simple time feature.
- Train Linear Regression and Random Forest models.
- Evaluate with MAE and RMSE.
- Predict future monthly sales.
- Store prediction output in MySQL.

Deliverable: user can select model and forecast months from the dashboard.

## Phase 4: UI Improvements and Deployment

Goal: make the project placement-ready.

- Improve responsive layout.
- Add report exports.
- Add screenshots to README.
- Add GitHub repository.
- Deploy with environment variables.
- Prepare resume bullets and interview answers.

Deliverable: public GitHub repo with README, screenshots, and a running demo link.

## Fast Completion Plan

Day 1:

- Finish Phase 1.
- Confirm upload and database insert.

Day 2:

- Finish Phase 2.
- Record screenshots of dashboard charts.

Day 3:

- Finish Phase 3.
- Prepare README and interview explanation.

Day 4:

- Polish UI.
- Push to GitHub.
- Deploy if time allows.

