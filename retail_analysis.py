# Real World Data Project
# Retail Sales Analysis using Superstore Dataset

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# -----------------------------
# Basic Information
# -----------------------------

print("FIRST 5 RECORDS")
print(df.head())

print("\nDATASET INFORMATION")
print(df.info())

print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\nMISSING VALUES")
print(df.isnull().sum())

# -----------------------------
# Total Sales and Profit
# -----------------------------

print("\nTOTAL SALES:", df["Sales"].sum())
print("TOTAL PROFIT:", df["Profit"].sum())

# -----------------------------
# Sales by Category
# -----------------------------

plt.figure(figsize=(8,5))

sales_category = df.groupby("Category")["Sales"].sum()

sales_category.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.show()

# -----------------------------
# Profit by Category
# -----------------------------

plt.figure(figsize=(8,5))

profit_category = df.groupby("Category")["Profit"].sum()

profit_category.plot(kind="bar")

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")

plt.show()

# -----------------------------
# Sales by Region
# -----------------------------

plt.figure(figsize=(8,5))

sales_region = df.groupby("Region")["Sales"].sum()

sales_region.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")

plt.show()

# -----------------------------
# Profit by Region
# -----------------------------

plt.figure(figsize=(8,5))

profit_region = df.groupby("Region")["Profit"].sum()

profit_region.plot(kind="bar")

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")

plt.show()

# -----------------------------
# Top 10 Products by Sales
# -----------------------------

plt.figure(figsize=(10,5))

top_products = df.groupby("Product Name")["Sales"] \
                 .sum() \
                 .sort_values(ascending=False) \
                 .head(10)

top_products.plot(kind="bar")

plt.title("Top 10 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Sales")

plt.show()

# -----------------------------
# Discount vs Profit
# -----------------------------

plt.figure(figsize=(8,5))

sns.scatterplot(
    x="Discount",
    y="Profit",
    data=df
)

plt.title("Discount vs Profit")

plt.show()

# -----------------------------
# Correlation Heatmap
# -----------------------------

plt.figure(figsize=(8,6))

numeric_data = df.select_dtypes(include=["number"])

sns.heatmap(
    numeric_data.corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.show()

print("\nANALYSIS COMPLETED SUCCESSFULLY")