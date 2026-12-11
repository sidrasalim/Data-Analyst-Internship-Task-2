# Simple sales data analysis for Internship Task 2

import pandas as pd
import matplotlib.pyplot as plt

# Read the sales dataset
data = pd.read_csv("superstore_style_sales.csv")

# Show basic sales results
print("Total Sales:", round(data["Sales"].sum(), 2))
print("Total Profit:", round(data["Profit"].sum(), 2))
print("Number of Orders:", len(data))

# Convert order date and create a month column
data["Order Date"] = pd.to_datetime(data["Order Date"])
data["Month"] = data["Order Date"].dt.to_period("M").astype(str)

# 1. Monthly sales chart
monthly_sales = data.groupby("Month")["Sales"].sum()
monthly_sales.plot(kind="line", marker="o", title="Monthly Sales")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()

# 2. Sales by category
category_sales = data.groupby("Category")["Sales"].sum()
category_sales.plot(kind="bar", title="Sales by Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.show()

# 3. Profit by region
regional_profit = data.groupby("Region")["Profit"].sum()
regional_profit.plot(kind="bar", title="Profit by Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("regional_profit.png")
plt.show()

# 4. Average profit for each discount level
data["Discount Group"] = pd.cut(
    data["Discount"],
    bins=[-0.001, 0.05, 0.10, 0.20, 0.31],
    labels=["0-5%", "5-10%", "10-20%", "20-30%"]
)
discount_profit = data.groupby("Discount Group", observed=False)["Profit"].mean()
discount_profit.plot(kind="bar", title="Average Profit by Discount")
plt.ylabel("Average Profit")
plt.tight_layout()
plt.savefig("discount_profit.png")
plt.show()
