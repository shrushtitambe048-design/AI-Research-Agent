
from ddgs import DDGS
import requests
from bs4 import BeautifulSoup


# Tool 1: Search the web

def web_search(query):
    try:
        search_results = DDGS().text(query, max_results=5)
        results = list(search_results)

        return [
            {
                "title": item.get("title", ""),
                "url": item.get("href", ""),
                "snippet": item.get("body", "")
            }
            for item in results
        ]

    except Exception as error:
        return f"Search failed: {error}"



# Tool 2: Read a webpage
def read_webpage(url):
    try:
        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unnecessary webpage elements
        for element in soup(["script", "style", "nav", "footer"]):
            element.decompose()

        text = soup.get_text(separator=" ", strip=True)

        if not text:
            return "The webpage contains no readable text."

        return text[:8000]

    except Exception as error:
        return f"Could not read webpage: {error}"


