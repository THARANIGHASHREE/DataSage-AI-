
import os
import json

from google import genai
from agent.prompts import create_prompt


ALLOWED_TOOLS = [
    "remove_duplicates",
    "fill_missing_numeric",
    "fill_missing_text",
    "standardize_text"
]


def fallback_decision(inspection, issues):

    actions = []

    if inspection["duplicate_rows"] > 0:
        actions.append({
            "tool": "remove_duplicates",
            "reason": "Duplicate rows were found."
        })

    numeric_types = ["int64", "float64", "Int64", "Float64"]
    text_types = ["object", "string"]

    for column, count in inspection["missing_values"].items():

        if count > 0:

            dtype = inspection["column_types"][column]

            if dtype in numeric_types:
                actions.append({
                    "tool": "fill_missing_numeric",
                    "reason": f"{column} contains missing numerical values."
                })

            elif dtype in text_types:
                actions.append({
                    "tool": "fill_missing_text",
                    "reason": f"{column} contains missing text values."
                })

    if any("extra spaces" in issue.lower() for issue in issues):
        actions.append({
            "tool": "standardize_text",
            "reason": "Inconsistent text spacing was detected."
        })

    return {
        "explanation": "Cleaning recommendations generated using dataset inspection.",
        "actions": actions,
        "source": "Rule-based decision"
    }


def make_decision(inspection, issues):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return fallback_decision(inspection, issues)

    try:

        client = genai.Client(api_key=api_key)

        prompt = create_prompt(inspection, issues)

        response = client.models.generate_content(
            model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
            contents=prompt,
            config={
                "response_mime_type": "application/json"
            }
        )

        result = json.loads(response.text)

        valid_actions = []

        for action in result.get("actions", []):

            tool = action.get("tool")

            if tool in ALLOWED_TOOLS:

                valid_actions.append({
                    "tool": tool,
                    "reason": str(
                        action.get("reason", "Recommended by Gemini")
                    )
                })

        return {
            "explanation": result.get(
                "explanation", "Analysis completed."
            ),
            "actions": valid_actions,
            "source": "Gemini AI"
        }

    except Exception as error:

        result = fallback_decision(inspection, issues)

        result["explanation"] = (
            "Gemini AI unavailable. Using rule-based decision. "
            + str(error)
        )

        return result
