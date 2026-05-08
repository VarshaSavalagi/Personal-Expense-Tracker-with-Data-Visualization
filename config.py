import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(BASE_DIR, "data", "expenses.csv")
DB_PATH = os.path.join(BASE_DIR, "data", "expense_tracker.db")

IMAGE_PATH = os.path.join(BASE_DIR, "images")
REPORT_PATH = os.path.join(BASE_DIR, "reports")
OUTPUT_PATH = os.path.join(BASE_DIR, "outputs")