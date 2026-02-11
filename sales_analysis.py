import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/sales_data.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# Total sales
total_sales = df["sales"].sum()

# Sales by category
sales_by_category = df.groupby("category")["sales"].sum()

# Monthly sales trend
df["month"] = df["order_date"].dt.to_period("M")
monthly_sales = df.groupby("month")["sales"].sum()

# Print insights
print(f"Total Sales: £{total_sales}")
print("\nSales by Category:")
print(sales_by_category)
print("\nMonthly Sales Trend:")
print(monthly_sales)

# Plot monthly trend
monthly_sales.plot(kind="line", title="Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("visuals/monthly_sales_trend.png")
plt.show()


