CREATE DATABASE IF NOT EXISTS sales_dashboard;
USE sales_dashboard;

CREATE TABLE IF NOT EXISTS uploaded_sales_data (
  id INT AUTO_INCREMENT PRIMARY KEY,
  order_id VARCHAR(80) NOT NULL,
  order_date DATE NOT NULL,
  product VARCHAR(255) NOT NULL,
  category VARCHAR(120) NOT NULL,
  region VARCHAR(120) NOT NULL,
  quantity INT DEFAULT 1,
  sales FLOAT DEFAULT 0,
  profit FLOAT DEFAULT 0,
  source_file VARCHAR(255) DEFAULT 'manual_upload',
  uploaded_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  INDEX idx_order_date (order_date),
  INDEX idx_category (category),
  INDEX idx_region (region)
);

CREATE TABLE IF NOT EXISTS analytics_summaries (
  id INT AUTO_INCREMENT PRIMARY KEY,
  period_start DATE NULL,
  period_end DATE NULL,
  category VARCHAR(120) NULL,
  region VARCHAR(120) NULL,
  total_revenue FLOAT DEFAULT 0,
  total_orders INT DEFAULT 0,
  average_sales FLOAT DEFAULT 0,
  best_selling_category VARCHAR(120) DEFAULT 'N/A',
  total_profit FLOAT DEFAULT 0,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS prediction_history (
  id INT AUTO_INCREMENT PRIMARY KEY,
  model_name VARCHAR(80) NOT NULL,
  input_months INT NOT NULL,
  forecast_months INT NOT NULL,
  mae FLOAT NOT NULL,
  rmse FLOAT NOT NULL,
  predicted_sales JSON NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

