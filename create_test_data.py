
import pandas as pd
from pathlib import Path

folder = Path("input/monthly_excel_files")

data = [
    ["2026-04-01", "Bangalore", "Laptop", 5, 45000],
    ["2026-04-01", "Bangalore", "Laptop", 5, 45000],
    ["2026-04-05", "Chennai", "Mouse", None, 500],
    ["Invalid", "Hyderabad", "Keyboard", 10, 1200],
    ["2026-04-10", "Bangalore", "Monitor", -5, 8000],
    ["2026-04-15", "Chennai", "Mouse", 10, -500],
    ["2026-04-20", "Hyderabad", "Laptop", 2, 45000]
]

columns = [
    "date",
    "location",
    "product",
    "quantity",
    "unit_price"
]

df = pd.DataFrame(data, columns=columns)

df.to_excel(
    folder / "sales_april_test.xlsx",
    index=False
)

print("Test data created!")
