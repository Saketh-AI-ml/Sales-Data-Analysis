import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("sales_performance_dataset.csv")
print(df["Order_Date"].dtype)
# Convert Date
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
# Extract Year & Month
df["month"]=df["Order_Date"].dt.month
df["year"]=df["Order_Date"].dt.year
# Create Profit Margin Column
df["Profit_Margin"] = df["Profit"] / df["Sales"]

# -----------------------------
# 1️⃣ YEAR-WISE SALES + GROWTH
# -----------------------------
yearly_sales = df.groupby("year")["Sales"].sum()

growth = yearly_sales.pct_change() * 100

plt.figure()
plt.plot(yearly_sales.index, yearly_sales.values, marker="o")
plt.title("Year-wise Sales Trend")
plt.xlabel("Year")
plt.ylabel("Total Sales")
plt.grid(True)
plt.savefig("lineplot.png",dpi=300)
plt.show()

print("\nYear-wise Growth %:\n", growth)

# -----------------------------
# 2️⃣ PRODUCT PERFORMANCE
# -----------------------------
product_summary = df.groupby("Product_Name")[["Sales", "Profit"]].sum()
product_summary["Profit_Margin"] = product_summary["Profit"] / product_summary["Sales"]

plt.figure(figsize=(10,5))
plt.bar(product_summary.index, product_summary["Sales"])
plt.xticks(rotation=45)
plt.title("Product-wise Sales")
plt.grid(True)
plt.savefig("salessummary.png",dpi=300)
plt.show()

plt.figure(figsize=(10,5))
plt.bar(product_summary.index, product_summary["Profit_Margin"])
plt.xticks(rotation=45)
plt.title("Product-wise Profit Margin")
plt.grid(True)
plt.savefig("profitsummary.png",dpi=300)
plt.show()

# -----------------------------
# 3️⃣ REGION ANALYSIS
# -----------------------------
region_summary = df.groupby("Region")[["Sales","Profit"]].sum()

plt.figure()
plt.bar(region_summary.index, region_summary["Sales"])
plt.title("Region-wise Sales")
plt.grid(True)
plt.savefig("regionsummary.png",dpi=300)
plt.show()

plt.figure()
plt.bar(region_summary.index, region_summary["Profit"])
plt.title("Region-wise Profit")
plt.grid(True)
plt.savefig("regionprofit.png",dpi=300)
plt.show()

# -----------------------------
# 4️⃣ CATEGORY ANALYSIS
# -----------------------------
category_summary = df.groupby("Category")[["Sales","Profit"]].sum()

plt.figure()
plt.bar(category_summary.index, category_summary["Sales"])
plt.title("Category-wise Sales")
plt.grid(True)
plt.savefig("categorysales.png",dpi=300)
plt.show()

plt.figure()
plt.bar(category_summary.index, category_summary["Profit"])
plt.title("Category-wise Profit")
plt.grid(True)
plt.savefig("categoryprofit.png",dpi=300)
plt.show()

# -----------------------------
# 5️⃣ SALES REP PERFORMANCE
# -----------------------------
rep_summary = df.groupby("Sales_Rep")[["Sales","Profit"]].sum()

plt.figure()
plt.bar(rep_summary.index, rep_summary["Sales"])
plt.title("Sales Representative Performance")
plt.grid(True)
plt.show()
plt.figure()
plt.bar(rep_summary.index,rep_summary["Profit"])
plt.title("profit performances of sales Representative")
plt.savefig("salesRepresentive.png",dpi=300)
plt.show()
# -----------------------------
# 6️⃣ QUANTITY VS PROFIT RELATION
# -----------------------------
plt.figure()
plt.scatter(df["Quantity"], df["Profit"])
plt.title("Quantity vs Profit")
plt.xlabel("Quantity")
plt.ylabel("Profit")
plt.grid(True)
plt.savefig("quantity and profit.png",dpi=300)
plt.show()

correlation = df["Quantity"].corr(df["Profit"])
print("\nCorrelation between Quantity and Profit:", correlation)

# -----------------------------
# EXECUTIVE SUMMARY
# -----------------------------

print("\n===== EXECUTIVE SUMMARY =====")

print("Best Performing Region (Revenue):", region_summary["Sales"].idxmax())
print("Highest Profit Region:", region_summary["Profit"].idxmax())

print("Top Selling Product:", product_summary["Sales"].idxmax())
print("Highest Margin Product:", product_summary["Profit_Margin"].idxmax())

print("Top Sales Representative:", rep_summary["Sales"].idxmax())

print("Overall Business Growth %:\n", growth)