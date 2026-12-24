
import pandas as pd
from pathlib import Path

from src.validation import validate_records

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "output" / "consolidated_data.xlsx"
OUTPUT_DIR = BASE_DIR / "output"


def clean_and_validate():

    print("Starting data cleaning...")

    df = pd.read_excel(INPUT_FILE)

    initial_count = len(df)

    # Standardise text fields
    for column in ["location", "product"]:

        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
        )

        df[column] = df[column].replace(
            "", pd.NA
        )

    # Identify duplicate transactions
    duplicate_columns = [
        "date",
        "location",
        "product",
        "quantity",
        "unit_price"
    ]

    df["is_duplicate"] = df.duplicated(
        subset=duplicate_columns,
        keep="first"
    )

    # Run business validation
    df = validate_records(df)

    # Mark duplicates as invalid
    df.loc[
        df["is_duplicate"],
        "status"
    ] = "INVALID"

    df.loc[
        df["is_duplicate"],
        "validation_errors"
    ] = (
        df.loc[
            df["is_duplicate"],
            "validation_errors"
        ].apply(
            lambda x: (
                x + "; Duplicate transaction"
                if x else "Duplicate transaction"
            )
        )
    )

    # Calculate revenue only for valid records
    df["revenue"] = pd.NA

    valid_mask = df["status"] == "VALID"

    df.loc[valid_mask, "revenue"] = (
        df.loc[valid_mask, "quantity"] *
        df.loc[valid_mask, "unit_price"]
    )

    # Separate records
    valid_records = df[valid_mask].copy()

    exceptions = df[~valid_mask].copy()

    # Save outputs
    valid_records.to_excel(
        OUTPUT_DIR / "cleaned_data.xlsx",
        index=False
    )

    exceptions.to_excel(
        OUTPUT_DIR / "exception_report.xlsx",
        index=False
    )

    # Summary
    print("\nDATA QUALITY SUMMARY")
    print("--------------------")
    print(f"Total records: {initial_count}")
    print(f"Valid records: {len(valid_records)}")
    print(f"Exception records: {len(exceptions)}")
    print(f"Duplicate records: {df['is_duplicate'].sum()}")

    print("\nFiles generated:")
    print("1. cleaned_data.xlsx")
    print("2. exception_report.xlsx")


if __name__ == "__main__":
    clean_and_validate()
