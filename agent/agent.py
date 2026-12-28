
from tools.inspect_data import inspect_dataset
from tools.detect_issues import detect_issues

from agent.decision_maker import make_decision


def run_agent(df):

    
    print("Agent is inspecting the dataset...")

    inspection = inspect_dataset(df)

    
    print("Agent is detecting data quality issues...")

    issues = detect_issues(df)

    
    print("Agent is making decisions...")

    decision = make_decision(
        inspection,
        issues
    )

    
    result = {
        "inspection": inspection,
        "issues": issues,
        "decision": decision
    }

    return result
