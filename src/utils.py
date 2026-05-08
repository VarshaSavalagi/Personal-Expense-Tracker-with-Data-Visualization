import os

def create_folders():
    folders = [
        "data/raw",
        "data/processed",
        "images",
        "reports",
        "outputs"
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)

    print("📁 All folders verified/created")