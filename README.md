# 📊 Sales Data EDA Project
### CodeAlpha Internship — Task 2 & Task 3

---

## 📁 Project Structure

```
SalesEDA_Project/
│
├── data/
│   └── SalesData.csv          ← Your input dataset
│
├── outputs/                   ← All charts saved here (auto-created)
│   ├── 01_sales_by_category.png
│   ├── 02_sales_by_product.png
│   ├── 03_sales_by_region_pie.png
│   ├── 04_top5_customers.png
│   ├── 05_orders_per_product.png
│   ├── 06_sales_distribution.png
│   ├── 07_correlation_heatmap.png
│   ├── 08_region_category_grouped.png
│   ├── 09_scatter_sales_qty.png
│   └── 10_dashboard_summary.png
│
├── eda_analysis.py            ← Main Python script (run this)
├── requirements.txt           ← Python libraries needed
└── README.md                  ← This file
```

---

## ⚙️ How to Run

### Step 1 — Install Python libraries
Open terminal in the project folder and run:
```bash
pip install -r requirements.txt
```

### Step 2 — Run the EDA script
```bash
python eda_analysis.py
```

### Step 3 — See results
- Terminal will show all EDA output (stats, insights, cleaning steps)
- All 10 charts will be saved inside the `outputs/` folder

---

## 📊 What This Project Does

### Task 2 — Exploratory Data Analysis (EDA)
| Step | What it does |
|------|-------------|
| Load Data | Reads SalesData.csv |
| First Look | Shows shape, columns, data types, first 5 rows |
| Quality Check | Finds missing values & duplicate rows |
| Data Cleaning | Removes duplicates, fills missing values |
| Statistics | Mean, Min, Max, Std of SalesAmount & Quantity |
| Group Analysis | Sales by Category, Product, Region, Customer |

### Task 3 — Data Visualization (10 Charts)
| Chart | Type | Insight |
|-------|------|---------|
| 01 | Bar Chart | Sales by Category |
| 02 | Horizontal Bar | Sales by Product |
| 03 | Pie Chart | Sales by Region |
| 04 | Bar Chart | Top 5 Customers |
| 05 | Bar Chart | Orders per Product |
| 06 | Histogram | Sales Amount Distribution |
| 07 | Heatmap | Correlation between Sales & Quantity |
| 08 | Grouped Bar | Region × Category comparison |
| 09 | Scatter Plot | Sales Amount vs Quantity |
| 10 | Dashboard | Summary of all 4 key charts |

---

## 🔍 Dataset Info
- **File**: SalesData.csv
- **Rows**: 35 (after cleaning: 34)
- **Columns**: 9 (OrderID, OrderDate, CustomerID, CustomerName, Product, Category, Region, SalesAmount, Quantity)
- **Issues Found**: 1 duplicate row, 3 missing values

---

## 📌 Key Findings
- 💰 **Electronics** is the top-selling category
- 🏆 **Laptop** is the highest revenue product
- 👑 **Asha** is the top customer
- 🗺️ All 4 regions (West, East, South, North) have nearly equal orders
