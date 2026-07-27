from tavily import TavilyClient

from core.config import settings


class WebSearch:

    def __init__(self):

        self.client = TavilyClient(
            api_key=settings.tavily_api_key
        )

    def search(self, query):

        response = self.client.search(

            query=query,

            search_depth="advanced",

            max_results=5

        )

        results = []

        for item in response["results"]:

            results.append(

                f"{item['title']}\n"
                f"{item['url']}\n\n"
                f"{item['content']}\n"

            )

        return "\n\n".join(results)