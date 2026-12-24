
from src.agents.ingestion_agent import run_ingestion_agent
from src.agents.data_quality_agent import run_data_quality_agent
from src.agents.analytics_agent import run_analytics_agent
from src.agents.ai_insights_agent import run_ai_insights_agent
from src.agents.reporting_agent import run_reporting_agent


AGENT_REGISTRY = {
    "ingestion": run_ingestion_agent,
    "data_quality": run_data_quality_agent,
    "analytics": run_analytics_agent,
    "ai_insights": run_ai_insights_agent,
    "reporting": run_reporting_agent
}


def route_task(task):

    agent_name = task["agent"]

    agent_function = AGENT_REGISTRY.get(agent_name)

    if agent_function is None:
        raise ValueError(
            f"Unknown agent: {agent_name}"
        )

    return agent_function
