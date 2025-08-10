from typing import TypedDict, Optional, Literal

class BookState(TypedDict, total=False):
    url: str
    original_text: str
    paper_title: str
    paper_authors: str
    paper_abstract: str
    publication_date: str
    doi: str
    rewritten_text: str
    review_score: int
    decision: Literal["proceed", "review"]
    human_review: Literal["yes", "no"]
    summarized_text: str
    final_version_saved: bool
    final_version_path: str
    rewrite_attempts: int       
    