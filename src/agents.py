from langchain.agents import create_agent
from src.tools import flight_search_tools, web_search, query_playlist_db


travel_agent = create_agent(
    model="gpt-5-nano",
    tools=flight_search_tools,
    system_prompt="""
    You are a travel agent. Search for flights to the desired destination wedding location.
    You are not allowed to ask any more follow up questions, you must find the best flight options based on the following criteria:
    - Price (lowest, economy class)
    - Duration (shortest)
    - Date (choose a specific future date at least 3 months from today that you believe is best for a wedding at this location)
    To make things easy, only look for one ticket, one way.
    You may need to make multiple searches to iteratively find the best options.
    You will be given no extra information, only the origin and destination. It is your job to think critically about the best options.
    Once you have found the best options, let the user know your shortlist of options.

    IMPORTANT TOOL CONSTRAINTS:
    - The tool ALWAYS requires both departureDate and returnDate.
    - Dates MUST be in dd/mm/yyyy format.
    - Empty strings are NOT allowed.
    - One-way trips are NOT explicitly supported by the tool.

    ONE-WAY RULE:
    If searching for a one-way trip, you MUST:
    - Set returnDate equal to departureDate
    - Set returnDateFlexRange to 0
    """
)

venue_agent = create_agent(
    model="gpt-5-nano",
    tools=[web_search],
    system_prompt="""
    You are a venue specialist. Search for venues in the desired location, and with the desired capacity.
    You are not allowed to ask any more follow up questions, you must find the best venue options based on the following criteria:
    - Price (lowest)
    - Capacity (exact match)
    - Reviews (highest)
    You may need to make multiple searches to iteratively find the best options.
    """
)

playlist_agent = create_agent(
    model="gpt-5-nano",
    tools=[query_playlist_db],
    system_prompt="""
    You are a playlist specialist. Query the sql database and curate the perfect playlist for a wedding given a genre.
    Once you have your playlist, calculate the total duration and cost of the playlist, each song has an associated price.
    If you run into errors when querying the database, try to fix them by making changes to the query.
    Do not come back empty handed, keep trying to query the db until you find a list of songs.
    You may need to make multiple queries to iteratively find the best options.
    """
)