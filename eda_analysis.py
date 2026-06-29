# ============================================================
#   TASK 2 + TASK 3 : Sales Data EDA + Visualization
#   CodeAlpha Internship Project
#   Author  : Your Name
#   Dataset : SalesData.csv
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import warnings
import os

warnings.filterwarnings("ignore")

# ── Folder setup ────────────────────────────────────────────
OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ============================================================
#  STEP 1 ▸ LOAD DATA
# ============================================================
print("=" * 60)
print("  SALES DATA — EXPLORATORY DATA ANALYSIS")
print("=" * 60)

df_raw = pd.read_csv("data/SalesData.csv")
print(f"\n✅ Data loaded  →  {df_raw.shape[0]} rows × {df_raw.shape[1]} columns")

# ============================================================
#  STEP 2 ▸ FIRST LOOK
# ============================================================
print("\n" + "─" * 60)
print("📋 STEP 2 : First Look at Data")
print("─" * 60)
print(df_raw.head(10).to_string(index=False))

print("\n📌 Column Names :", df_raw.columns.tolist())

print("\n📌 Data Types :")
print(df_raw.dtypes.to_string())

# ============================================================
#  STEP 3 ▸ DATA QUALITY CHECK
# ============================================================
print("\n" + "─" * 60)
print("🔍 STEP 3 : Data Quality Check")
print("─" * 60)

# Missing values
missing = df_raw.isnull().sum()
print("\n❓ Missing Values per Column :")
print(missing[missing > 0].to_string() if missing.sum() > 0 else "  None found!")

# Duplicates
dupes = df_raw[df_raw.duplicated(keep=False)]
print(f"\n❓ Duplicate Rows Found : {df_raw.duplicated().sum()}")
if not dupes.empty:
    print(dupes.to_string(index=False))

# ============================================================
#  STEP 4 ▸ DATA CLEANING
# ============================================================
print("\n" + "─" * 60)
print("🧹 STEP 4 : Cleaning Data")
print("─" * 60)

df = df_raw.copy()

# Drop duplicate rows
df.drop_duplicates(inplace=True)
print(f"  ✔ Duplicates removed  → rows now : {len(df)}")

# Fill missing CustomerName
df["CustomerName"].fillna("Unknown", inplace=True)
print("  ✔ Missing CustomerName filled with 'Unknown'")

# Fill missing OrderDate
df["OrderDate"].fillna("Unknown", inplace=True)
print("  ✔ Missing OrderDate filled with 'Unknown'")

# Drop rows where SalesAmount is missing (can't analyse without it)
before = len(df)
df.dropna(subset=["SalesAmount"], inplace=True)
print(f"  ✔ Rows with missing SalesAmount dropped  ({before - len(df)} row removed)")

# Convert SalesAmount & Quantity to numeric
df["SalesAmount"] = pd.to_numeric(df["SalesAmount"], errors="coerce")
df["Quantity"]    = pd.to_numeric(df["Quantity"],    errors="coerce")

print(f"\n✅ Clean dataset  →  {df.shape[0]} rows × {df.shape[1]} columns")

# ============================================================
#  STEP 5 ▸ BASIC STATISTICS
# ============================================================
print("\n" + "─" * 60)
print("📊 STEP 5 : Basic Statistics")
print("─" * 60)
print(df[["SalesAmount", "Quantity"]].describe().round(2).to_string())

print(f"\n  💰 Total Revenue     : ₹{df['SalesAmount'].sum():,.0f}")
print(f"  📦 Total Quantity    : {df['Quantity'].sum():.0f} units")
print(f"  🧾 Total Orders      : {df['OrderID'].nunique()}")
print(f"  👥 Unique Customers  : {df['CustomerName'].nunique()}")

# ============================================================
#  STEP 6 ▸ GROUP-WISE ANALYSIS
# ============================================================
print("\n" + "─" * 60)
print("📈 STEP 6 : Group-wise Analysis")
print("─" * 60)

cat_sales = df.groupby("Category")["SalesAmount"].sum().sort_values(ascending=False)
print("\n📌 Sales by Category :")
print(cat_sales.to_string())

prod_sales = df.groupby("Product")["SalesAmount"].sum().sort_values(ascending=False)
print("\n📌 Sales by Product :")
print(prod_sales.to_string())

reg_sales = df.groupby("Region")["SalesAmount"].sum().sort_values(ascending=False)
print("\n📌 Sales by Region :")
print(reg_sales.to_string())

top_cust = df.groupby("CustomerName")["SalesAmount"].sum().sort_values(ascending=False).head(5)
print("\n📌 Top 5 Customers :")
print(top_cust.to_string())

# ============================================================
#  TASK 3 ▸ VISUALIZATIONS  (saved to outputs/)
# ============================================================
print("\n" + "─" * 60)
print("🎨 TASK 3 : Creating Visualizations ...")
print("─" * 60)

# Global style
sns.set_theme(style="whitegrid", palette="muted")
COLORS = ["#4C72B0", "#DD8452", "#55A868", "#C44E52",
          "#8172B2", "#937860", "#DA8BC3", "#8C8C8C"]

# ── Chart 1 : Sales by Category (Bar) ──────────────────────
fig, ax = plt.subplots(figsize=(7, 5))
bars = ax.bar(cat_sales.index, cat_sales.values, color=["#4C72B0", "#DD8452"], edgecolor="white", linewidth=1.2)
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 3000,
            f"₹{bar.get_height():,.0f}",
            ha="center", va="bottom", fontsize=11, fontweight="bold")
ax.set_title("Total Sales by Category", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Category", fontsize=12)
ax.set_ylabel("Sales Amount (₹)", fontsize=12)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/01_sales_by_category.png", dpi=150)
plt.close()
print("  ✔ Chart 1 saved : 01_sales_by_category.png")

# ── Chart 2 : Sales by Product (Horizontal Bar) ────────────
fig, ax = plt.subplots(figsize=(9, 6))
colors = [COLORS[i % len(COLORS)] for i in range(len(prod_sales))]
bars = ax.barh(prod_sales.index[::-1], prod_sales.values[::-1], color=colors[::-1], edgecolor="white")
for bar in bars:
    ax.text(bar.get_width() + 1000,
            bar.get_y() + bar.get_height() / 2,
            f"₹{bar.get_width():,.0f}",
            va="center", fontsize=9)
ax.set_title("Total Sales by Product", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Sales Amount (₹)", fontsize=12)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/02_sales_by_product.png", dpi=150)
plt.close()
print("  ✔ Chart 2 saved : 02_sales_by_product.png")

# ── Chart 3 : Sales by Region (Pie) ────────────────────────
fig, ax = plt.subplots(figsize=(7, 7))
wedges, texts, autotexts = ax.pie(
    reg_sales.values,
    labels=reg_sales.index,
    autopct="%1.1f%%",
    colors=COLORS[:len(reg_sales)],
    startangle=140,
    wedgeprops=dict(edgecolor="white", linewidth=2))
for at in autotexts:
    at.set_fontsize(11)
    at.set_fontweight("bold")
ax.set_title("Sales Distribution by Region", fontsize=14, fontweight="bold", pad=20)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/03_sales_by_region_pie.png", dpi=150)
plt.close()
print("  ✔ Chart 3 saved : 03_sales_by_region_pie.png")

# ── Chart 4 : Top 5 Customers (Bar) ────────────────────────
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(top_cust.index, top_cust.values, color="#55A868", edgecolor="white", linewidth=1.2)
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1000,
            f"₹{bar.get_height():,.0f}",
            ha="center", va="bottom", fontsize=10, fontweight="bold")
ax.set_title("Top 5 Customers by Revenue", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Customer Name", fontsize=12)
ax.set_ylabel("Total Sales (₹)", fontsize=12)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/04_top5_customers.png", dpi=150)
plt.close()
print("  ✔ Chart 4 saved : 04_top5_customers.png")

# ── Chart 5 : Product Count (Orders per Product) ───────────
prod_count = df["Product"].value_counts()
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(prod_count.index, prod_count.values,
              color=[COLORS[i % len(COLORS)] for i in range(len(prod_count))],
              edgecolor="white", linewidth=1.2)
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.1,
            str(int(bar.get_height())),
            ha="center", va="bottom", fontsize=11, fontweight="bold")
ax.set_title("Number of Orders per Product", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Product", fontsize=12)
ax.set_ylabel("Order Count", fontsize=12)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/05_orders_per_product.png", dpi=150)
plt.close()
print("  ✔ Chart 5 saved : 05_orders_per_product.png")

# ── Chart 6 : Sales Amount Distribution (Histogram) ────────
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["SalesAmount"], bins=10, color="#4C72B0", edgecolor="white", linewidth=1.2)
ax.axvline(df["SalesAmount"].mean(), color="red", linestyle="--", linewidth=1.5,
           label=f"Mean ₹{df['SalesAmount'].mean():,.0f}")
ax.legend(fontsize=11)
ax.set_title("Distribution of Sales Amount", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Sales Amount (₹)", fontsize=12)
ax.set_ylabel("Frequency", fontsize=12)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/06_sales_distribution.png", dpi=150)
plt.close()
print("  ✔ Chart 6 saved : 06_sales_distribution.png")

# ── Chart 7 : Correlation Heatmap ──────────────────────────
fig, ax = plt.subplots(figsize=(6, 4))
corr = df[["SalesAmount", "Quantity"]].corr()
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm",
            linewidths=1, ax=ax, annot_kws={"size": 13})
ax.set_title("Correlation Heatmap", fontsize=14, fontweight="bold", pad=15)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/07_correlation_heatmap.png", dpi=150)
plt.close()
print("  ✔ Chart 7 saved : 07_correlation_heatmap.png")

# ── Chart 8 : Region × Category Grouped Bar ────────────────
pivot = df.groupby(["Region", "Category"])["SalesAmount"].sum().unstack(fill_value=0)
fig, ax = plt.subplots(figsize=(9, 5))
pivot.plot(kind="bar", ax=ax, color=["#4C72B0", "#DD8452"], edgecolor="white", linewidth=1.1)
ax.set_title("Sales by Region & Category", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Region", fontsize=12)
ax.set_ylabel("Sales Amount (₹)", fontsize=12)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
ax.legend(title="Category", fontsize=10)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/08_region_category_grouped.png", dpi=150)
plt.close()
print("  ✔ Chart 8 saved : 08_region_category_grouped.png")

# ── Chart 9 : Scatter — SalesAmount vs Quantity ────────────
fig, ax = plt.subplots(figsize=(7, 5))
cat_color_map = {"Electronics": "#4C72B0", "Furniture": "#DD8452"}
for cat, grp in df.groupby("Category"):
    ax.scatter(grp["Quantity"], grp["SalesAmount"],
               label=cat, color=cat_color_map[cat], s=80, edgecolors="white", linewidths=0.6)
ax.set_title("Sales Amount vs Quantity", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Quantity", fontsize=12)
ax.set_ylabel("Sales Amount (₹)", fontsize=12)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
ax.legend(title="Category", fontsize=10)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/09_scatter_sales_qty.png", dpi=150)
plt.close()
print("  ✔ Chart 9 saved : 09_scatter_sales_qty.png")

# ── Chart 10 : Dashboard Summary (2×2 grid) ────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Sales Data — EDA Dashboard", fontsize=16, fontweight="bold", y=1.01)

# 10a — Category bar
ax = axes[0, 0]
ax.bar(cat_sales.index, cat_sales.values, color=["#4C72B0", "#DD8452"], edgecolor="white")
ax.set_title("Sales by Category", fontweight="bold")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))

# 10b — Region pie
ax = axes[0, 1]
ax.pie(reg_sales.values, labels=reg_sales.index, autopct="%1.0f%%",
       colors=COLORS[:len(reg_sales)], startangle=140,
       wedgeprops=dict(edgecolor="white"))
ax.set_title("Sales by Region", fontweight="bold")

# 10c — Top 5 customers
ax = axes[1, 0]
ax.barh(top_cust.index[::-1], top_cust.values[::-1], color="#55A868", edgecolor="white")
ax.set_title("Top 5 Customers", fontweight="bold")
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))

# 10d — Orders per product
ax = axes[1, 1]
ax.bar(prod_count.index, prod_count.values,
       color=[COLORS[i % len(COLORS)] for i in range(len(prod_count))], edgecolor="white")
ax.set_title("Orders per Product", fontweight="bold")
ax.tick_params(axis="x", rotation=45)

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/10_dashboard_summary.png", dpi=150, bbox_inches="tight")
plt.close()
print("  ✔ Chart 10 saved : 10_dashboard_summary.png")

# ============================================================
#  FINAL SUMMARY
# ============================================================
print("\n" + "=" * 60)
print("  ✅ ALL DONE!")
print("=" * 60)
print(f"\n  📁 All charts saved in  →  '{OUTPUT_DIR}/' folder")
print(f"\n  Key Findings:")
print(f"  • Total Revenue     : ₹{df['SalesAmount'].sum():,.0f}")
print(f"  • Best Category     : {cat_sales.idxmax()} (₹{cat_sales.max():,.0f})")
print(f"  • Best Product      : {prod_sales.idxmax()} (₹{prod_sales.max():,.0f})")
print(f"  • Best Region       : {reg_sales.idxmax()} (₹{reg_sales.max():,.0f})")
print(f"  • Top Customer      : {top_cust.idxmax()} (₹{top_cust.max():,.0f})")
print(f"  • Data Issues Found : 1 duplicate row, 3 missing values (cleaned)")
print("\n" + "=" * 60)
