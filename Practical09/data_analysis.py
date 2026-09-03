import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# QUESTION 1: CREATE AND EXPLORE A DATASET
# ============================================================

print("\n" + "=" * 60)
print("QUESTION 1: CREATE AND EXPLORE A SHOPPING DATASET")
print("=" * 60)

data = {
    "Product_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Product": ["Laptop", "Headphones", "T-shirt", "Shoes", "Smartphone",
                "Jeans", "Watch", "Backpack", "Keyboard", "Jacket"],
    "Category": ["Electronics", "Electronics", "Clothing", "Footwear",
                 "Electronics", "Clothing", "Accessories", "Bags",
                 "Electronics", "Clothing"],
    "Price": [55000, 2500, 999, 2200, 30000,
              1800, 3500, 1500, 1800, 2800],
    "Rating": [4.5, 4.2, 4.0, 4.3, 4.6,
               4.1, 4.4, 4.0, 4.2, 4.5],
    "Quantity": [3, 10, 8, 5, 4, 6, 3, 7, 9, 4],
    "Sales": [165000, 25000, 7992, 11000, 120000,
              10800, 10500, 10500, 16200, 11200]
}

df = pd.DataFrame(data)

print("\n1. Complete Dataset:")
print(df)

print("\n2. First 5 Records:")
print(df.head())

print("\n3. Last 5 Records:")
print(df.tail())

print("\n4. Number of Rows and Columns:")
print(df.shape)

print("\n5. Column Names:")
print(df.columns)

print("\n6. Dataset Information:")
df.info()

print("\n7. Statistical Information:")
print(df.describe())


# ============================================================
# QUESTION 2: READ AND EXPLORE A CSV DATASET
# ============================================================

print("\n" + "=" * 60)
print("QUESTION 2: READ AND EXPLORE CSV DATASET")
print("=" * 60)

df = pd.read_csv("shopping_data.csv")

print("\n1. Shopping Dataset:")
print(df)

print("\n2. First 10 Records:")
print(df.head(10))

print("\n3. Number of Products:")
print(len(df))

print("\n4. Column Names:")
print(df.columns)

print("\n5. Average Price:")
print(df["Price"].mean())

print("\n6. Average Rating:")
print(df["Rating"].mean())


# ============================================================
# QUESTION 3: SELECTING AND FILTERING DATA
# ============================================================

print("\n" + "=" * 60)
print("QUESTION 3: SELECTING AND FILTERING DATA")
print("=" * 60)

print("\n1. Product and Price:")
print(df[["Product", "Price"]])

print("\n2. Products with Price Greater Than 2000:")
print(df[df["Price"] > 2000])

print("\n3. Products with Rating Greater Than 4.2:")
print(df[df["Rating"] > 4.2])

print("\n4. Electronics Products:")
print(df[df["Category"] == "Electronics"])

print("\n5. Products with Quantity Greater Than 5:")
print(df[df["Quantity"] > 5])

print("\n6. Price > 2000 and Rating > 4.2:")
print(df[(df["Price"] > 2000) & (df["Rating"] > 4.2)])


# ============================================================
# QUESTION 4: SORTING AND RANKING DATASET
# ============================================================

print("\n" + "=" * 60)
print("QUESTION 4: SORTING AND RANKING DATASET")
print("=" * 60)

print("\n1. Price in Ascending Order:")
print(df.sort_values("Price"))

print("\n2. Price in Descending Order:")
print(df.sort_values("Price", ascending=False))

print("\n3. Rating in Descending Order:")
print(df.sort_values("Rating", ascending=False))

print("\n4. Top 5 Products Based on Price:")
print(df.sort_values("Price", ascending=False).head(5))

print("\n5. Bottom 3 Products Based on Price:")
print(df.sort_values("Price").head(3))


# ============================================================
# QUESTION 5: HANDLING MISSING VALUES
# ============================================================

print("\n" + "=" * 60)
print("QUESTION 5: HANDLING MISSING VALUES")
print("=" * 60)

# Create a copy so original CSV remains unchanged
data_missing = df.copy()

# Introduce missing values
data_missing.loc[2, "Price"] = None
data_missing.loc[5, "Price"] = None

data_missing.loc[1, "Rating"] = None
data_missing.loc[7, "Rating"] = None

print("\nOriginal Dataset with Missing Values:")
print(data_missing)

print("\n1. Identify Missing Values:")
print(data_missing.isnull())

print("\n2. Count of Missing Values:")
print(data_missing.isnull().sum())

# Replace missing Price with average Price
data_missing["Price"] = data_missing["Price"].fillna(
    data_missing["Price"].mean()
)

# Replace missing Rating with average Rating
data_missing["Rating"] = data_missing["Rating"].fillna(
    data_missing["Rating"].mean()
)

print("\n5. Cleaned Dataset:")
print(data_missing)


# ============================================================
# QUESTION 6: DATA CLEANING AND ADDING NEW COLUMNS
# ============================================================

print("\n" + "=" * 60)
print("QUESTION 6: DATA CLEANING AND ADDING NEW COLUMNS")
print("=" * 60)

# Create Price_Level column
df["Price_Level"] = df["Price"].apply(
    lambda x: "Expensive" if x >= 10000 else "Affordable"
)

# Function to calculate Rating Level
def calculate_rating(rating):

    if rating >= 4.5:
        return "Excellent"

    elif rating >= 4.0:
        return "Good"

    else:
        return "Average"


# Create Rating_Level column
df["Rating_Level"] = df["Rating"].apply(calculate_rating)

print("\nUpdated Dataset:")
print(df)


# ============================================================
# QUESTION 7: STATISTICAL ANALYSIS OF DATASET
# ============================================================

print("\n" + "=" * 60)
print("QUESTION 7: STATISTICAL ANALYSIS OF DATASET")
print("=" * 60)

print("\n1. Average Price:")
print(df["Price"].mean())

print("\n2. Maximum Price:")
print(df["Price"].max())

print("\n3. Minimum Price:")
print(df["Price"].min())

print("\n4. Median Price:")
print(df["Price"].median())

print("\n5. Standard Deviation of Price:")
print(df["Price"].std())

print("\n6. Average Rating:")
print(df["Rating"].mean())

print("\n7. Number of Products:")
print(df["Product"].count())

print("\n8. Products with Rating Above 4.2:")
print((df["Rating"] > 4.2).sum())


# ============================================================
# QUESTION 8: GROUPING AND AGGREGATION
# ============================================================

print("\n" + "=" * 60)
print("QUESTION 8: GROUPING AND AGGREGATION")
print("=" * 60)

print("\n1. Number of Products in Each Category:")
print(df.groupby("Category")["Product"].count())

print("\n2. Average Price by Category:")
print(df.groupby("Category")["Price"].mean())

print("\n3. Maximum Price by Category:")
print(df.groupby("Category")["Price"].max())

print("\n4. Average Rating by Category:")
print(df.groupby("Category")["Rating"].mean())

print("\n5. Total Sales by Category:")
print(df.groupby("Category")["Sales"].sum())


# ============================================================
# QUESTION 9: DATA VISUALIZATION USING MATPLOTLIB
# ============================================================

print("\n" + "=" * 60)
print("QUESTION 9: DATA VISUALIZATION USING MATPLOTLIB")
print("=" * 60)

# 1. Bar Chart
plt.figure(figsize=(8, 5))

plt.bar(df["Product"], df["Price"])

plt.xlabel("Product")
plt.ylabel("Price")
plt.title("Product Prices")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()


# 2. Line Chart
plt.figure(figsize=(8, 5))

plt.plot(df["Product"], df["Sales"], marker="o")

plt.xlabel("Product")
plt.ylabel("Sales")
plt.title("Product Sales - Line Chart")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()


# 3. Histogram
plt.figure(figsize=(8, 5))

plt.hist(df["Price"], bins=5)

plt.xlabel("Price")
plt.ylabel("Number of Products")
plt.title("Distribution of Product Prices")

plt.tight_layout()
plt.show()


# 4. Pie Chart
category_count = df["Category"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    category_count,
    labels=category_count.index,
    autopct="%1.1f%%"
)

plt.title("Products by Category")

plt.show()


# ============================================================
# END OF PRACTICAL
# ============================================================

print("\n" + "=" * 60)
print("ALL QUESTIONS COMPLETED SUCCESSFULLY")
print("=" * 60)
