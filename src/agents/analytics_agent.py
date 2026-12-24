
from pathlib import Path

from src.analysis import analyse_business_data
from src.shared.state import WorkflowState


def run_analytics_agent(state: WorkflowState):

    agent_name = "Analytics Agent"

    print("\n[ANALYTICS AGENT] Starting...")

    try:
        # Execute existing Phase 3 analytics
        result = analyse_business_data()

        project_root = Path(__file__).resolve().parents[2]
        output_dir = project_root / "output"

        # Expected analytics files
        expected_files = {
            "kpis": "business_kpis.xlsx",
            "products": "product_analysis.xlsx",
            "locations": "location_analysis.xlsx",
            "monthly": "monthly_analysis.xlsx"
        }

        analytics_outputs = {}

        # Verify all output files
        for key, filename in expected_files.items():

            file_path = output_dir / filename

            if not file_path.exists():
                raise FileNotFoundError(
                    f"Analytics output missing: {filename}"
                )

            analytics_outputs[key] = str(file_path)

        # Update shared workflow state
        state.analytics_outputs = analytics_outputs

        state.update_status(agent_name, "completed")

        state.add_finding(agent_name, {
            "analytics_outputs": analytics_outputs,
            "execution_result": str(result)
        })

        print("[ANALYTICS AGENT] Completed successfully.")

        return {
            "status": "success",
            "outputs": analytics_outputs
        }

    except Exception as error:

        state.update_status(agent_name, "failed")
        state.add_error(agent_name, str(error))

        print(f"[ANALYTICS AGENT] Failed: {error}")

        return {
            "status": "failed",
            "error": str(error)
        }
