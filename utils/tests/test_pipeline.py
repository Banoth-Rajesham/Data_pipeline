import pandas as pd
from pipeline.extract import extract
from pipeline.transform import transform
from pipeline.analyze import analyze


def test_extract():
    df = extract("data/raw/sales_data.csv")
    assert not df.empty


def test_transform():
    df = pd.DataFrame({
        "Sale_Date": ["2023-01-01", None],
        "Sales_Amount": [100, None],
        "Region_and_Sales_Rep": ["North-John", "South-Mike"],
        "Sales_Channel": ["Online", "Retail"]
    })

    clean = transform(df)

    assert "Region" in clean.columns
    assert "Sales_Rep" in clean.columns
    assert clean["Sales_Amount"].isnull().sum() == 0


def test_analyze():
    df = pd.DataFrame({
        "Sale_Date": pd.to_datetime(["2023-01-01"]),
        "Sales_Amount": [100],
        "Region": ["North"],
        "Sales_Channel": ["online"]
    })

    analyze(df)  # just ensure no crash