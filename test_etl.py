import pandas as pd
from etl_pipeline import transform_data

def test_transform_data():
    raw_data = pd.DataFrame({
        "CustomerID": [1, 2],
        "Annual Income (k$)": [15, 30],
        "Spending Score (1-100)": [30, 60]
    })
    cleaned_df = transform_data(raw_data)
    assert "income_to_spend_ratio" in cleaned_df.columns
    assert cleaned_df["income_to_spend_ratio"].iloc[0] == 2.0
