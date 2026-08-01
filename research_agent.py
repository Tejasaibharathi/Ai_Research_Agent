
"""
research_agent.py

Main orchestration class for the AI Research Agent.
"""

from __future__ import annotations

from typing import Dict, List

from agents.search_agent import SearchAgent
from agents.summarizer import Summarizer
from utils.formatter import format_report


class ResearchAgent:
    """
    Coordinates the research workflow:
      1. Search the web
      2. Build context
      3. Summarize with Gemini
      4. Generate a report
    """

    def __init__(self) -> None:
        self.search_agent = SearchAgent()
        self.summarizer = Summarizer()

    def _build_context(self, results: List[dict]) -> str:
        blocks = []

        for index, item in enumerate(results, start=1):
            title = item.get("title", "Untitled")
            body = item.get("body", "")
            url = item.get("url", "")

            blocks.append(
                f"""
Result {index}
Title: {title}
URL: {url}
Content:
{body}
"""
            )

        return "\n".join(blocks)

    def research(self, topic: str) -> Dict:
        """
        Perform complete research for a topic.
        """
        if not topic.strip():
            raise ValueError("Topic cannot be empty.")

        results = self.search_agent.search(topic)

        context = self._build_context(results)

        summary = self.summarizer.summarize(
            topic=topic,
            context=context
        )

        report = format_report(
            topic=topic,
            summary=summary,
            sources=[r.get("url", "") for r in results]
        )

        return {
            "topic": topic,
            "results": results,
            "summary": summary,
            "report": report
        }

    def ask_follow_up(self, question: str, report: str) -> str:
        """
        Ask a follow-up question about a generated report.
        """
        prompt = f"""
Research Report

{report}

Question:
{question}

Answer using only the information contained in the report.
"""

        return self.summarizer.generate(prompt)
