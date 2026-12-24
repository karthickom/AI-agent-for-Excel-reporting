
import pandas as pd
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"


def generate_management_report():

    report_file = OUTPUT_DIR / "management_report.xlsx"

    files = {
        "KPIs": "business_kpis.xlsx",
        "Products": "product_analysis.xlsx",
        "Locations": "location_analysis.xlsx",
        "Monthly": "monthly_analysis.xlsx"
    }

    # Create workbook with analysis sheets
    with pd.ExcelWriter(
        report_file,
        engine="openpyxl"
    ) as writer:

        for sheet, filename in files.items():

            df = pd.read_excel(
                OUTPUT_DIR / filename
            )

            df.to_excel(
                writer,
                sheet_name=sheet,
                index=False
            )

    wb = load_workbook(report_file)

    # Format all worksheets
    for ws in wb.worksheets:

        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions

        for cell in ws[1]:
            cell.font = Font(
                bold=True,
                color="FFFFFF"
            )

            cell.fill = PatternFill(
                "solid",
                fgColor="1F4E78"
            )

            cell.alignment = Alignment(
                horizontal="center"
            )

        for column in ws.columns:

            max_length = max(
                len(str(cell.value or ""))
                for cell in column
            )

            col_letter = get_column_letter(
                column[0].column
            )

            ws.column_dimensions[
                col_letter
            ].width = min(max_length + 4, 35)

    # Monthly revenue chart
    monthly_ws = wb["Monthly"]

    line_chart = LineChart()
    line_chart.title = "Monthly Revenue Trend"
    line_chart.y_axis.title = "Revenue"
    line_chart.x_axis.title = "Month"

    data = Reference(
        monthly_ws,
        min_col=2,
        min_row=1,
        max_row=monthly_ws.max_row
    )

    categories = Reference(
        monthly_ws,
        min_col=1,
        min_row=2,
        max_row=monthly_ws.max_row
    )

    line_chart.add_data(
        data,
        titles_from_data=True
    )

    line_chart.set_categories(categories)

    monthly_ws.add_chart(
        line_chart,
        "G2"
    )

    # Product revenue chart
    product_ws = wb["Products"]

    bar_chart = BarChart()
    bar_chart.title = "Product Revenue"
    bar_chart.y_axis.title = "Revenue"
    bar_chart.x_axis.title = "Product"

    product_data = Reference(
        product_ws,
        min_col=3,
        min_row=1,
        max_row=product_ws.max_row
    )

    product_categories = Reference(
        product_ws,
        min_col=1,
        min_row=2,
        max_row=product_ws.max_row
    )

    bar_chart.add_data(
        product_data,
        titles_from_data=True
    )

    bar_chart.set_categories(
        product_categories
    )

    product_ws.add_chart(
        bar_chart,
        "G2"
    )

    wb.save(report_file)

    print("\nManagement report generated!")
    print(f"Report location: {report_file}")


if __name__ == "__main__":
    generate_management_report()
