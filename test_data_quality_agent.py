
from src.agents.data_quality_agent import run_data_quality_agent
from src.shared.state import WorkflowState


if __name__ == "__main__":

    state = WorkflowState()

    result = run_data_quality_agent(state)

    print("\n" + "=" * 50)
    print("DATA QUALITY AGENT TEST")
    print("=" * 50)

    print("Result:", result)
    print("Agent status:", state.agent_status)
    print("Cleaned data:", state.cleaned_data)
    print("Exception report:", state.exception_report)
    print("Errors:", state.errors)
