
from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from ddgs import DDGS


# Define the search input
class SearchInput(BaseModel):
    query: str = Field(
        ...,
        description="The topic or question to search on the internet."
    )


# Create our custom search tool
class DuckDuckGoSearchTool(BaseTool):

    name: str = "DuckDuckGo Internet Search"

    description: str = (
        "Search the internet using DuckDuckGo. "
        "Use this tool to find reliable information, "
        "facts, research, and source URLs about a topic."
    )

    args_schema: Type[BaseModel] = SearchInput

    def _run(self, query: str) -> str:

        try:
            results = DDGS().text(
                query,
                max_results=6,
                backend="duckduckgo"
            )

            if not results:
                return "No search results were found."

            formatted_results = []

            for i, result in enumerate(results, start=1):

                title = result.get("title", "No title")
                url = result.get("href", "")
                body = result.get("body", "No description")

                formatted_results.append(
                    f"""
                    Source {i}
                    Title: {title}
                    URL: {url}
                    Information: {body}
                    """
                )

            return "\n".join(formatted_results)

        except Exception as e:
            return f"Search error: {str(e)}"
