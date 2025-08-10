# agents/chroma/vector_store.py

import os
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_community.embeddings import OllamaEmbeddings

def get_vector_store():
    """
    Initializes and returns a Chroma vector store for research papers.
    """
    # Ensure the chroma_db directory exists
    persist_directory = "./chroma_db"
    os.makedirs(persist_directory, exist_ok=True)

    # Initialize embeddings model using Ollama
    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    # Initialize ChromaDB client
    vector_store = Chroma(
        collection_name="research_papers", # Updated collection name
        embedding_function=embeddings,
        persist_directory=persist_directory
    )
    return vector_store

def save_content_to_vector_store(content: str, metadata: dict):
    """
    Saves research paper content and its metadata to the Chroma vector store.
    """
    vector_store = get_vector_store()
    document = Document(page_content=content, metadata=metadata)
    vector_store.add_documents([document])
    print("Research paper content and metadata saved to vector store.")
