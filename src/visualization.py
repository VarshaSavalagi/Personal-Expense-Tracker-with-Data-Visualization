import matplotlib.pyplot as plt
import os
from config import IMAGE_PATH

def generate_visuals(df):

    # CATEGORY CHART
    plt.figure()
    df.groupby("Category")["Amount"].sum().plot(kind="bar")
    plt.title("Category Wise Spending")
    plt.tight_layout()
    plt.savefig(os.path.join(IMAGE_PATH, "category_chart.png"))
    plt.close()

    # MONTHLY CHART
    plt.figure()
    df.groupby("Month")["Amount"].sum().plot(kind="line", marker="o")
    plt.title("Monthly Spending Trend")
    plt.tight_layout()
    plt.savefig(os.path.join(IMAGE_PATH, "monthly_chart.png"))
    plt.close()

    # PAYMENT PIE
    plt.figure()
    df.groupby("Payment_Method")["Amount"].sum().plot(kind="pie", autopct="%1.1f%%")
    plt.title("Payment Methods")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(os.path.join(IMAGE_PATH, "payment_pie.png"))
    plt.close()

    print("📊 Charts Generated & Saved")