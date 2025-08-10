import os
from langchain_groq import ChatGroq

def summarize_paper(state):
    """
    Summarizes the research paper for a non-technical audience.

    Args:
        state (dict): The current state of the graph.

    Returns:
        dict: A dictionary containing the simplified summary.
    """
    print("--- Summarizing Paper ---")
    content_to_summarize = state.get('rewritten_text', '') or state.get('original_text', '')

    if not content_to_summarize or content_to_summarize.startswith("Error") or content_to_summarize.startswith("No valid"):
        return {"summarized_text": "No valid content to summarize."}

    try:
        llm = ChatGroq(
            api_key=os.getenv("GROQ_API_KEY"),
            model='openai/gpt-oss-20b'
        )
        prompt = f"""Summarize the following text for a beginner AI student. 
        Explain the key concepts in simple terms and highlight the main takeaways.

        Text to summarize:
        ---
        {content_to_summarize}
        ---
        """
        summary = llm.invoke(prompt)
        return {"summarized_text": summary.content}
    except Exception as e:
        return {"summarized_text": f"Error during summarization: {str(e)}"}