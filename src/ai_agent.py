"""Create a management-level business report from Excel files using OpenAI."""

import json
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"

MODEL_NAME = "gpt-4o-mini"


def load_business_context() -> dict:
    """Load the prepared business analysis spreadsheets from the output folder."""
    filenames = {
        "kpis": "business_kpis.xlsx",
        "products": "product_analysis.xlsx",
        "locations": "location_analysis.xlsx",
        "monthly": "monthly_analysis.xlsx",
    }

    missing = [name for name in filenames.values() if not (OUTPUT_DIR / name).is_file()]
    if missing:
        raise FileNotFoundError(
            f"Missing required files in {OUTPUT_DIR}: {', '.join(missing)}"
        )

    return {
        key: pd.read_excel(OUTPUT_DIR / filename).to_dict(orient="records")
        for key, filename in filenames.items()
    }


def analyse_with_ai(context: dict) -> dict:
    """Ask OpenAI to analyse the supplied business data."""
    system_prompt = """You are an experienced business intelligence analyst.

Analyse only the business data supplied by Python.

Your responsibilities:
1. Explain the business performance.
2. Identify important trends.
3. Identify potential business risks.
4. Explain product performance.
5. Explain location performance.
6. Suggest practical business actions.

Rules:
- Never invent numbers or missing information.
- Distinguish facts from hypotheses.
- Do not claim a cause when the data only shows correlation.
- Mention limitations in the available data.
- Use Indian Rupees (INR) for financial amounts.
- Return a valid JSON object only, with this structure:
  {"executive_summary": "string", "key_findings": ["string"],
   "business_risks": ["string"], "recommendations": ["string"],
   "data_limitations": ["string"]}
"""

    user_prompt = f"""Analyse the following business information:

{json.dumps(context, indent=2, default=str)}

Prepare a concise management-level business analysis. Include an executive
summary, at most five key findings, at most three business risks, at most
three recommendations, and data limitations. Do not repeat the entire dataset.
"""

    load_dotenv(BASE_DIR / ".env")
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError(
            f"OPENAI_API_KEY is missing. Add it to {BASE_DIR / '.env'}; "
            "see .env.example."
        )

    client = OpenAI()
    response = client.responses.create(
        model=MODEL_NAME,
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        text={"format": {"type": "json_object"}},
    )
    return json.loads(response.output_text)


def save_ai_report(analysis: dict) -> Path:
    """Write the generated analysis as a readable text report."""
    report_file = OUTPUT_DIR / "ai_business_report.txt"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with report_file.open("w", encoding="utf-8") as file:
        file.write("AI BUSINESS ANALYSIS REPORT\n")
        file.write("=" * 45 + "\n\n")
        file.write("EXECUTIVE SUMMARY\n")
        file.write(f"{analysis['executive_summary']}\n\n")

        sections = {
            "KEY FINDINGS": "key_findings",
            "BUSINESS RISKS": "business_risks",
            "RECOMMENDATIONS": "recommendations",
            "DATA LIMITATIONS": "data_limitations",
        }
        for heading, key in sections.items():
            file.write(f"{heading}\n")
            file.write("-" * 35 + "\n")
            for item in analysis[key]:
                file.write(f"- {item}\n")
            file.write("\n")

    print(f"AI report saved: {report_file}")
    return report_file


def run_ai_agent() -> None:
    print("Loading business data...")
    context = load_business_context()

    print(f"Sending data to OpenAI ({MODEL_NAME})...")
    analysis = analyse_with_ai(context)

    print("\nAI BUSINESS ANALYSIS")
    print("=" * 40)
    print(analysis["executive_summary"])
    print("\nKEY FINDINGS")
    for item in analysis["key_findings"]:
        print("-", item)
    print("\nRECOMMENDATIONS")
    for item in analysis["recommendations"]:
        print("-", item)

    save_ai_report(analysis)


if __name__ == "__main__":
    run_ai_agent()
