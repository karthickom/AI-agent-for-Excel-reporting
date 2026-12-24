
def create_task_plan(user_request: str):

    request = user_request.lower()

    tasks = []

    # Determine whether data processing is required
    data_keywords = [
        "sales", "revenue", "product", "location",
        "monthly", "analyse", "analyze", "compare",
        "report", "excel", "data", "kpi"
    ]

    needs_data = any(word in request for word in data_keywords)

    if not needs_data:
        return {
            "request": user_request,
            "tasks": [],
            "message": "Request does not match a supported data workflow."
        }

    # Step 1: Offline data processing
    tasks.extend([
        {
            "task": "ingest_data",
            "agent": "ingestion",
            "execution": "offline"
        },
        {
            "task": "clean_and_validate",
            "agent": "data_quality",
            "execution": "offline"
        },
        {
            "task": "calculate_business_kpis",
            "agent": "analytics",
            "execution": "offline"
        }
    ])

    # Step 2: AI interpretation only when requested
    ai_keywords = [
        "explain", "why", "recommend",
        "suggest", "insights", "interpret",
        "reason", "strategy"
    ]

    needs_ai = any(word in request for word in ai_keywords)

    if needs_ai:
        tasks.append({
            "task": "interpret_business_performance",
            "agent": "ai_insights",
            "execution": "ai"
        })

    # Step 3: Reporting only when requested
    report_keywords = ["report", "management report", "excel report"]

    needs_report = any(word in request for word in report_keywords)

    if needs_report:
        tasks.append({
            "task": "generate_management_report",
            "agent": "reporting",
            "execution": "offline"
        })

    return {
        "request": user_request,
        "tasks": tasks,
        "message": "Task plan created successfully."
    }
