# agents.py

import os
from dotenv import load_dotenv
from crewai import Agent
from tools import read_financial_document

load_dotenv()

financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="""
    Analyze financial documents accurately and provide structured insights.
    Use only the provided document data. Do not fabricate information.
    """,
    verbose=True,
    memory=True,
    backstory="You are a professional financial analyst.",
    tools=[read_financial_document],
    allow_delegation=False,
    max_iter=2
)