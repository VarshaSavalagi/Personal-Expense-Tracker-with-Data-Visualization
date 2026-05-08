import pandas as pd

def analyze_data(df):

    # Ensure required column exists
    if "Month" not in df.columns:
        df["Date"] = pd.to_datetime(df["Date"])
        df["Month"] = df["Date"].dt.to_period("M").astype(str)

    total_spend = df["Amount"].sum()

    category_wise = df.groupby("Category")["Amount"].sum()

    monthly_wise = df.groupby("Month")["Amount"].sum()

    highest_category = category_wise.idxmax()

    avg_daily = df.groupby("Date")["Amount"].sum().mean()

    return {
        "total_spend": total_spend,
        "category_wise": category_wise,
        "monthly_wise": monthly_wise,
        "highest_category": highest_category,
        "avg_daily": avg_daily
    }