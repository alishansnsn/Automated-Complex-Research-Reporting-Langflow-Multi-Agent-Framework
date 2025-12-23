import asyncio
from backend.agents.search import SearchAgent
from backend.agents.analysis import AnalysisAgent
from backend.agents.report import ReportAgent

class Orchestrator:
    def __init__(self):
        self.search_agent = SearchAgent()
        self.analysis_agent = AnalysisAgent()
        self.report_agent = ReportAgent()

    async def run(self, query: str):
        # Phase 1: Input & Task Decomposition
        yield {"type": "log", "agent": "Orchestrator", "message": f"Received query: {query}"}
        await asyncio.sleep(1)
        
        # Decompose tasks (Simulated LLM call)
        yield {"type": "log", "agent": "Orchestrator", "message": "Decomposing query into sub-tasks..."}
        await asyncio.sleep(1)
        sub_tasks = await self.decompose_query(query)
        yield {"type": "decomposition", "tasks": sub_tasks}
        
        # Phase 2: Research Execution
        results = []
        for task in sub_tasks:
            yield {"type": "log", "agent": "Search Agent", "message": f"Executing search for: {task}"}
            search_result = await self.search_agent.search(task)
            results.append(search_result)
            yield {"type": "search_result", "task": task, "snippet": search_result[:100] + "..."}
            
        # Phase 3: Analysis & Synthesis
        yield {"type": "log", "agent": "Analysis Agent", "message": "Synthesizing findings..."}
        findings = await self.analysis_agent.analyze(query, results)
        yield {"type": "analysis", "findings": findings}
        
        # Phase 4: Final Output
        yield {"type": "log", "agent": "Report Agent", "message": "Formatting final report..."}
        final_report = await self.report_agent.generate(query, findings)
        
        yield {"type": "final_report", "content": final_report}
        yield {"type": "done"}

    async def decompose_query(self, query):
        # In a real app, this would use an LLM
        # For demo, we split by strategy or return fixed tasks for generic queries
        # Or just make up tasks based on the query keywords
        import random
        keywords = query.split()
        tasks = [
            f"Market trends for {' '.join(keywords[:3])}",
            f"Competitor analysis for {' '.join(keywords[:3])}",
            f"Recent news about {' '.join(keywords[:3])}"
        ]
        return tasks
