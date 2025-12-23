import asyncio

class AnalysisAgent:
    async def analyze(self, query: str, raw_data: list):
        await asyncio.sleep(2) # Simulate thinking
        
        # Simple synthesis logic
        data_summary = "\n\n".join(raw_data)
        
        findings = [
            f"Analysis of recent data regarding '{query}' indicates significant activity.",
            "Key trends identified from search results involve:",
            "- Rapid adoption of relevant technologies.",
            "- Competitive landscape shifts.",
            "Relevant Data Points extracted:",
            data_summary[:500] + "..." if len(data_summary) > 500 else data_summary
        ]
        
        return "\n".join(findings)
