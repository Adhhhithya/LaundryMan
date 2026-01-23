def compute_reward(outcome: str) -> int:
    if outcome == "success":
        return 1
    if outcome == "minor_issue":
        return 0
    if outcome == "failure":
        return -1
    return 0
