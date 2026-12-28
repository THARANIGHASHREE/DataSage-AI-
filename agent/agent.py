
from tools.inspect_data import inspect_dataset
from tools.detect_issues import detect_issues

from agent.decision_maker import make_decision


def run_agent(df):

    # STEP 1: Inspect dataset
    print("Agent is inspecting the dataset...")

    inspection = inspect_dataset(df)

    # STEP 2: Detect problems
    print("Agent is detecting data quality issues...")

    issues = detect_issues(df)

    # STEP 3: Ask LLM to make decisions
    print("Agent is making decisions...")

    decision = make_decision(
        inspection,
        issues
    )

    # STEP 4: Return the result
    result = {
        "inspection": inspection,
        "issues": issues,
        "decision": decision
    }

    return result
