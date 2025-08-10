import os
from agents.chroma.vector_store import save_content_to_vector_store

def save_version(state):
    """
    Saves the final version of the research paper content and metadata.

    Args:
        state (dict): The current state of the graph.

    Returns:
        dict: A dictionary indicating the success of the save operation.
    """
    print("--- Saving Final Version ---")
    final_content = state.get('summarized_text', '')
    paper_title = state.get("paper_title", "untitled_paper")

    print(f"DEBUG: save_version - Received paper_title: '{paper_title}'")
    print(f"DEBUG: save_version - Received summarized_text length: {len(final_content)}")
    print(f"DEBUG: save_version - First 100 chars of summarized_text: {final_content[:100]}")

    save_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'Final_Research_Papers'))
    os.makedirs(save_dir, exist_ok=True)
    title_for_filename = paper_title.replace(" ", "_").replace("/", "_")
    file_path = os.path.join(save_dir, f"{title_for_filename}.md")

    content_to_write = final_content
    message = "Research paper saved."

    if not final_content or final_content.startswith("Error") or final_content.startswith("No valid"):
        content_to_write = f"ERROR: No valid summarized content was provided. Original state of 'summarized_text': {final_content}"
        message = "No valid content to save, saved an error message instead."
        print(f"DEBUG: save_version received empty or invalid content. Writing error message to file: {file_path}")
        # We still want to return True for final_version_saved if we successfully write the error message
        # This helps distinguish between file write failure and content absence.

    metadata = {
        "url": state.get("url", ""),
        "paper_title": state.get("paper_title", ""),
        "paper_authors": state.get("paper_authors", ""),
        "paper_abstract": state.get("paper_abstract", ""),
        "publication_date": state.get("publication_date", ""),
        "doi": state.get("doi", ""),
    }

    try:
        # Only attempt to save to vector store if content is valid
        if not final_content.startswith("ERROR:"): # Check if it's not our error message
            save_content_to_vector_store(final_content, metadata)
            print("DEBUG: Research paper content and metadata saved to vector store.")
        else:
            print("DEBUG: Skipping vector store save due to invalid content.")


        print(f"DEBUG: Attempting to open file: {file_path} with content length: {len(content_to_write)}")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(f"# {state.get('paper_title', 'Untitled Research Paper')}\n\n")
            f.write(f"**Authors:** {state.get('paper_authors', 'N/A')}\n")
            f.write(f"**Publication Date:** {state.get('publication_date', 'N/A')}\n")
            f.write(f"**DOI:** {state.get('doi', 'N/A')}\n\n")
            f.write(content_to_write) # Write the potentially modified content
            f.flush()
            os.fsync(f.fileno()) # Ensure data is written to disk
        
        # Post-write verification
        if os.path.exists(file_path) and os.path.getsize(file_path) == 0:
            print(f"ERROR: File {file_path} was created but is 0 bytes after writing. This indicates an external issue.")
        elif not os.path.exists(file_path):
            print(f"ERROR: File {file_path} was not created at all.")
        else:
            print(f"DEBUG: File {file_path} written and flushed. Size: {os.path.getsize(file_path)} bytes.")

        return {"final_version_saved": True, "message": message, "final_version_path": file_path}
    except Exception as e:
        print(f"DEBUG: Exception during file save: {str(e)}")
        return {"final_version_saved": False, "message": f"Error saving: {str(e)}"}
