
from pathlib import Path

from src.cleaning import clean_and_validate
from src.shared.state import WorkflowState


def run_data_quality_agent(state: WorkflowState):

    agent_name = "Data Quality Agent"

    print("\n[DATA QUALITY AGENT] Starting...")

    try:
        # Execute existing Phase 2 cleaning and validation
        result = clean_and_validate()

        # Locate project output directory
        project_root = Path(__file__).resolve().parents[2]
        output_dir = project_root / "output"

        cleaned_file = output_dir / "cleaned_data.xlsx"
        exception_file = output_dir / "exception_report.xlsx"

        # Verify generated files
        if not cleaned_file.exists():
            raise FileNotFoundError(
                f"Cleaned data not found: {cleaned_file}"
            )

        if not exception_file.exists():
            raise FileNotFoundError(
                f"Exception report not found: {exception_file}"
            )

        # Update shared workflow state
        state.cleaned_data = str(cleaned_file)
        state.exception_report = str(exception_file)

        state.update_status(agent_name, "completed")

        state.add_finding(agent_name, {
            "cleaned_file": str(cleaned_file),
            "exception_file": str(exception_file),
            "execution_result": str(result)
        })

        print("[DATA QUALITY AGENT] Completed successfully.")

        return {
            "status": "success",
            "cleaned_file": str(cleaned_file),
            "exception_file": str(exception_file)
        }

    except Exception as error:

        state.update_status(agent_name, "failed")
        state.add_error(agent_name, str(error))

        print(f"[DATA QUALITY AGENT] Failed: {error}")

        return {
            "status": "failed",
            "error": str(error)
        }
