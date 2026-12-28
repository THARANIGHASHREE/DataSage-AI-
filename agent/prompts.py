
def create_prompt(inspection, issues):

    prompt = f"""
    You are an AI Dataset Quality Agent.

    Your task is to analyse a dataset and suggest
    suitable data cleaning operations.

    DATASET INFORMATION:
    {inspection}

    DETECTED ISSUES:
    {issues}

    AVAILABLE TOOLS:

    1. remove_duplicates
       Removes duplicate rows.

    2. fill_missing_numeric
       Fills missing numerical values using median.

    3. fill_missing_text
       Fills missing text values using mode.

    4. standardize_text
       Removes extra spaces and standardizes text capitalization.

    RULES:

    - Recommend only relevant tools.
    - Do not invent dataset problems.
    - Use only the available tools.
    - Do not automatically remove outliers.
    - Explain your recommendations clearly.
    - The user must approve the operations.

    Return your answer in JSON format:

    {{
        "explanation": "Explain the detected problems",
        "actions": [
            {{
                "tool": "remove_duplicates",
                "reason": "Duplicate rows were detected"
            }}
        ]
    }}
    """

    return prompt
