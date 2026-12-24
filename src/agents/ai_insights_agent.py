from pathlib import Path

from src.ai_agent import run_ai_agent
from src.shared.state import WorkflowState


def run_ai_insights_agent(state: WorkflowState):

    agent_name = "AI Insights Agent"

    print("\n[AI INSIGHTS AGENT] Starting...")

    try:
        # Reuse existing Phase 4 AI analysis
        run_ai_agent()

        project_root = Path(__file__).resolve().parents[2]
        report_file = project_root / "output" / "ai_business_report.txt"

        if not report_file.exists():
            raise FileNotFoundError(
                f"AI business report not found: {report_file}"
            )

        state.ai_insights = str(report_file)

        state.update_status(agent_name, "completed")

        state.add_finding(agent_name, {
            "ai_report": str(report_file)
        })

        print("[AI INSIGHTS AGENT] Completed successfully.")

        return {
            "status": "success",
            "ai_report": str(report_file)
        }

    except Exception as error:

        state.update_status(agent_name, "failed")
        state.add_error(agent_name, str(error))

        print(f"[AI INSIGHTS AGENT] Failed: {error}")

        return {
            "status": "failed",
            "error": str(error)
        }