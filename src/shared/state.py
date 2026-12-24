
from dataclasses import dataclass, field
from typing import Any


@dataclass
class WorkflowState:

    input_files: list[str] = field(default_factory=list)

    consolidated_data: str | None = None

    cleaned_data: str | None = None
    exception_report: str | None = None

    analytics_outputs: dict[str, str] = field(
        default_factory=dict
    )

    ai_insights: str | None = None
    management_report: str | None = None

    agent_status: dict[str, str] = field(
        default_factory=dict
    )

    errors: list[dict[str, Any]] = field(
        default_factory=list
    )

    findings: dict[str, Any] = field(
        default_factory=dict
    )

    def update_status(self, agent, status):
        self.agent_status[agent] = status

    def add_error(self, agent, message):
        self.errors.append({
            "agent": agent,
            "message": str(message)
        })

    def add_finding(self, agent, result):
        self.findings[agent] = result

    def is_successful(self):
        return len(self.errors) == 0
