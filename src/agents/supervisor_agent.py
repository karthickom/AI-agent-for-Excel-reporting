
from src.orchestration.execution_engine import execute_task_plan


def run_reporting_workflow():

    print("\n" + "=" * 60)
    print("DEFAULT MONTHLY REPORTING AGENT")
    print("=" * 60)

    plan = {
        "request": "Generate monthly management reports",
        "tasks": [
            {
                "task": "ingest_data",
                "agent": "ingestion",
                "execution": "offline"
            },
            {
                "task": "clean_and_validate",
                "agent": "data_quality",
                "execution": "offline"
            },
            {
                "task": "calculate_business_kpis",
                "agent": "analytics",
                "execution": "offline"
            },
            {
                "task": "generate_ai_insights",
                "agent": "ai_insights",
                "execution": "ai"
            },
            {
                "task": "generate_management_report",
                "agent": "reporting",
                "execution": "offline"
            }
        ]
    }

    result = execute_task_plan(plan)

    if result["status"] == "success":

        print("\nREPORTING COMPLETED SUCCESSFULLY")

        print("\nGenerated files:")
        print("- consolidated_data.xlsx")
        print("- cleaned_data.xlsx")
        print("- exception_report.xlsx")
        print("- business_kpis.xlsx")
        print("- product_analysis.xlsx")
        print("- location_analysis.xlsx")
        print("- monthly_analysis.xlsx")
        print("- ai_business_report.txt")
        print("- management_report.xlsx")

    else:

        print("\nREPORTING FAILED")
        print("Failed task:", result.get("failed_task"))

    return result


def main():

    while True:

        print("\n" + "=" * 50)
        print("DEFAULT REPORTING AGENT")
        print("=" * 50)

        print("1. Generate monthly reports")
        print("2. Exit")

        choice = input("\nSelect option: ").strip()

        if choice == "1":
            run_reporting_workflow()

        elif choice == "2":
            print("Reporting Agent stopped.")
            break

        else:
            print("Invalid selection. Try again.")


if __name__ == "__main__":
    main()
