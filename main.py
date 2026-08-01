
from agents.research_agent import ResearchAgent

def run(topic: str):
    agent = ResearchAgent()
    return agent.research(topic)

if __name__ == "__main__":
    topic = input("Enter a research topic: ").strip()

    if not topic:
        print("Topic cannot be empty.")
    else:
        result = run(topic)
        print("\n===== SUMMARY =====\n")
        print(result["summary"])
