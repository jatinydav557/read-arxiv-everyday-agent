import os
from langchain_groq import ChatGroq
import re

def review_paper_content(state):
    """
    Reviews the rewritten research paper content and assigns a score.

    Args:
        state (dict): The current state of the graph.

    Returns:
        dict: A dictionary containing the review score.
    """
    print("--- Reviewing Paper Content ---")
    rewritten_content = state.get('rewritten_text', '')
    if not rewritten_content or rewritten_content.startswith("Error") or rewritten_content.startswith("No valid"):
        return {"review_score": 0}

    try:
        llm = ChatGroq(
            api_key=os.getenv("GROQ_API_KEY"),
            model='llama-3.1-8b-instant'
        )
        prompt = f"""You are a peer reviewer. Rate the following text on a scale of 1 to 5 for its clarity and simplicity for a beginner AI student.

        Text:
        {rewritten_content}

        Respond with only a single number (the score)."""
        review_score_str = llm.invoke(prompt).content.strip()
        match = re.search(r'\d+', review_score_str)
        review_score = int(match.group(0)) if match else 0
        return {"review_score": review_score}
    except Exception as e:
        print(f"Error during review: {e}")
        return {"review_score": 0}