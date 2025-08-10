# main.py

import os
from dotenv import load_dotenv
from agents.graph import build_graph
from agents.state import BookState

# Load environment variables from .env file
load_dotenv()

# Set LangGraph API key from environment variables
os.environ["LANGGRAPH_API_KEY"] = os.getenv("LANGGRAPH_API_KEY")

# Define the initial state for the graph execution
# The 'human_review' field is set here to simulate a human's decision
# without requiring interactive input during execution.
initial_state: BookState = {
    "url": "https://arxiv.org/abs/1706.03762", # Attention Is All You Need
    "original_text": "",
    "rewritten_text": "",
    "review_score": 0,
    "decision": "",
    "fast_mode": True,  # Set to "yes" or "no" to simulate human input
    "paper_title": "",
    "paper_authors": "",
    "paper_abstract": "",
    "publication_date": "",
    "doi": "",
    "summarized_text": ""
    
}

# Build the LangGraph workflow
graph = build_graph()

print("Starting LangGraph workflow for Research Paper Summarization...")

"""
Invoke the graph with a recursion limit to avoid infinite loops
if a branch keeps cycling (e.g., repeated rewrites/human review).
"""
final_state = graph.invoke(initial_state, config={"recursion_limit": 50})

print("\n✅ Workflow Completed. Final State:")
# Print the final state of the graph after execution
for key, value in final_state.items():
    # Truncate long text fields for cleaner output
    if isinstance(value, str) and len(value) > 200:
        print(f"{key}: {value[:200]}... (truncated)")
    else:
        print(f"{key}: {value}")
