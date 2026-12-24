
from pathlib import Path

from src.ingestion import ingest_excel_files
from src.shared.state import WorkflowState


def run_ingestion_agent(state: WorkflowState):

    agent_name = "Ingestion Agent"

    print("\n[INGESTION AGENT] Starting...")

    try:
        # Execute existing Phase 1 ingestion logic
        result = ingest_excel_files()

        # Expected consolidated output
        project_root = Path(__file__).resolve().parents[2]
        output_file = project_root / "output" / "consolidated_data.xlsx"

        if not output_file.exists():
            raise FileNotFoundError(
                f"Consolidated file not found: {output_file}"
            )

        # Update shared workflow state
        state.consolidated_data = str(output_file)

        state.update_status(agent_name, "completed")

        state.add_finding(agent_name, {
            "output_file": str(output_file),
            "ingestion_result": str(result)
        })

        print("[INGESTION AGENT] Completed successfully.")

        return {
            "status": "success",
            "output_file": str(output_file)
        }

    except Exception as error:

        state.update_status(agent_name, "failed")
        state.add_error(agent_name, str(error))

        print(f"[INGESTION AGENT] Failed: {error}")

        return {
            "status": "failed",
            "error": str(error)
        }
