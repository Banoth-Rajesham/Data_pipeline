# pipeline/analyze.py

def analyze(df):
    print("\n--- Analysis Started ---\n")

    # 1. Total Sales
    total_sales = df["Sales_Amount"].sum()
    print("Total Sales:", total_sales)

    # 2. Sales by Region
    if "Region" in df.columns:
        sales_by_region = df.groupby("Region")["Sales_Amount"].sum()
        print("\nSales by Region:\n", sales_by_region)

    # 3. Sales by Channel
    sales_by_channel = df.groupby("Sales_Channel")["Sales_Amount"].sum()
    print("\nSales by Channel:\n", sales_by_channel)

    # 4. Monthly Trend
    df["Month"] = df["Sale_Date"].dt.to_period("M")
    monthly_sales = df.groupby("Month")["Sales_Amount"].sum()
    print("\nMonthly Sales Trend:\n", monthly_sales)

    print("\n--- Analysis Completed ---\n")