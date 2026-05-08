import pandas as pd
import random
from datetime import datetime, timedelta
import os

def generate_data():

    categories = [
        "Food",
        "Travel",
        "Shopping",
        "Bills",
        "Entertainment",
        "Healthcare",
        "Education"
    ]

    payment_methods = ["UPI", "Cash", "Card"]

    data = []

    start_date = datetime(2025, 1, 1)

    # Generate 300 records across 12 months
    for _ in range(300):

        random_days = random.randint(0, 365)

        date = start_date + timedelta(days=random_days)

        category = random.choice(categories)

        amount = round(random.uniform(100, 5000), 2)

        payment = random.choice(payment_methods)

        data.append([
            date.strftime("%Y-%m-%d"),
            category,
            amount,
            payment
        ])

    df = pd.DataFrame(data, columns=[
        "Date",
        "Category",
        "Amount",
        "Payment_Method"
    ])

    os.makedirs("data/raw", exist_ok=True)

    df.to_csv("data/expenses.csv", index=False)

    print("✅ Multi-month expense dataset generated")

if __name__ == "__main__":
    generate_data()