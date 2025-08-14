import pandas as pd
import matplotlib.pyplot as plt
import os

# Get absolute path for CSV
csv_path = os.path.join(os.path.dirname(__file__), "sales_data.csv")

# Load CSV
try:
    df = pd.read_csv(csv_path)
except FileNotFoundError:
    print(f"❌ Could not find {csv_path}")
    exit()

# Display first few rows
print("✅ First 5 rows of data:")
print(df.head())

# Summary statistics
print("\n📊 Summary Statistics:")
print(df.describe())

# Total sales
total_sales = df['Sales'].sum()
print(f"\n💰 Total Sales: {total_sales}")

# Grouping data
sales_by_product = df.groupby('Product')['Sales'].sum()
sales_by_region = df.groupby('Region')['Sales'].sum()

print("\n📦 Sales by Product:")
print(sales_by_product)

print("\n🌍 Sales by Region:")
print(sales_by_region)

# Visualizations
print("\n📈 Showing charts... close them to continue.")

# Bar Chart
sales_by_product.plot(kind='bar', color='skyblue', title="Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.show()

# Pie Chart
sales_by_region.plot(kind='pie', autopct='%1.1f%%', title="Sales by Region")
plt.ylabel("")
plt.show()

# Save grouped data
sales_by_product.to_csv(os.path.join(os.path.dirname(__file__), "sales_by_product.csv"))
sales_by_region.to_csv(os.path.join(os.path.dirname(__file__), "sales_by_region.csv"))

print("\n💾 Grouped data saved to 'sales_by_product.csv' and 'sales_by_region.csv'.")
