
import json

from openai import OpenAI
from dotenv import load_dotenv

from src.agent_tools import AVAILABLE_TOOLS
from src.tool_schemas import TOOLS


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

load_dotenv()

client = OpenAI()

MODEL_NAME = "gpt-4o-mini"
MAX_TOOL_CALLS = 5


INSTRUCTIONS = """
You are an autonomous Business Intelligence Analyst.

You have access to approved Python tools that retrieve
business information from Excel reports.

Your responsibilities:

1. Understand the user's business question.
2. Select the appropriate tools.
3. Use multiple tools when required.
4. Base numerical findings on tool results.
5. Never invent sales figures or business results.
6. Explain business risks and opportunities.
7. Give practical recommendations.
8. Clearly identify missing or insufficient data.
9. Use professional and simple business language.

Do not claim a tool was executed unless it was actually executed.
"""


# --------------------------------------------------
# TOOL EXECUTION
# --------------------------------------------------

def execute_tool(tool_name, arguments):

    if tool_name not in AVAILABLE_TOOLS:
        raise ValueError(f"Unauthorised tool: {tool_name}")

    if not isinstance(arguments, dict) or arguments:
        raise ValueError("Unexpected tool arguments.")

    tool_function = AVAILABLE_TOOLS[tool_name]

    result = tool_function()

    return result


# --------------------------------------------------
# AUTONOMOUS AGENT ENGINE
# --------------------------------------------------

def run_agent(question, conversation_history):

    conversation_history.append({
        "role": "user",
        "content": question
    })

    total_tool_calls = 0

    while True:

        response = client.responses.create(
            model=MODEL_NAME,
            instructions=INSTRUCTIONS,
            input=conversation_history,
            tools=TOOLS,
            tool_choice="auto",
            parallel_tool_calls=False,
            store=False
        )

        # Preserve the assistant response and tool requests.
        conversation_history.extend(response.output)

        function_calls = [
            item for item in response.output
            if item.type == "function_call"
        ]

        # Model has completed its answer.
        if not function_calls:
            return response.output_text

        for call in function_calls:

            if total_tool_calls >= MAX_TOOL_CALLS:
                conversation_history.append({
                    "type": "function_call_output",
                    "call_id": call.call_id,
                    "output": json.dumps({
                        "status": "error",
                        "error": "Maximum tool-call limit reached."
                })
                })
                break

            total_tool_calls += 1

            tool_name = call.name

            print(f"\n[AGENT] Selected tool: {tool_name}")

            try:

                arguments = json.loads(call.arguments or "{}")

                result = execute_tool(
                    tool_name,
                    arguments
                )

                tool_result = {
                    "status": "success",
                    "data": result
                }

                print(f"[AGENT] {tool_name} executed successfully.")

            except Exception as error:

                tool_result = {
                    "status": "error",
                    "error": str(error)
                }

                print(f"[AGENT] Tool execution failed: {error}")

            conversation_history.append({
                "type": "function_call_output",
                "call_id": call.call_id,
                "output": json.dumps(
                    tool_result,
                    default=str
                )
            })


# --------------------------------------------------
# CHAT INTERFACE
# --------------------------------------------------

def main():

    print("\n" + "=" * 60)
    print("MONTHLY EXCEL REPORTING - AUTONOMOUS AI AGENT")
    print("=" * 60)

    print("\nModel:", MODEL_NAME)
    print("Available tools:", len(AVAILABLE_TOOLS))

    print("\nAsk your business questions.")
    print("Type 'clear' to reset conversation.")
    print("Type 'exit' to stop.")

    conversation_history = []

    while True:

        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("\nAgent stopped.")
            break

        if question.lower() == "clear":
            conversation_history.clear()
            print("\nConversation cleared.")
            continue

        if not question:
            continue

        try:

            print("\n[AGENT] Analysing your question...")

            answer = run_agent(
                question,
                conversation_history
            )

            print("\nAI Agent:")
            print(answer)

            print("\n" + "-" * 60)

        except Exception as error:

            print(f"\nAgent error: {error}")


if __name__ == "__main__":
    main()
