
from src.analysis import analyse_business_data
from src.reporting import generate_management_report
from src.insights import generate_insights


def main():

    print("=" * 45)
    print("MONTHLY BUSINESS INTELLIGENCE SYSTEM")
    print("=" * 45)

    analyse_business_data()

    generate_management_report()

    generate_insights()

    print("\nAll Phase 3 tasks completed!")


if __name__ == "__main__":
    main()
