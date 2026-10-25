import pandas as pd
import matplotlib.pyplot as plt

# 1️⃣ Load data
data = pd.read_csv("data/shamba_sales.csv")

# 2️⃣ Add revenue column
data["Revenue"] = data["Quantity"] * data["Price"]

# 3️⃣ Cleaning data
data = data.dropna().drop_duplicates()

# 4️⃣ Analyze
product_sales = data.groupby("Product")["Revenue"].sum()
region_sales = data.groupby("Region")["Revenue"].sum()
agent_sales = data.groupby("Agent")["Revenue"].sum()

# 5️⃣ Print insights
print("Revenue by Product:\n", product_sales)
print("\nRevenue by Region:\n", region_sales)
print("\nRevenue by Agent:\n", agent_sales)

# 6️⃣ Plot product revenue
product_sales.plot(kind="bar", title="Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.show()
data.to_csv("data/clean_sales.csv", index=False)
