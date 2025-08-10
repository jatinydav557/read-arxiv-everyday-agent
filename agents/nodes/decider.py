def decide_path(state):
    """
    Decides the next path based on the review score.

    Args:
        state (dict): The current state of the graph.

    Returns:
        dict: A dictionary containing the decision.
    """
    print("--- Deciding Path ---")
    review_score = state.get("review_score", 0)
    rewrite_attempts = state.get("rewrite_attempts", 0)

    if review_score >= 4:
        return {"decision": "proceed"}
    elif rewrite_attempts >= 2:
        return {"decision": "proceed"} # Move on if we've tried rewriting enough
    else:
        return {"decision": "review"}
