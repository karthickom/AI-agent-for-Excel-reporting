
from src.agents.analytics_agent import run_analytics_agent
from src.shared.state import WorkflowState


if __name__ == "__main__":

    state = WorkflowState()

    result = run_analytics_agent(state)

    print("\n" + "=" * 50)
    print("ANALYTICS AGENT TEST")
    print("=" * 50)

    print("Result:", result)

    print("Agent status:", state.agent_status)

    print("Analytics outputs:", state.analytics_outputs)

    print("Errors:", state.errors)
