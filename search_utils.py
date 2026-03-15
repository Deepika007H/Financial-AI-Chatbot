import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from config.config import TAVILY_API_KEY

def search_web(query, max_results=5):
    try:
        from tavily import TavilyClient
        client = TavilyClient(api_key=TAVILY_API_KEY)
        response = client.search(query, max_results=max_results)
        results = []
        for r in response.get("results", []):
            title = r.get("title", "No title")
            content = r.get("content", "No snippet")
            url = r.get("url", "")
            results.append(f"{title}\n{content}\n{url}")
        return "\n\n".join(results) if results else "No results found."
    except ImportError:
        return "Tavily not installed. Run: pip install tavily-python"
    except Exception as e:
        return f"Web search error: {str(e)}"
