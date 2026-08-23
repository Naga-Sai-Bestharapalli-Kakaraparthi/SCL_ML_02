import os
import pandas as pd

def extract_data(file_path: str) -> pd.DataFrame:
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Source file not found: {file_path}")
    return pd.read_csv(file_path)

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    df = df.dropna().drop_duplicates()
    if 'annual_income_(k$)' in df.columns and 'spending_score_(1-100)' in df.columns:
        df['income_to_spend_ratio'] = (df['spending_score_(1-100)'] / df['annual_income_(k$)']).round(2)
    return df

def load_data(df: pd.DataFrame, output_dir: str, output_filename: str = "cleaned_customer_data.csv") -> None:
    os.makedirs(output_dir, exist_ok=True)
    destination_path = os.path.join(output_dir, output_filename)
    df.to_csv(destination_path, index=False)
    print(f"[SUCCESS] Dataset saved to: {destination_path}")

if __name__ == "__main__":
    # Create sample dataset for isolated execution
    os.makedirs("data/raw", exist_ok=True)
    sample_path = "data/raw/Mall_Customers.csv"
    if not os.path.exists(sample_path):
        pd.DataFrame({
            "CustomerID": [1, 2],
            "Gender": ["Male", "Female"],
            "Age": [19, 21],
            "Annual Income (k$)": [15, 16],
            "Spending Score (1-100)": [39, 81]
        }).to_csv(sample_path, index=False)
        
    df_raw = extract_data(sample_path)
    df_clean = transform_data(df_raw)
    load_data(df_clean, "data/processed")
