"""
Experiment 2: Data Cleaning & Manipulation with NumPy and Pandas
Student: SYED ADIL
Roll No: 25MVICBR0052
Section: CSEICB

Run:
    python experiment2_data_cleaning.py
"""

from pathlib import Path
import pandas as pd
import numpy as np

DATA_DIR = Path(__file__).parent
DATA_FILE = DATA_DIR / "sales.csv"
OUTPUT_FILE = DATA_DIR / "cleaned_sales.csv"


def main():
    # Load dataset
    df = pd.read_csv(DATA_FILE)

    print("ORIGINAL DATASET:")
    print(df.to_string(index=False))

    # Inspect dataset
    print("\nDATASET INFORMATION:")
    df.info()

    print("\nDATASET DESCRIPTION:")
    print(df.describe(include="all"))

    # Handle missing values and incorrect data types
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

    df["Quantity"] = df["Quantity"].fillna(df["Quantity"].mean())
    df["Price"] = df["Price"].fillna(df["Price"].mean())

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Convert numeric columns to integers
    df["Quantity"] = df["Quantity"].round().astype(int)
    df["Price"] = df["Price"].round().astype(int)

    # Calculate sales
    df["Sales"] = df["Quantity"] * df["Price"]

    print("\nCLEANED DATASET:")
    print(df.to_string(index=False))

    # Filter data
    print("\nFILTERED DATA (Sales > 100):")
    print(df[df["Sales"] > 100].to_string(index=False))

    # Sort data
    print("\nSORTED DATA (Highest Sales First):")
    print(df.sort_values(by="Sales", ascending=False).to_string(index=False))

    # Group and aggregate
    print("\nCATEGORY-WISE SALES:")
    print(df.groupby("Category")["Sales"].sum())

    # NumPy vectorised calculation
    quantity = np.array(df["Quantity"])
    price = np.array(df["Price"])
    numpy_result = quantity * price

    print("\nNUMPY VECTORIZED RESULT:")
    print(numpy_result.tolist())

    # Equivalent Python loop calculation
    python_result = []
    for i in range(len(df)):
        python_result.append(
            int(df["Quantity"].iloc[i]) * int(df["Price"].iloc[i])
        )

    print("\nPYTHON LOOP RESULT:")
    print(python_result)

    print("\nDo both calculations match?", numpy_result.tolist() == python_result)

    # Save cleaned dataset
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"\nCleaned dataset saved to: {OUTPUT_FILE.name}")


if __name__ == "__main__":
    main()
