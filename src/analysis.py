
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "output" / "cleaned_data.xlsx"
OUTPUT_DIR = BASE_DIR / "output"


def analyse_business_data():

    print("Starting business analysis...")

    df = pd.read_excel(INPUT_FILE)

    # Convert data types
    df["date"] = pd.to_datetime(df["date"])

    df["revenue"] = pd.to_numeric(
        df["revenue"], errors="coerce"
    )

    # 1. Overall KPIs
    total_revenue = df["revenue"].sum()
    total_quantity = df["quantity"].sum()
    total_transactions = len(df)

    average_transaction = (
        total_revenue / total_transactions
        if total_transactions else 0
    )

    kpis = pd.DataFrame({
        "Metric": [
            "Total Revenue",
            "Total Quantity Sold",
            "Total Transactions",
            "Average Revenue Per Record"
        ],
        "Value": [
            total_revenue,
            total_quantity,
            total_transactions,
            average_transaction
        ]
    })

    # 2. Product-wise analysis
    product_analysis = (
        df.groupby("product")
        .agg(
            quantity_sold=("quantity", "sum"),
            total_revenue=("revenue", "sum")
        )
        .reset_index()
        .sort_values(
            "total_revenue",
            ascending=False
        )
    )

    # 3. Location-wise analysis
    location_analysis = (
        df.groupby("location")
        .agg(
            quantity_sold=("quantity", "sum"),
            total_revenue=("revenue", "sum")
        )
        .reset_index()
        .sort_values(
            "total_revenue",
            ascending=False
        )
    )

    # 4. Monthly analysis
    df["month"] = df["date"].dt.to_period("M").astype(str)

    monthly_analysis = (
        df.groupby("month")
        .agg(
            total_revenue=("revenue", "sum"),
            quantity_sold=("quantity", "sum")
        )
        .reset_index()
        .sort_values("month")
    )

    # 5. Month-over-month growth
    monthly_analysis["growth_percentage"] = (
        monthly_analysis["total_revenue"]
        .pct_change() * 100
    )

    # 6. Save analysis datasets
    kpis.to_excel(
        OUTPUT_DIR / "business_kpis.xlsx",
        index=False
    )

    product_analysis.to_excel(
        OUTPUT_DIR / "product_analysis.xlsx",
        index=False
    )

    location_analysis.to_excel(
        OUTPUT_DIR / "location_analysis.xlsx",
        index=False
    )

    monthly_analysis.to_excel(
        OUTPUT_DIR / "monthly_analysis.xlsx",
        index=False
    )

    print("\nBUSINESS ANALYSIS SUMMARY")
    print("-------------------------")

    print(f"Total Revenue: {total_revenue:,.2f}")
    print(f"Total Quantity: {total_quantity}")
    print(f"Transactions: {total_transactions}")

    print("\nProduct Analysis:")
    print(product_analysis.to_string(index=False))

    print("\nLocation Analysis:")
    print(location_analysis.to_string(index=False))

    print("\nMonthly Analysis:")
    print(monthly_analysis.to_string(index=False))

    print("\nAnalysis completed successfully!")


if __name__ == "__main__":
    analyse_business_data()
