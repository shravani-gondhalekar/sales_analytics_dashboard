const charts = {};
const dashboardState = {
  dateRange: { min: null, max: null },
  totalRows: 0,
};

const elements = {
  uploadForm: document.getElementById("uploadForm"),
  salesFile: document.getElementById("salesFile"),
  startDate: document.getElementById("startDate"),
  endDate: document.getElementById("endDate"),
  categoryFilter: document.getElementById("categoryFilter"),
  regionFilter: document.getElementById("regionFilter"),
  applyFiltersBtn: document.getElementById("applyFiltersBtn"),
  resetFiltersBtn: document.getElementById("resetFiltersBtn"),
  exportCsvBtn: document.getElementById("exportCsvBtn"),
  exportPdfBtn: document.getElementById("exportPdfBtn"),
  predictBtn: document.getElementById("predictBtn"),
  modelName: document.getElementById("modelName"),
  forecastMonths: document.getElementById("forecastMonths"),
  statusMessage: document.getElementById("statusMessage"),
  dateRangeHint: document.getElementById("dateRangeHint"),
};

document.addEventListener("DOMContentLoaded", () => {
  elements.uploadForm.addEventListener("submit", handleUpload);
  elements.applyFiltersBtn.addEventListener("click", loadDashboard);
  elements.resetFiltersBtn.addEventListener("click", resetFilters);
  elements.exportCsvBtn.addEventListener("click", () => exportReport("csv"));
  elements.exportPdfBtn.addEventListener("click", () => exportReport("pdf"));
  elements.predictBtn.addEventListener("click", runPrediction);
  loadDashboard();
});

async function handleUpload(event) {
  event.preventDefault();
  const file = elements.salesFile.files[0];
  if (!file) {
    showStatus("Choose a CSV or Excel file first.", "error");
    return;
  }

  const formData = new FormData();
  formData.append("file", file);

  try {
    const response = await fetch("/api/upload/sales", {
      method: "POST",
      body: formData,
    });
    const result = await parseResponse(response);
    showStatus(`${result.rows_saved} rows saved from ${file.name}.`, "success");
    elements.salesFile.value = "";
    await loadDashboard();
  } catch (error) {
    showStatus(error.message, "error");
  }
}

async function loadDashboard() {
  const filters = buildFilters();

  try {
    const [summary, trend, products, categories, regions, profit, rows, filterOptions] = await Promise.all([
      apiGet("/api/analytics/summary", filters),
      apiGet("/api/analytics/monthly-trend", filters),
      apiGet("/api/analytics/top-products", { ...filters, limit: 10 }),
      apiGet("/api/analytics/category-revenue", filters),
      apiGet("/api/analytics/region-sales", filters),
      apiGet("/api/analytics/profit", filters),
      apiGet("/api/analytics/rows", { ...filters, limit: 25 }),
      apiGet("/api/analytics/filters"),
    ]);

    renderSummary(summary);
    renderFilters(filterOptions);
    renderMonthlyTrend(trend);
    renderTopProducts(products);
    renderCategoryRevenue(categories);
    renderRegionSales(regions);
    renderProfit(profit);
    renderRows(rows);
    showFilterFeedback(summary, filters);
  } catch (error) {
    showStatus(error.message, "error");
  }
}

async function runPrediction() {
  const payload = {
    model_name: elements.modelName.value,
    forecast_months: Number(elements.forecastMonths.value || 3),
  };

  try {
    const response = await fetch("/api/predictions/sales", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const result = await parseResponse(response);

    document.getElementById("maeValue").textContent = formatNumber(result.mae);
    document.getElementById("rmseValue").textContent = formatNumber(result.rmse);

    const list = document.getElementById("predictionList");
    list.innerHTML = result.predictions
      .map((item) => `<li><span>${item.month}</span><strong>${formatMoney(item.predicted_sales)}</strong></li>`)
      .join("");
    showStatus("Prediction completed and saved to history.", "success");
  } catch (error) {
    showStatus(error.message, "error");
  }
}

function renderSummary(summary) {
  document.getElementById("totalRevenue").textContent = formatMoney(summary.total_revenue);
  document.getElementById("totalOrders").textContent = formatNumber(summary.total_orders);
  document.getElementById("averageSales").textContent = formatMoney(summary.average_sales);
  document.getElementById("bestCategory").textContent = summary.best_selling_category;
}

function renderFilters(options) {
  dashboardState.dateRange = options.date_range || { min: null, max: null };
  dashboardState.totalRows = options.total_rows || 0;

  fillSelect(elements.categoryFilter, options.categories || [], "All categories");
  fillSelect(elements.regionFilter, options.regions || [], "All regions");
  renderDateRangeHint();
}

function renderDateRangeHint() {
  const { min, max } = dashboardState.dateRange;
  elements.startDate.min = min || "";
  elements.startDate.max = max || "";
  elements.endDate.min = min || "";
  elements.endDate.max = max || "";

  if (!min || !max) {
    elements.dateRangeHint.textContent = "Upload data to enable date filters.";
    return;
  }

  elements.dateRangeHint.textContent = `Available order dates: ${formatDisplayDate(min)} to ${formatDisplayDate(max)}. Date filters apply to Order Date.`;
}

function fillSelect(select, values, placeholder) {
  const currentValue = select.value;
  select.innerHTML = `<option value="">${placeholder}</option>`;
  values.forEach((value) => {
    const option = document.createElement("option");
    option.value = value;
    option.textContent = value;
    select.appendChild(option);
  });
  select.value = values.includes(currentValue) ? currentValue : "";
}

function renderMonthlyTrend(data) {
  renderChart("monthlyTrendChart", {
    type: "line",
    labels: data.map((item) => item.month),
    datasets: [
      {
        label: "Sales",
        data: data.map((item) => item.sales),
        borderColor: "#0f766e",
        backgroundColor: "rgba(15, 118, 110, 0.12)",
        tension: 0.25,
        fill: true,
      },
      {
        label: "Profit",
        data: data.map((item) => item.profit),
        borderColor: "#b7791f",
        backgroundColor: "rgba(183, 121, 31, 0.12)",
        tension: 0.25,
        fill: true,
      },
    ],
  });
}

function renderTopProducts(data) {
  renderChart("topProductsChart", {
    type: "bar",
    labels: data.map((item) => item.product),
    datasets: [
      {
        label: "Sales",
        data: data.map((item) => item.sales),
        backgroundColor: "#2563eb",
      },
    ],
    indexAxis: "y",
  });
}

function renderCategoryRevenue(data) {
  renderChart("categoryChart", {
    type: "doughnut",
    labels: data.map((item) => item.category),
    datasets: [
      {
        label: "Revenue",
        data: data.map((item) => item.sales),
        backgroundColor: ["#0f766e", "#2563eb", "#b7791f", "#c2410c", "#475467"],
      },
    ],
  });
}

function renderRegionSales(data) {
  renderChart("regionChart", {
    type: "bar",
    labels: data.map((item) => item.region),
    datasets: [
      {
        label: "Sales",
        data: data.map((item) => item.sales),
        backgroundColor: "#0f766e",
      },
    ],
  });
}

function renderProfit(data) {
  renderChart("profitChart", {
    type: "bar",
    labels: data.map((item) => item.category),
    datasets: [
      {
        label: "Profit Margin %",
        data: data.map((item) => item.profit_margin),
        backgroundColor: "#b7791f",
      },
    ],
  });
}

function renderRows(rows) {
  const tbody = document.getElementById("salesRows");
  if (!rows.length) {
    const message = dashboardState.totalRows
      ? "No rows match the selected filters."
      : "Upload a dataset to load sales rows.";
    tbody.innerHTML = `<tr><td colspan="7">${message}</td></tr>`;
    return;
  }

  tbody.innerHTML = rows
    .map(
      (row) => `
        <tr>
          <td>${row.order_id}</td>
          <td>${row.order_date}</td>
          <td>${row.product}</td>
          <td>${row.category}</td>
          <td>${row.region}</td>
          <td>${formatMoney(row.sales)}</td>
          <td>${formatMoney(row.profit)}</td>
        </tr>
      `,
    )
    .join("");
}

function renderChart(canvasId, config) {
  const ctx = document.getElementById(canvasId);
  if (charts[canvasId]) {
    charts[canvasId].destroy();
  }

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: "bottom",
      },
    },
  };

  if (config.indexAxis) {
    chartOptions.indexAxis = config.indexAxis;
  }

  if (config.type !== "doughnut") {
    chartOptions.scales = {
      y: { beginAtZero: true },
    };
  }

  charts[canvasId] = new Chart(ctx, {
    type: config.type,
    data: {
      labels: config.labels,
      datasets: config.datasets,
    },
    options: chartOptions,
  });
}

function buildFilters() {
  return {
    start_date: elements.startDate.value,
    end_date: elements.endDate.value,
    category: elements.categoryFilter.value,
    region: elements.regionFilter.value,
  };
}

function resetFilters() {
  elements.startDate.value = "";
  elements.endDate.value = "";
  elements.categoryFilter.value = "";
  elements.regionFilter.value = "";
  loadDashboard();
}

function showFilterFeedback(summary, filters) {
  const hasActiveFilter = Object.values(filters).some(Boolean);
  if (!dashboardState.totalRows || !hasActiveFilter) {
    return;
  }

  if (summary.total_orders === 0) {
    const { min, max } = dashboardState.dateRange;
    const rangeText = min && max ? ` Data exists from ${formatDisplayDate(min)} to ${formatDisplayDate(max)}.` : "";
    showStatus(`No sales found for the selected filters.${rangeText}`, "info");
  }
}

function exportReport(type) {
  const params = new URLSearchParams(cleanParams(buildFilters()));
  window.location.href = `/api/reports/${type}?${params.toString()}`;
}

async function apiGet(path, params = {}) {
  const query = new URLSearchParams(cleanParams(params)).toString();
  const response = await fetch(query ? `${path}?${query}` : path);
  return parseResponse(response);
}

async function parseResponse(response) {
  const contentType = response.headers.get("content-type") || "";
  const payload = contentType.includes("application/json") ? await response.json() : await response.text();

  if (!response.ok) {
    const detail = typeof payload === "object" ? payload.detail : payload;
    throw new Error(detail || "Request failed.");
  }

  return payload;
}

function cleanParams(params) {
  return Object.fromEntries(Object.entries(params).filter(([, value]) => value !== "" && value !== null && value !== undefined));
}

function showStatus(message, type) {
  elements.statusMessage.textContent = message;
  elements.statusMessage.className = `status ${type}`;
  window.clearTimeout(showStatus.timer);
  showStatus.timer = window.setTimeout(() => {
    elements.statusMessage.classList.add("hidden");
  }, 5000);
}

function formatMoney(value) {
  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0,
  }).format(Number(value || 0));
}

function formatNumber(value) {
  return new Intl.NumberFormat("en-IN", {
    maximumFractionDigits: 2,
  }).format(Number(value || 0));
}

function formatDisplayDate(value) {
  if (!value) {
    return "";
  }

  const [year, month, day] = value.split("-");
  return `${day}-${month}-${year}`;
}
