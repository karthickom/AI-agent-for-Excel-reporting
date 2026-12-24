
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_DIR = BASE_DIR / "input" / "monthly_excel_files"
OUTPUT_DIR = BASE_DIR / "output"

REQUIRED_COLUMNS = [
    "date",
    "location",
    "product",
    "quantity",
    "unit_price"
]


def ingest_excel_files():

    OUTPUT_DIR.mkdir(exist_ok=True)

    excel_files = list(INPUT_DIR.glob("*.xlsx"))

    if not excel_files:
        print("No Excel files found.")
        return

    dataframes = []

    for file in excel_files:

        try:
            df = pd.read_excel(file)

            missing_columns = [
                col for col in REQUIRED_COLUMNS
                if col not in df.columns
            ]

            if missing_columns:
                print(f"Rejected {file.name}: Missing {missing_columns}")
                continue

            df = df[REQUIRED_COLUMNS].copy()
            df["source_file"] = file.name

            dataframes.append(df)

            print(f"Processed: {file.name}")

        except Exception as error:
            print(f"Error processing {file.name}: {error}")

    if not dataframes:
        print("No valid Excel files available.")
        return

    consolidated = pd.concat(dataframes, ignore_index=True)

    consolidated["revenue"] = (
        consolidated["quantity"] *
        consolidated["unit_price"]
    )

    output_file = OUTPUT_DIR / "consolidated_data.xlsx"

    consolidated.to_excel(output_file, index=False)

    print("\nIngestion completed!")
    print(f"Files processed: {len(dataframes)}")
    print(f"Total records: {len(consolidated)}")
    print(f"Output: {output_file}")


if __name__ == "__main__":
    ingest_excel_files()
