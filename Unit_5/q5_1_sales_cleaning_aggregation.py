"""
Name: Krishna Bohare
Roll Number: RU-25-10699
Unit: Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation
"""

import os
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CLEANED_CSV = os.path.join(BASE_DIR, "sales_cleaned.csv")


def build_raw_dataframe() -> pd.DataFrame:
    """Create a 17-row DataFrame containing intentional NaNs and 2 duplicate rows."""
    data = [
        ("ORD101", "2026-01-05", "North", "Electronics", "Laptop", 3, 52000.0),
        ("ORD102", "2026-01-08", "South", "Accessories", "Mouse", 15, 750.0),
        ("ORD103", "2026-01-12", "West", "Furniture", "Office Chair", np.nan, 6500.0),
        ("ORD104", "2026-01-15", "East", "Electronics", "Monitor", 5, 14500.0),
        ("ORD105", "2026-01-19", np.nan, "Accessories", "Keyboard", 10, 2200.0),
        ("ORD106", "2026-01-22", "North", "Furniture", "Standing Desk", 2, np.nan),
        ("ORD107", "2026-01-25", "South", "Electronics", "Tablet", 4, 24000.0),
        ("ORD108", "2026-01-28", "West", "Accessories", "USB-C Hub", 12, 1300.0),
        ("ORD109", "2026-02-02", "East", "Furniture", "Bookshelf", 3, 5400.0),
        ("ORD110", "2026-02-06", "North", "Electronics", "Headphones", 8, 3200.0),
        ("ORD111", "2026-02-09", "South", "Furniture", "Office Chair", 4, 6500.0),
        ("ORD112", "2026-02-12", "West", "Electronics", "Laptop", 2, 52000.0),
        ("ORD113", "2026-02-15", "East", "Accessories", "Mouse", 20, 750.0),
        ("ORD114", "2026-02-18", "North", "Accessories", "Webcam", np.nan, 2800.0),
        ("ORD115", "2026-02-21", "South", "Electronics", "Monitor", 6, 14500.0),
        # 2 intentional duplicate rows
        ("ORD102", "2026-01-08", "South", "Accessories", "Mouse", 15, 750.0),
        ("ORD110", "2026-02-06", "North", "Electronics", "Headphones", 8, 3200.0),
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    return pd.DataFrame(data, columns=columns)


def main() -> None:
    pd.set_option("display.max_columns", 10)
    pd.set_option("display.width", 110)

    df = build_raw_dataframe()
    print("=" * 75)
    print("        UNIT 5.1: END-TO-END SALES DATA CLEANING & AGGREGATION")
    print("=" * 75)
    print(f"Raw Shape: {df.shape} | Duplicate Rows: {df.duplicated().sum()}")
    print("Missing Values Before Cleaning:")
    print(df.isna().sum())

    # 1. Remove duplicates
    df = df.drop_duplicates().reset_index(drop=True)

    # 2. Impute missing values using median (numeric) and mode (categorical)
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

    # 3. Compute Total_Sales via Series arithmetic & data alignment
    units_series = df["Units_Sold"]
    price_series = df["Unit_Price"]
    df["Total_Sales"] = units_series * price_series

    # Save cleaned CSV
    df.to_csv(CLEANED_CSV, index=False)

    print(f"\nCleaned Shape: {df.shape} | Missing Values After Cleaning: {int(df.isna().sum().sum())}")
    print("\nFirst 5 Rows (using iloc[:5]):")
    print(df.iloc[:5])

    print("\nHigh-Value Electronics Orders (using loc, Total_Sales >= 50000):")
    high_value = df.loc[(df["Category"] == "Electronics") & (df["Total_Sales"] >= 50000),
                        ["Order_ID", "Region", "Product", "Units_Sold", "Total_Sales"]]
    print(high_value)

    print("\nGrouped Summary by Region (sum, mean, count):")
    region_summary = df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"])
    print(region_summary)

    print("\nGrouped Summary by Category (sum, mean, count):")
    category_summary = df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"])
    print(category_summary)

    print("\nDescriptive Statistics (describe()):")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))
    print(f"\nCleaned dataset saved to: {CLEANED_CSV}")


if __name__ == "__main__":
    main()
