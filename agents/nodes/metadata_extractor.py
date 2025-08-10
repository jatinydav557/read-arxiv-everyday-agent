import requests
from bs4 import BeautifulSoup

def extract_paper_metadata(state):
    """
    Extracts metadata from a research paper URL.

    Args:
        state (dict): The current state of the graph.

    Returns:
        dict: A dictionary containing the extracted metadata.
    """
    print("--- Extracting Metadata ---")
    url = state.get('url')
    if not url:
        return {
            "paper_title": "", "paper_authors": "", "paper_abstract": "",
            "publication_date": "", "doi": ""
        }

    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')

        title_tag = soup.find('meta', attrs={'name': 'citation_title'})
        title = title_tag['content'] if title_tag else (soup.title.string if soup.title else "")

        authors = [meta['content'] for meta in soup.find_all('meta', attrs={'name': 'citation_author'})]
        authors_str = "; ".join(authors)

        abstract_tag = soup.find('meta', attrs={'name': 'citation_abstract'})
        abstract = abstract_tag['content'] if abstract_tag else ""

        date_tag = soup.find('meta', attrs={'name': 'citation_date'})
        publication_date = date_tag['content'] if date_tag else ""

        doi_tag = soup.find('meta', attrs={'name': 'citation_doi'})
        doi = doi_tag['content'] if doi_tag else ""

        return {
            "paper_title": title,
            "paper_authors": authors_str,
            "paper_abstract": abstract,
            "publication_date": publication_date,
            "doi": doi
        }
    except Exception as e:
        return {"error_metadata": f"Error extracting metadata: {str(e)}"}
