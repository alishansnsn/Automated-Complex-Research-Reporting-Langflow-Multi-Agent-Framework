import asyncio
from duckduckgo_search import DDGS

class SearchAgent:
    async def search(self, query: str):
        try:
            # Run in executor to avoid blocking async loop since DDGS might be sync or has sync parts
            loop = asyncio.get_event_loop()
            results = await loop.run_in_executor(None, self._run_search, query)
            if results:
                # Combine snippets
                text = "\n".join([f"{r['title']}: {r['body']}" for r in results[:2]])
                return text
            return "No results found."
        except Exception as e:
            print(f"Search failed: {e}")
            return "Simulated search result data for demonstration purposes."

    def _run_search(self, query):
        with DDGS() as ddgs:
            return list(ddgs.text(query, max_results=2))
