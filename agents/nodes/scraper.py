import requests
from bs4 import BeautifulSoup
import json

def scrape_chapter(state):
    """
    Scrapes the content from a given URL.

    Args:
        state (dict or str): The current state of the graph, which can be a dictionary
                             containing the 'url' or a string which is the URL itself.

    Returns:
        dict: A dictionary containing the original text scraped from the URL.
    """
    print("--- Scraping Content ---")
    if isinstance(state, str):
        try:
            state = json.loads(state)
            url = state.get('url')
        except json.JSONDecodeError:
            url = state
            state = {'url': url}
    else:
        url = state.get('url')

    if not url:
        return {**state, "original_text": "Failed to scrape URL: No URL provided."}

    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        for element in soup.find_all(['nav', 'header', 'footer', 'aside', 'script', 'style']):
            element.decompose()

        main_content = soup.find('div', class_='mw-parser-output') or soup.find('article') or soup.find('main') or soup.body
        text = main_content.get_text(separator=' ', strip=True) if main_content else "No main content found."
        
        # Truncate long pages
        max_chars = 20000
        if len(text) > max_chars:
            text = text[:max_chars]

        return {**state, "original_text": text}
    except requests.exceptions.RequestException as e:
        return {**state, "original_text": f"Failed to scrape URL: {str(e)}"}
    except Exception as e:
        return {**state, "original_text": f"An unexpected error occurred during scraping: {str(e)}"}