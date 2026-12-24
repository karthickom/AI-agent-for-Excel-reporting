
import pandas as pd
from pathlib import Path

input_folder = Path("input/monthly_excel_files")
input_folder.mkdir(parents=True, exist_ok=True)

files = {
    "sales_january.xlsx": [
        ["2026-01-05", "Bangalore", "Laptop", 5, 45000],
        ["2026-01-10", "Chennai", "Mouse", 20, 500],
    ],
    "sales_february.xlsx": [
        ["2026-02-05", "Bangalore", "Laptop", 3, 45000],
        ["2026-02-12", "Hyderabad", "Keyboard", 10, 1200],
    ],
    "sales_march.xlsx": [
        ["2026-03-02", "Chennai", "Laptop", 4, 45000],
        ["2026-03-15", "Bangalore", "Mouse", 15, 500],
    ]
}

columns = [
    "date", "location", "product",
    "quantity", "unit_price"
]

for filename, records in files.items():
    df = pd.DataFrame(records, columns=columns)
    df.to_excel(input_folder / filename, index=False)

print("Sample Excel files created successfully!")
