def human_review(state):
    """
    Simulates a human review process.

    Args:
        state (dict): The current state of the graph.

    Returns:
        dict: A dictionary indicating the human review outcome.
    """
    print("--- Human Review ---")
    human_review_outcome = str(state.get("human_review", "no")).strip().lower()
    return {"human_review": human_review_outcome} 