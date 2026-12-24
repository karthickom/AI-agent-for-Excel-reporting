from src.orchestration.task_planner import create_task_plan

requests = [
    "Calculate monthly sales",
    "Explain why sales declined",
    "Generate this month's management report",
    "Analyse sales and recommend improvements"
]

for request in requests:

    print("\nUSER REQUEST:", request)

    plan = create_task_plan(request)

    for task in plan["tasks"]:
        print(
            task["task"],
            "| Agent:", task["agent"],
            "| Execution:", task["execution"]
        )