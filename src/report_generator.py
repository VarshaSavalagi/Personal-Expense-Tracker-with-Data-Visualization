import pandas as pd
import os
from config import REPORT_PATH

def generate_report(df, analysis):

    summary = pd.DataFrame({
        "Metric": [
            "Total Spend",
            "Average Daily Spend",
            "Highest Category"
        ],
        "Value": [
            analysis["total_spend"],
            analysis["avg_daily"],
            analysis["highest_category"]
        ]
    })

    file_path = os.path.join(REPORT_PATH, "summary_report.csv")
    summary.to_csv(file_path, index=False)

    print("📄 Report Generated")