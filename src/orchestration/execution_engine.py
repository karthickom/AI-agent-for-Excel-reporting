
from src.orchestration.task_router import route_task
from src.shared.state import WorkflowState


def execute_task_plan(plan):

    state = WorkflowState()

    print("\n" + "=" * 55)
    print("EXECUTION ENGINE STARTED")
    print("=" * 55)

    execution_results = []

    for task in plan["tasks"]:

        task_name = task["task"]
        execution_type = task["execution"]

        print(f"\nExecuting: {task_name}")
        print(f"Execution type: {execution_type}")

        try:
            # Resolve the correct agent
            agent_function = route_task(task)

            # Execute the agent with shared workflow state
            result = agent_function(state)

            execution_results.append({
                "task": task_name,
                "execution": execution_type,
                "status": result.get("status", "unknown"),
                "result": result
            })

            # Stop if the agent fails
            if result.get("status") != "success":

                print(f"\nExecution failed: {task_name}")

                return {
                    "status": "failed",
                    "failed_task": task_name,
                    "results": execution_results,
                    "state": state
                }

        except Exception as error:

            print(f"Execution error: {error}")

            execution_results.append({
                "task": task_name,
                "execution": execution_type,
                "status": "failed",
                "error": str(error)
            })

            return {
                "status": "failed",
                "failed_task": task_name,
                "results": execution_results,
                "state": state
            }

    print("\n" + "=" * 55)
    print("EXECUTION ENGINE COMPLETED")
    print("=" * 55)

    return {
        "status": "success",
        "results": execution_results,
        "state": state
    }
