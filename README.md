# Sales Analytics Dashboard

A resume-ready full-stack analytics project built with Python, FastAPI, MySQL, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, HTML, CSS, JavaScript, and REST APIs.

The dashboard lets users upload sales CSV/Excel files, clean the data, store it in MySQL, view business insights, export reports, and run a simple sales forecast.

## Core Features

- Upload CSV, XLS, or XLSX sales datasets.
- Clean data automatically: missing values, duplicates, numeric columns, and dates.
- Store cleaned sales rows in MySQL.
- REST APIs for dashboard summary, filters, trends, tables, reports, and ML prediction.
- Dashboard cards for revenue, orders, average sales, and best category.
- Charts for monthly sales, products, categories, regions, and profit margin.
- Date, category, and region filters.
- Sales prediction with Linear Regression or Random Forest.
- MAE and RMSE model evaluation.
- CSV and PDF report export.
- Responsive dashboard UI.

## Tech Stack

- Backend: Python, FastAPI, SQLAlchemy
- Database: MySQL
- Data Analysis: Pandas, NumPy
- Machine Learning: Scikit-learn
- Visualization: Matplotlib, Seaborn, Chart.js
- Frontend: HTML, CSS, JavaScript
- Version Control: Git/GitHub

## Folder Structure

```text
sales-analytics-dashboard/
+-- app/
|   +-- api/routes/          # FastAPI route files grouped by feature
|   +-- core/                # Environment settings
|   +-- db/                  # SQLAlchemy connection and session setup
|   +-- models/              # MySQL table models
|   +-- schemas/             # Pydantic request/response schemas
|   +-- services/            # Cleaning, analytics, prediction, and report logic
|   +-- utils/               # Reusable helper functions
|   +-- main.py              # FastAPI app entry point
+-- frontend/
|   +-- css/styles.css       # Responsive dashboard styling
|   +-- js/app.js            # API calls and Chart.js rendering
|   +-- index.html           # Dashboard page
+-- data/sample_sales.csv    # Demo dataset for quick testing
+-- database/schema.sql      # MySQL schema
+-- docs/                    # Roadmap, API notes, resume and interview prep
+-- tests/                   # Basic unit tests
+-- .env.example             # Environment variable template
+-- docker-compose.yml       # Optional local MySQL service
+-- requirements.txt         # Python dependencies
```

## Quick Start

1. Create and activate a virtual environment.

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install dependencies.

```bash
pip install -r requirements.txt
```

3. Start MySQL. The fastest local option is Docker:

```bash
docker compose up -d
```

Or create the database manually with `database/schema.sql`.

4. Create your `.env` file.

```bash
copy .env.example .env
```

Update `DB_PASSWORD` if your MySQL password is different.

5. Run the FastAPI app.

```bash
uvicorn app.main:app --reload
```

6. Open the dashboard:

```text
http://127.0.0.1:8000
```

Upload `data/sample_sales.csv` to test the full flow.

## Main API Routes

| Method | Route | Purpose |
| --- | --- | --- |
| GET | `/api/health` | API health check |
| POST | `/api/upload/sales` | Upload and save sales data |
| GET | `/api/sales/{sale_id}` | Read a single sales row |
| PUT | `/api/sales/{sale_id}` | Update a single sales row |
| DELETE | `/api/sales/{sale_id}` | Delete a single sales row |
| GET | `/api/analytics/summary` | Revenue, orders, average sales, best category |
| GET | `/api/analytics/monthly-trend` | Monthly sales and profit trend |
| GET | `/api/analytics/top-products` | Top products by revenue |
| GET | `/api/analytics/category-revenue` | Category-wise revenue |
| GET | `/api/analytics/region-sales` | Region-wise sales |
| GET | `/api/analytics/profit` | Profit margin by category |
| GET | `/api/analytics/rows` | Latest cleaned sales rows |
| GET | `/api/analytics/filters` | Category and region filter options |
| POST | `/api/predictions/sales` | Forecast future sales |
| GET | `/api/reports/csv` | Export filtered CSV report |
| GET | `/api/reports/pdf` | Export filtered PDF report |

Most analytics and report routes support these query parameters:

```text
start_date=YYYY-MM-DD
end_date=YYYY-MM-DD
category=Furniture
region=North
```

## Database Tables

- `uploaded_sales_data`: cleaned sales records uploaded by users.
- `analytics_summaries`: generated dashboard summary snapshots.
- `prediction_history`: ML model name, evaluation metrics, and forecast output.

## Project Phases

### Phase 1: Basic Working Version

- Create FastAPI app and MySQL connection.
- Upload sales CSV/Excel files.
- Clean data and save it into MySQL.
- Serve a basic dashboard page.

### Phase 2: Analytics

- Add summary cards.
- Add filters by date, category, and region.
- Add monthly, product, category, region, and profit APIs.
- Render charts and recent rows on the frontend.

### Phase 3: ML Prediction

- Aggregate monthly sales.
- Train Linear Regression or Random Forest.
- Show MAE and RMSE.
- Save prediction history.

### Phase 4: UI Improvements and Deployment

- Polish responsive UI.
- Add CSV/PDF exports.
- Add README, screenshots, and resume bullets.
- Deploy backend and database using a cloud platform.

## Suggested Dataset

Use the included `data/sample_sales.csv` for demos and development.

For a stronger GitHub project, you can also test with a public "Superstore Sales" or "Global Superstore" dataset. Make sure the dataset has at least these columns, or close equivalents:

```text
order_date, order_id, product, category, region, quantity, sales, profit
```

The backend includes column mapping for common names like `Order Date`, `Product Name`, `Revenue`, `Amount`, and `State`.

## Development Flow

1. Build the backend route.
2. Put business logic in a service file.
3. Test the service with sample data.
4. Connect the route to the frontend.
5. Validate with filters and exports.
6. Commit the feature with a clear Git message.

Example Git flow:

```bash
git init
git add .
git commit -m "Initial sales analytics dashboard"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

## Deployment Suggestions

- Backend: Render, Railway, Fly.io, AWS Elastic Beanstalk, or Azure App Service.
- Database: Railway MySQL, PlanetScale, AWS RDS MySQL, or Azure Database for MySQL.
- Frontend: served by FastAPI in this project, so no separate frontend hosting is required.
- Production checklist: set environment variables, disable debug settings, configure CORS, use managed MySQL, and add a proper domain.

## Resume Bullets

- Built a full-stack Sales Analytics Dashboard using FastAPI, MySQL, Pandas, Scikit-learn, and JavaScript to analyze uploaded sales datasets.
- Implemented automated data cleaning, EDA APIs, dynamic filtering, business KPI cards, chart visualizations, and CSV/PDF report exports.
- Developed a machine learning sales forecasting module using Linear Regression and Random Forest with MAE/RMSE evaluation.
- Designed modular backend architecture with SQLAlchemy models, service layers, Pydantic schemas, and REST API routing.

More interview preparation is available in `docs/resume_and_interview.md`.
