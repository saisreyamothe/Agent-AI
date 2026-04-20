from langchain_community.tools import DuckDuckGoSearchRun
Search_tools = DuckDuckGoSearchRun()
def get_tools():
    """
    Returns a list of tools available to the agent.
    DuckDuckGo allows free web searching without an API key.
    """
    return [Search_tools]
