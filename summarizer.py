
from google import genai
from config import GEMINI_API_KEY, MODEL_NAME

class Summarizer:
    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def generate(self, prompt:str)->str:
        response=self.client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )
        return getattr(response,"text","")

    def summarize(self, topic:str, context:str)->str:
        prompt=f"""
You are an AI Research Assistant.

Topic:
{topic}

Research Data:
{context}

Create:
1. Executive Summary
2. Key Findings
3. Detailed Analysis
4. Conclusion
5. References (if available)
"""
        return self.generate(prompt)
