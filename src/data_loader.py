import pandas as pd
import os

def load_and_save_processed(input_path="data/raw/expenses_raw.csv",
                            output_path="data/processed/expenses_clean.csv"):

    df = pd.read_csv(input_path)

    df.dropna(inplace=True)

    df["Date"] = pd.to_datetime(df["Date"])

    os.makedirs("data/processed", exist_ok=True)

    df.to_csv(output_path, index=False)

    print(f"✅ Processed data saved at {output_path}")

    return df

if __name__ == "__main__":
    load_and_save_processed()