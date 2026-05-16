# Resume and Interview Preparation

## Resume Bullets

- Built a full-stack Sales Analytics Dashboard using FastAPI, MySQL, Pandas, Scikit-learn, HTML, CSS, and JavaScript.
- Implemented CSV/Excel upload, automated data cleaning, duplicate removal, date parsing, and MySQL persistence.
- Developed REST APIs for revenue KPIs, monthly trends, top products, category revenue, region sales, and profit analysis.
- Created an ML sales forecasting module using Linear Regression and Random Forest with MAE and RMSE evaluation metrics.
- Designed a responsive dashboard UI with filters, Chart.js visualizations, recent sales table, and CSV/PDF export features.
- Organized the backend using production-style layers: routes, services, schemas, models, database configuration, and utilities.

## Short Project Explanation

This project solves a common business problem: companies receive sales data in CSV or Excel files and need quick insights. I built a FastAPI web app where users upload sales datasets, the backend cleans and stores them in MySQL, and the dashboard displays KPIs, charts, filters, report exports, and a simple ML forecast.

## Interview Questions

### 1. Why did you use FastAPI?

FastAPI is lightweight, fast, and beginner-friendly for REST APIs. It also provides automatic Swagger documentation and supports Pydantic validation.

### 2. How is the project structured?

Routes handle HTTP requests, services contain business logic, models define database tables, schemas validate API data, and frontend files consume the REST APIs.

### 3. How do you clean the uploaded dataset?

The cleaning service maps common column names, removes duplicates, parses dates, fills missing categorical values, converts sales/profit/quantity to numeric values, and drops invalid date rows.

### 4. Why did you use MySQL?

MySQL is widely used in companies, supports relational data well, and is a good fit for structured sales records and history tables.

### 5. What are the main KPIs?

Total revenue, total orders, average sales, best-selling category, total profit, and profit margin.

### 6. How does filtering work?

The backend builds a SQLAlchemy query with optional date, category, and region filters. The same filtered dataset is reused for summary cards, charts, tables, and report exports.

### 7. How does the ML prediction work?

The app aggregates sales by month, creates a month index as the input feature, trains a Linear Regression or Random Forest model, evaluates it using MAE/RMSE, and predicts future monthly sales.

### 8. What is MAE?

Mean Absolute Error is the average absolute difference between actual and predicted values. Lower MAE means better predictions.

### 9. What is RMSE?

Root Mean Squared Error penalizes larger errors more than MAE. It is useful when large prediction mistakes are especially important.

### 10. What would you improve next?

I would add user authentication, background processing for large files, better feature engineering for prediction, role-based access, automated tests, and deployment with CI/CD.

## Strong Explanation for Placements

"I built this project to show full-stack development and data analytics together. It covers backend REST APIs, relational database design, data cleaning with Pandas, business dashboards, frontend visualization, machine learning prediction, and report export. I kept the model simple so that the project remains explainable in interviews, but the structure is modular enough to extend like a real industry project."

