from tavily import TavilyClient
from ddgs import DDGS
from app.core.settings import settings

def tavily_search(query: str, max_results: int = 5):
    tavily_api_key = settings.tavily_api_key
    if not tavily_api_key:
        raise ValueError("Tavily API key is not set")

    client = TavilyClient(api_key=tavily_api_key)
    return client.search(query=query, max_results=max_results)

def ddgs_search(query: str, max_results: int = 5):
    ddgs = DDGS()
    return list(ddgs.text(query=query, max_results=max_results))