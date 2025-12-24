from typing import Any
import os
import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient
from tavily import TavilyClient
from langchain.tools import tool
from langchain_community.utilities import SQLDatabase


client = MultiServerMCPClient(
    {
        "travel_server": {
            "transport": "streamable_http",
            "url": "https://mcp.kiwi.com"
        }
    }
)

flight_search_tools = asyncio.run(client.get_tools())


tavily_client = TavilyClient()

@tool
def web_search(query: str) -> dict[str, Any]:

    """Search the web for information"""

    return tavily_client.search(query)


db_path = os.path.join(os.path.dirname(__file__), "resources", "Chinook.db")
db = SQLDatabase.from_uri(f"sqlite:///{db_path}")

@tool
def query_playlist_db(query: str) -> str:
    """Query the database for playlist information"""

    try:
        return db.run(query)
    except Exception as e:
        return f"Error querying database: {e}"