from src.orchestration.task_planner import create_task_plan
from src.orchestration.execution_engine import execute_task_plan

request = "Analyse sales and recommend improvements"

plan = create_task_plan(request)

print("\nGENERATED TASK PLAN:")
print(plan)

result = execute_task_plan(plan)

print("\nFINAL EXECUTION STATUS:")
print(result["status"])

for item in result["results"]:
    print(
        item["task"],
        "->",
        item["status"]
    )