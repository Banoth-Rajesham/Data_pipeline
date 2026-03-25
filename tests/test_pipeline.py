import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from pipeline.extract import extract
from pipeline.transform import transform
from pipeline.analyze import analyze


def test_extract():
    """Test that extract can read CSV file"""
    df = extract("data/raw/sales_data.csv")
    assert not df.empty
    assert len(df) > 0
    print("✓ Extract test passed")


def test_transform():
    """Test that transform cleans data correctly"""
    df = pd.DataFrame({
        "Sale_Date": ["2023-01-01", None],
        "Sales_Amount": [100, None],
        "Region_and_Sales_Rep": ["North-John", "South-Mike"],
        "Sales_Channel": ["Online", "Retail"]
    })

    clean = transform(df)

    # Check columns exist after splitting
    assert "Region" in clean.columns
    assert "Sales_Rep" in clean.columns
    
    # Check missing values filled
    assert clean["Sales_Amount"].isnull().sum() == 0
    print("✓ Transform test passed")


def test_analyze():
    """Test that analyze runs without errors"""
    df = pd.DataFrame({
        "Sale_Date": pd.to_datetime(["2023-01-01"]),
        "Sales_Amount": [100],
        "Region": ["North"],
        "Sales_Channel": ["online"]
    })

    # Should not crash
    analyze(df)
    print("✓ Analyze test passed")


if __name__ == "__main__":
    print("Running tests manually...\n")
    test_extract()
    test_transform()
    test_analyze()
    print("\n✓ All tests passed!")
