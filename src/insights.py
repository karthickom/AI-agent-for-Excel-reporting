
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"


def generate_insights():

    products = pd.read_excel(
        OUTPUT_DIR / "product_analysis.xlsx"
    )

    locations = pd.read_excel(
        OUTPUT_DIR / "location_analysis.xlsx"
    )

    monthly = pd.read_excel(
        OUTPUT_DIR / "monthly_analysis.xlsx"
    )

    insights = []

    # Top product
    if not products.empty:

        top_product = products.iloc[0]

        insights.append(
            f"Top product: {top_product['product']} "
            f"with revenue of "
            f"{top_product['total_revenue']:,.2f}."
        )

    # Top location
    if not locations.empty:

        top_location = locations.iloc[0]

        insights.append(
            f"Top location: {top_location['location']} "
            f"with revenue of "
            f"{top_location['total_revenue']:,.2f}."
        )

    # Monthly growth
    if len(monthly) >= 2:

        latest = monthly.iloc[-1]

        growth = latest["growth_percentage"]

        if pd.notna(growth):

            if growth > 0:
                message = "Revenue increased"

            elif growth < 0:
                message = "Revenue decreased"

            else:
                message = "Revenue unchanged"

            insights.append(
                f"{message} by {abs(growth):.2f}% "
                f"in {latest['month']}."
            )

    # Save report
    report_file = OUTPUT_DIR / "business_insights.txt"

    with open(report_file, "w", encoding="utf-8") as file:

        file.write("MONTHLY BUSINESS INSIGHTS\n")
        file.write("=" * 35 + "\n\n")

        for insight in insights:
            file.write(f"- {insight}\n")

    print("\nBUSINESS INSIGHTS")

    for insight in insights:
        print("-", insight)

    print("\nInsights generated successfully!")


if __name__ == "__main__":
    generate_insights()
