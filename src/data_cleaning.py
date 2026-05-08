import pandas as pd

def clean_data(df):
    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)

    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.to_period("M").astype(str)

    print("🧹 Data Cleaned")
    return df