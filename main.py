from src.utils import create_folders
from src.data_generator import generate_data
from src.data_loader import load_and_save_processed
from src.analysis import analyze_data
from src.visualization import generate_visuals
from src.report_generator import generate_report

def main():

    print("🚀 Starting Expense Tracker Pipeline")

    create_folders()

    generate_data()

    df = load_and_save_processed()

    analysis = analyze_data(df)

    generate_visuals(df)

    generate_report(df, analysis)

    print("✅ ALL FILES GENERATED SUCCESSFULLY")

if __name__ == "__main__":
    main()