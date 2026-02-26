# main.py

from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid

from crewai import Crew, Process
from agents import financial_analyst
from task import analyze_financial_document

app = FastAPI(title="Financial Document Analyzer API")


def run_crew():
    crew = Crew(
        agents=[financial_analyst],
        tasks=[analyze_financial_document],
        process=Process.sequential,
    )
    result = crew.kickoff()
    return result


@app.get("/")
async def health_check():
    return {"status": "API is running successfully"}


@app.post("/analyze")
async def analyze_document(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    os.makedirs("data", exist_ok=True)
    file_id = str(uuid.uuid4())
    file_path = f"data/{file_id}.pdf"

    try:
        with open(file_path, "wb") as f:
            f.write(await file.read())

        analyze_financial_document.description = f"""
        Use the Financial Document Reader tool to read this file:
        {file_path}

        User Query:
        {query}

        Then:
        1. Summarize company performance
        2. Extract revenue, profit, expenses
        3. Identify risks
        4. Provide investment recommendation
        5. Return structured JSON
        """

        result = run_crew()

        return {
            "status": "success",
            "analysis": str(result)
        }

    except Exception as e:
        return {
            "status": "error",
            "message": "External API error or internal processing failure.",
            "details": str(e)
        }

    finally:
        if os.path.exists(file_path):
            os.remove(file_path)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)