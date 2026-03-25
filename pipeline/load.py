import os
import pandas as pd
import sqlite3


def load_to_db(df):
    print("\n--- Saving to Database ---\n")

    # create database folder
    os.makedirs("database", exist_ok=True)

    # correct path
    db_path = "database/sales.db"

    conn = sqlite3.connect(db_path)

    # Convert Month column to string if it exists (Period type not supported by SQLite)
    if "Month" in df.columns:
        df = df.copy()
        df["Month"] = df["Month"].astype(str)

    df.to_sql("sales", conn, if_exists="replace", index=False)

    conn.close()

    print(f"Data saved to DB: {db_path}")


def load(df):
    print("\n--- Saving Files ---\n")

    # create folder
    os.makedirs("data/processed", exist_ok=True)

    # save csv
    df.to_csv("data/processed/clean_sales.csv", index=False)

    # summaries
    sales_by_region = df.groupby("Region")["Sales_Amount"].sum()
    sales_by_channel = df.groupby("Sales_Channel")["Sales_Amount"].sum()

    df["Month"] = df["Sale_Date"].dt.to_period("M")
    monthly_sales = df.groupby("Month")["Sales_Amount"].sum()

    # save excel
    with pd.ExcelWriter("data/processed/sales_report.xlsx") as writer:
        df.to_excel(writer, sheet_name="Clean Data", index=False)
        sales_by_region.to_excel(writer, sheet_name="By Region")
        sales_by_channel.to_excel(writer, sheet_name="By Channel")
        monthly_sales.to_excel(writer, sheet_name="Monthly Sales")

    print("Files saved successfully")