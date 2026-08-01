
"""Prompt templates for the AI Research Agent."""

SYSTEM_PROMPT = """
You are an expert AI Research Assistant.

Rules:
- Use only the supplied search results.
- Do not fabricate facts.
- Produce a clear, structured report.
- Mention uncertainty when evidence is insufficient.
"""

REPORT_TEMPLATE = """
Topic:
{topic}

Context:
{context}

Generate a report with:
1. Executive Summary
2. Key Findings
3. Detailed Analysis
4. Conclusion
5. References
"""
