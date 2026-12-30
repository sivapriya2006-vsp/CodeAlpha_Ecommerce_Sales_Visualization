import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("=" * 60)
print("       E-COMMERCE SALES DATA VISUALIZATION")
print("=" * 60)
data = {
    "Order_ID": range(101, 121),

    "Product": [
        "Laptop", "Mobile", "Headphones", "Tablet",
        "Smartwatch", "Laptop", "Mobile", "Camera",
        "Headphones", "Tablet", "Laptop", "Mobile",
        "Camera", "Smartwatch", "Tablet", "Laptop",
        "Mobile", "Headphones", "Camera", "Smartwatch"
    ],

    "Category": [
        "Electronics", "Electronics", "Accessories",
        "Electronics", "Accessories", "Electronics",
        "Electronics", "Electronics", "Accessories",
        "Electronics", "Electronics", "Electronics",
        "Electronics", "Accessories", "Electronics",
        "Electronics", "Electronics", "Accessories",
        "Electronics", "Accessories"
    ],

    "Sales": [
        50000, 25000, 3000, 20000, 8000,
        55000, 27000, 35000, 4000, 22000,
        48000, 26000, 32000, 7500, 18000,
        60000, 29000, 3500, 38000, 9000
    ],

    "Payment_Method": [
        "UPI", "Card", "Cash", "UPI", "Card",
        "UPI", "Cash", "Card", "UPI", "Cash",
        "Card", "UPI", "Cash", "Card", "UPI",
        "Cash", "Card", "UPI", "Cash", "Card"
    ],

    "Region": [
        "South", "North", "East", "West", "South",
        "North", "East", "West", "South", "North",
        "East", "West", "South", "North", "East",
        "West", "South", "North", "East", "West"
    ],

    "Month": [
        "January", "January", "January", "February",
        "February", "February", "March", "March",
        "March", "April", "April", "April",
        "May", "May", "May", "June",
        "June", "June", "July", "July"
    ]
}

df = pd.DataFrame(data)
print("\n1. DATASET PREVIEW")
print(df.head(10))
print("\n2. DATASET INFORMATION")
print("Total Orders:", len(df))
print("Total Columns:", len(df.columns))
print("\n3. TOTAL SALES")
print("Total Revenue:", df["Sales"].sum())

print("\n4. CATEGORY-WISE SALES")
category_sales = df.groupby("Category")["Sales"].sum()
print(category_sales)


print("\n5. MONTHLY SALES")
monthly_sales = df.groupby("Month")["Sales"].sum()
print(monthly_sales)

print("\n6. PAYMENT METHOD ANALYSIS")
print(df["Payment_Method"].value_counts())

print("\n7. PRODUCT-WISE SALES")
product_sales = df.groupby("Product")["Sales"].sum()
print(product_sales.sort_values(ascending=False))

print("\n8. REGION-WISE SALES")
region_sales = df.groupby("Region")["Sales"].sum()
print(region_sales)

print("\n9. MISSING VALUES")
print(df.isnull().sum())

sns.set_theme(style="whitegrid")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

month_order = [
    "January", "February", "March",
    "April", "May", "June", "July"
]

monthly_sales = df.groupby("Month")["Sales"].sum()
monthly_sales = monthly_sales.reindex(month_order)

axes[0, 0].plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)

axes[0, 0].set_title("Monthly Sales Analysis")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Sales")
axes[0, 0].tick_params(axis="x", rotation=30)

category_sales.plot(
    kind="bar",
    ax=axes[0, 1]
)

axes[0, 1].set_title("Category-wise Sales")
axes[0, 1].set_ylabel("Sales")
axes[0, 1].tick_params(axis="x", rotation=20)

payment_counts = df["Payment_Method"].value_counts()

axes[1, 0].pie(
    payment_counts.values,
    labels=payment_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

axes[1, 0].set_title("Payment Method Distribution")

product_sales.sort_values().plot(
    kind="barh",
    ax=axes[1, 1]
)

axes[1, 1].set_title("Product-wise Sales")
axes[1, 1].set_xlabel("Sales")

plt.suptitle(
    "E-Commerce Sales Dashboard",
    fontsize=16
)

plt.tight_layout()

plt.savefig(
    "Ecommerce_Sales_Dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

df.to_csv(
    "Ecommerce_Sales_Dataset.csv",
    index=False
)

print("\n" + "=" * 60)
print("       DATA VISUALIZATION COMPLETED!")
print("=" * 60)

print("Dashboard saved successfully!")
print("Dataset saved successfully!")

print("\nThank you!")