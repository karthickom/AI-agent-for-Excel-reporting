from src.orchestration.task_planner import create_task_plan
from src.orchestration.task_router import route_task

request = "Analyse sales and recommend improvements"

plan = create_task_plan(request)

print("\nTASK ROUTER TEST")

for task in plan["tasks"]:

    function = route_task(task)

    print(
        f"Task: {task['task']} "
        f"| Agent: {task['agent']} "
        f"| Function: {function.__name__}"
    )