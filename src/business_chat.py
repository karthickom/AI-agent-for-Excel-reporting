
import json
from pathlib import Path

import pandas as pd
from openai import OpenAI
from dotenv import load_dotenv


# --------------------------------------------------
# 1. CONFIGURATION
# --------------------------------------------------

load_dotenv()

client = OpenAI()

MODEL_NAME = "gpt-4o-mini"

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"

REQUIRED_FILES = [
    "business_kpis.xlsx",
    "product_analysis.xlsx",
    "location_analysis.xlsx",
    "monthly_analysis.xlsx"
]


# --------------------------------------------------
# 2. LOAD BUSINESS DATA
# --------------------------------------------------

def load_business_context():

    print("Loading business data...")

    missing = [
        filename
        for filename in REQUIRED_FILES
        if not (OUTPUT_DIR / filename).exists()
    ]

    if missing:
        raise FileNotFoundError(
            f"Missing files in {OUTPUT_DIR}: {', '.join(missing)}"
        )

    context = {}

    for filename in REQUIRED_FILES:

        file_path = OUTPUT_DIR / filename

        df = pd.read_excel(file_path)

        context[filename] = {
            "columns": list(df.columns),
            "total_rows": len(df),
            "records": json.loads(
                df.head(100).to_json(
                    orient="records",
                    date_format="iso"
                )
            )
        }

    print("Business data loaded successfully.")

    return json.dumps(context, indent=2, default=str)


# --------------------------------------------------
# 3. CHAT INSTRUCTIONS
# --------------------------------------------------

def create_instructions(business_context):

    return f"""
You are an experienced Business Intelligence Analyst.

You are analysing a company's monthly sales reports.

Use the following business data to answer questions:

{business_context}

Your responsibilities:

1. Answer questions using the supplied business data.
2. Analyse revenue, quantity and sales trends.
3. Identify top-performing products and locations.
4. Explain positive and negative business trends.
5. Identify potential business risks.
6. Recommend practical business improvements.
7. Never invent figures or assume missing information.
8. If data is insufficient, clearly explain the limitation.
9. Use simple professional business language.
10. Use INR when the source data indicates Indian currency.

When providing numerical findings, identify the relevant
metric and period wherever possible.
"""


# --------------------------------------------------
# 4. CHAT ENGINE
# --------------------------------------------------

def chat_with_agent(question, history, instructions):

    history.append({
        "role": "user",
        "content": question
    })

    response = client.responses.create(
        model=MODEL_NAME,
        instructions=instructions,
        input=history,
        store=False
    )

    # Preserve the complete response for follow-up questions.
    history.extend(response.output)

    return response.output_text


# --------------------------------------------------
# 5. CHAT INTERFACE
# --------------------------------------------------

def run_business_chat():

    print("\n" + "=" * 60)
    print("MONTHLY EXCEL REPORTING - AI BUSINESS CHAT AGENT")
    print("=" * 60)

    try:
        business_context = load_business_context()
        instructions = create_instructions(business_context)

    except Exception as error:
        print(f"\nData loading error: {error}")
        return

    history = []

    print("\nAI Business Agent is ready!")
    print("\nExample questions:")
    print("- What is my total revenue?")
    print("- Which product performs best?")
    print("- Compare monthly sales.")
    print("- What are the business risks?")
    print("- Suggest improvements.")

    print("\nType 'exit' to close the agent.")
    print("Type 'clear' to reset the conversation.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("\nThank you. AI Agent stopped.")
            break

        if question.lower() == "clear":
            history.clear()
            print("\nConversation history cleared.")
            continue

        if not question:
            continue

        try:

            print("\nAI Agent is thinking...")

            answer = chat_with_agent(
                question,
                history,
                instructions
            )

            print("\nAI Agent:")
            print(answer)

        except Exception as error:
            print(f"\nAPI or chat error: {error}")


# --------------------------------------------------
# 6. APPLICATION ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    run_business_chat()
