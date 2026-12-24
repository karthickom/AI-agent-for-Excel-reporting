import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"


# 1. Overall sales summary
def get_sales_summary():
    df = pd.read_excel(OUTPUT_DIR / "business_kpis.xlsx")
    return df.to_dict(orient="records")


# 2. Monthly sales
def get_monthly_sales():
    df = pd.read_excel(OUTPUT_DIR / "monthly_analysis.xlsx")
    return df.to_dict(orient="records")


# 3. Product performance
def get_product_performance():
    df = pd.read_excel(OUTPUT_DIR / "product_analysis.xlsx")
    return df.to_dict(orient="records")


# 4. Location performance
def get_location_performance():
    df = pd.read_excel(OUTPUT_DIR / "location_analysis.xlsx")
    return df.to_dict(orient="records")


# 5. Sales anomaly detection
def detect_sales_anomalies():

    df = pd.read_excel(OUTPUT_DIR / "monthly_analysis.xlsx")

    if "revenue" not in df.columns or "pct_change" not in df.columns:
        return {
            "error": "Required columns revenue and pct_change are missing.",
            "available_columns": list(df.columns)
        }

    anomalies = df[df["pct_change"] <= -20]

    return anomalies.to_dict(orient="records")


# TOOL REGISTRY
AVAILABLE_TOOLS = {
    "get_sales_summary": get_sales_summary,
    "get_monthly_sales": get_monthly_sales,
    "get_product_performance": get_product_performance,
    "get_location_performance": get_location_performance,
    "detect_sales_anomalies": detect_sales_anomalies
}