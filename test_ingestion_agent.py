
from src.agents.ingestion_agent import run_ingestion_agent
from src.shared.state import WorkflowState


if __name__ == "__main__":

    state = WorkflowState()

    result = run_ingestion_agent(state)

    print("\n" + "=" * 50)
    print("INGESTION AGENT TEST")
    print("=" * 50)

    print("Result:", result)

    print("Agent status:", state.agent_status)

    print("Consolidated file:", state.consolidated_data)

    print("Errors:", state.errors)
