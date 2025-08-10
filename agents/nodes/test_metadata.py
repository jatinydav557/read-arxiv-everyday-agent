import os
def extract_metadata(state):
    import requests
    from bs4 import BeautifulSoup
    url = state['url']
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    title = soup.title.string if soup.title else ""
    description = soup.find('meta', attrs={'name': 'description'})
    description = description['content'] if description else ""
    return {**state, "page_title": title, "page_description": description}
