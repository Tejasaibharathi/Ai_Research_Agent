
from datetime import datetime

def format_report(topic: str, summary: str, sources: list[str]) -> str:
    report = [
        f"# AI Research Report",
        f"\n**Topic:** {topic}",
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n",
        "## Summary",
        summary,
        "\n## References"
    ]

    for src in sources:
        if src:
            report.append(f"- {src}")

    return "\n".join(report)
