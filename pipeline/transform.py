# pipeline/transform.py

import pandas as pd

def transform(df):
    print("\n--- Starting Data Cleaning ---\n")

    # 1. Remove duplicates
    df = df.drop_duplicates()

    # 2. Handle missing values
    df = df.fillna({
        "Sales_Amount": 0,
        "Product_ID": "Unknown"
    })

    # 3. Convert date column
    df["Sale_Date"] = pd.to_datetime(df["Sale_Date"], errors="coerce")

    # 4. Split combined column (Region + Sales Rep)
    if "Region_and_Sales_Rep" in df.columns:
        df[["Region", "Sales_Rep"]] = df["Region_and_Sales_Rep"].str.split("-", expand=True)

    # 5. Standardize text
    df["Sales_Channel"] = df["Sales_Channel"].str.strip().str.lower()

    # 6. Remove invalid rows (important)
    df = df[df["Sale_Date"].notna()]

    print("Cleaning done")
    print("Shape after cleaning:", df.shape)

    return df