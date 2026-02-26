# task.py

from crewai import Task
from agents import financial_analyst

analyze_financial_document = Task(
    description="""
    Use the available tool to read the uploaded financial document
    using file_path: {file_path}

    Then:
    1. Summarize company performance
    2. Extract revenue, profit, expenses
    3. Identify risks
    4. Provide investment recommendation
    5. Return structured JSON

    Query: {query}
    """,
    expected_output="""
    {
        "summary": "",
        "financial_metrics": {
            "revenue": "",
            "profit": "",
            "expenses": ""
        },
        "risk_assessment": "",
        "investment_recommendation": ""
    }
    """,
    agent=financial_analyst,
    async_execution=False
)