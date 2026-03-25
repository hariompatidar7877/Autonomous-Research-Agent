from tavily import TavilyClient
from config.settings import settings


class TavilySearchTool:

    def __init__(self):
        self.client = TavilyClient(api_key=settings.TAVILY_API_KEY)

    def search(self, query: str):

        response = self.client.search(
            query=query,
            search_depth="advanced",
            max_results=5
        )

        results = []

        for r in response["results"]:
            results.append(r["content"])

        return results