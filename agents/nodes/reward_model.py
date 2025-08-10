# agents/nodes/reward_model.py

import os
from langchain_groq import ChatGroq
import re

def reward_model(state):
    """
    Evaluates the quality of the rewritten text using a reward model (LLM).

    Args:
        state (dict): The current state of the graph.

    Returns:
        dict: A dictionary containing the reward score.
    """
    print("--- Reward Model Evaluation ---")
    rewritten_text = state.get('rewritten_text', '')
    if not rewritten_text or rewritten_text.startswith("Error"):
        return {"reward_score": 0}

    try:
        llm = ChatGroq(
            api_key=os.getenv("GROQ_API_KEY"),
            model='llama-3.1-8b-instant'
        )
        prompt = f"""
        You are an expert literary critic. On a scale of 1 to 10, where 1 is poor and 10 is excellent, please rate the following book chapter for its overall quality, considering factors like clarity, engagement, style, and coherence.

        Please provide only a single integer number as your rating.

        Chapter Content:
        ---
        {rewritten_text}
        ---

        Your rating (1-10):
        """
        rating_response = llm.invoke(prompt).content.strip()
        match = re.search(r'\d+', rating_response)
        if match:
            score = int(match.group(0))
        else:
            score = 0
        score = max(1, min(10, score)) # Ensure score is between 1 and 10
        return {"reward_score": score}
    except Exception as e:
        print(f"Error during reward evaluation: {e}")
        return {"reward_score": 0}
