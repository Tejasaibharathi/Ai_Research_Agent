
from utils.search import search_web

class SearchAgent:
    """Handles web searching."""

    def search(self, topic:str):
        return search_web(topic)
