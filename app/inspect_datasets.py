
import pandas as pd
from pathlib import Path

# Main dataset directory
DATA_DIR = Path("datasets")

# Supported file formats
extensions = [".csv", ".xlsx", ".xls"]

print("=" * 60)
print("       CAREGUARD AI - DATASET INSPECTION")
print("=" * 60)

# Find all datasets inside clinical and financial folders
files = [
    file
    for file in DATA_DIR.rglob("*")
    if file.is_file() and file.suffix.lower() in extensions
]

if not files:
    print("No datasets found!")
    
for file in files:

    print("\n" + "=" * 60)
    print("FILE:", file.name)
    print("FOLDER:", file.parent)
    print("=" * 60)

    try:
        if file.suffix.lower() == ".csv":
            df = pd.read_csv(file, low_memory=False)
        else:
            df = pd.read_excel(file)

        print("\nDataset Shape:")
        print("Rows:", df.shape[0])
        print("Columns:", df.shape[1])

        print("\nColumn Names:")
        print(df.columns.tolist())

        print("\nFirst 5 Records:")
        print(df.head())

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nData Types:")
        print(df.dtypes)

        print("\nDuplicate Records:")
        print(df.duplicated().sum())

    except Exception as e:
        print("Error reading file:", e)

print("\n" + "=" * 60)
print("DATASET INSPECTION COMPLETED")
print("=" * 60)
