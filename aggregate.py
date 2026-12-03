"""ISM2411 Lab 15 — Aggregate & Chart — Capstone Warm-up
Run from this folder with: python3 aggregate.py
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the Lab 14 cleaned sales data.
df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# EXERCISE 1 — Q1: Which region generated the most total revenue?
region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

plt.figure(figsize=(9, 5))
# Seaborn equivalent of a Matplotlib bar chart (also completes Exercise 5).
sns.barplot(data=region_revenue, x="region", y="revenue", hue="region", legend=False)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.close()
# South generated the most revenue: $625,298.36.

# EXERCISE 2 — Q2: How did total revenue change from month to month?
df["month"] = df["order_date"].dt.month
monthly_revenue = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)
monthly_average = monthly_revenue.mean()
peak_month = int(monthly_revenue.idxmax())
peak_revenue = float(monthly_revenue.max())
peak_above_average = (peak_revenue / monthly_average - 1) * 100

plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o", linewidth=2)
plt.title("Monthly Revenue Trend — 2025")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.close()
# May was the peak month, with revenue 11.5% above the average monthly revenue.

# EXERCISE 3 — Q3: What does the distribution of order revenue look like?
mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20, edgecolor="black", alpha=0.8)
plt.title("Distribution of Order Revenue")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.close()
# The distribution is strongly right-skewed (mean $384.87 > median $189.50); the median better represents a typical order because a small number of high-value orders pull the mean upward.

# EXERCISE 4 — Q4: Which products contribute the most revenue?
# A horizontal bar chart is appropriate because it compares revenue across product categories and makes long product names easy to read.
product_revenue = (
    df.groupby("product")["revenue"]
    .sum()
    .sort_values(ascending=True)
    .reset_index()
)
plt.figure(figsize=(10, 6))
plt.barh(product_revenue["product"], product_revenue["revenue"])
plt.title("Total Revenue by Product")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150, bbox_inches="tight")
plt.close()
# Laptops generated the most revenue ($393,295.63), so management may want to protect inventory and review demand for this product.

# EXERCISE 6 — Which region has the most orders and the highest average order value?
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count"),
)
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)
print("\nRevenue and order count by region:")
print(region_summary.round(2))
# South has the most orders (1,560) and the highest average order value ($400.83).

# EXERCISE 7 — Reflection / chart sections are organized above with clear section comments.
# SELF-ASSESSMENT 1: The titles and axis labels identify the measure and category/time period. The bar charts make comparisons clear, the line chart highlights the May peak, and the histogram shows the long right tail. A viewer can identify the main findings quickly.
# SELF-ASSESSMENT 2: South generated $625,298.36, about 31.0% above the average region revenue of $477,446.82. May generated $178,783.51, 11.5% above the average month of $160,362.28. The median order was $189.50 and the mean was $384.87; the large gap reflects a right-skewed order distribution.
# SELF-ASSESSMENT 3: The most challenging parts were making sure all 12 months appeared on the line chart, calculating percentages relative to the average, and interpreting the skewed distribution. Rechecking groupby results and labeling each chart helped make the analysis clearer.

print("\nAll four charts were saved in the charts/ folder.")
