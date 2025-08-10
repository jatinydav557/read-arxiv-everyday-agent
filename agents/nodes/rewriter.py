import os
from langchain_groq import ChatGroq

def rewrite_paper_content(state):
    """
    Rewrites sections of a research paper for clarity and conciseness.

    Args:
        state (dict): The current state of the graph.

    Returns:
        dict: A dictionary containing the rewritten content.
    """
    print("--- Rewriting Paper Content ---")
    text_to_rewrite = state.get('original_text', '')

    if not text_to_rewrite or text_to_rewrite.startswith("Failed") or text_to_rewrite.startswith("No substantial text"):
        return {"rewritten_text": "No valid content to rewrite."}

    try:
        llm = ChatGroq(
            api_key=os.getenv("GROQ_API_KEY"),
            model='openai/gpt-oss-20b'
        )
        prompt = f"""Rewrite the following text to be easily understandable by a beginner AI student. 
        Focus on clarity and simplicity, while preserving the core meaning.

        Text to rewrite:
        ---
        {text_to_rewrite}
        ---
        """
        rewritten = llm.invoke(prompt)
        return {"rewritten_text": rewritten.content, "rewrite_attempts": state.get('rewrite_attempts', 0) + 1}
    except Exception as e:
        return {"rewritten_text": f"Error during rewriting: {str(e)}", "rewrite_attempts": state.get('rewrite_attempts', 0) + 1}