from pathlib import Path

from src.reporting import generate_management_report
from src.shared.state import WorkflowState


def run_reporting_agent(state: WorkflowState):

    agent_name = "Reporting Agent"

    print("\n[REPORTING AGENT] Starting...")

    try:
        # Reuse existing Phase 3 reporting logic
        generate_management_report()

        project_root = Path(__file__).resolve().parents[2]
        report_file = project_root / "output" / "management_report.xlsx"

        if not report_file.exists():
            raise FileNotFoundError(
                f"Management report not found: {report_file}"
            )

        state.management_report = str(report_file)

        state.update_status(agent_name, "completed")

        state.add_finding(agent_name, {
            "management_report": str(report_file)
        })

        print("[REPORTING AGENT] Completed successfully.")

        return {
            "status": "success",
            "management_report": str(report_file)
        }

    except Exception as error:

        state.update_status(agent_name, "failed")
        state.add_error(agent_name, str(error))

        print(f"[REPORTING AGENT] Failed: {error}")

        return {
            "status": "failed",
            "error": str(error)
        }