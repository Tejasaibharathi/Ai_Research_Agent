"""
config.py

Central configuration file for the AI Research Agent.
"""

from __future__ import annotations

import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. "
        "Please create a .env file and add your API key."
    )

MODEL_NAME = os.getenv("MODEL_NAME", "gemini-2.5-flash")

TEMPERATURE = float(os.getenv("TEMPERATURE", "0.3"))
MAX_OUTPUT_TOKENS = 2048
TOP_P = 0.9
TOP_K = 40

MAX_SEARCH_RESULTS = int(os.getenv("MAX_SEARCH_RESULTS", "5"))
REQUEST_TIMEOUT = 15

USER_AGENT = (
    "Mozilla/5.0 "
    "(Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 "
    "(KHTML, like Gecko) "
    "Chrome/138.0 Safari/537.36"
)

REPORT_FOLDER = "reports"
PDF_FILE_NAME = "research_report.pdf"
MARKDOWN_FILE_NAME = "research_report.md"

PAGE_TITLE = "AI Research Agent"
PAGE_ICON = "🤖"
LAYOUT = "wide"

SYSTEM_ROLE = (
    "You are an expert AI Research Assistant. "
    "Analyze multiple sources, remove duplicates, "
    "summarize clearly, and produce factual responses."
)

def print_configuration() -> None:
    print("\n========== Configuration ==========")
    print(f"Model              : {MODEL_NAME}")
    print(f"Temperature        : {TEMPERATURE}")
    print(f"Search Results     : {MAX_SEARCH_RESULTS}")
    print(f"Report Folder      : {REPORT_FOLDER}")
    print("===================================\n")
