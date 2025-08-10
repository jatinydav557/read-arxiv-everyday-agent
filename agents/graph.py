# graph/graph_builder.py
from langgraph.graph import StateGraph, END
from agents.nodes.scraper import scrape_chapter
from agents.nodes.rewriter import rewrite_paper_content
from agents.nodes.reviewer import review_paper_content
from agents.nodes.decider import decide_path
from agents.nodes.hitl_review import human_review
from agents.nodes.metadata_extractor import extract_paper_metadata
from agents.nodes.summarizer import summarize_paper
from agents.nodes.save_version import save_version
from agents.state import BookState

# 2. Build the graph
def build_graph():
    workflow = StateGraph(BookState)

    # Step nodes
    workflow.add_node("Scrapping...", scrape_chapter)
    workflow.add_node("metadata", extract_paper_metadata)
    workflow.add_node("rewrite", rewrite_paper_content)
    workflow.add_node("review", review_paper_content)
    workflow.add_node("decider", decide_path)
    workflow.add_node("Human review", human_review)
    workflow.add_node("summarize", summarize_paper)
    workflow.add_node("Save version", save_version)

    # Edges (Basic Flow)
    workflow.set_entry_point("Scrapping...")
    workflow.add_edge("Scrapping...", "metadata")
    workflow.add_edge("metadata", "rewrite")
    workflow.add_edge("rewrite", "review")
    workflow.add_edge("review", "decider")

    # Decider Paths
    workflow.add_conditional_edges(
        "decider",
        lambda state: state["decision"],
        {
            "proceed": "summarize",
            "review": "Human review"
        }
    )

    # Human review path
    workflow.add_conditional_edges(
        "Human review",
        lambda state: state["human_review"],
        {
            "yes": "summarize",
            "no": "rewrite"
        }
    )

    # Final path
    workflow.add_edge("summarize", "Save version")
    workflow.add_edge("Save version", END)


    return workflow.compile()