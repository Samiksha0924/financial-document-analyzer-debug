# AI Financial Document Analyzer (Debug Assignment Submission)

## Project Overview

This project is a Financial Document Analyzer API built using:

- FastAPI
- CrewAI (v0.130.0)
- LangChain
- OpenAI API
- Python 3.10+

The objective of this assignment was to:

- Fix deterministic bugs in the given project
- Resolve dependency and version conflicts
- Fix CrewAI integration errors
- Correct tool validation issues
- Improve prompt structure
- Deliver a working backend API

The system allows users to upload a financial PDF and receive structured AI-based analysis.

---

## Bugs Identified & Fixed

1. LLM Import Issue  
   - Removed unsupported `LLM` import from crewai

2. Missing OpenAI Module  
   - Installed openai dependency
   - Configured environment variable properly

3. Tool Validation Error  
   - Fixed incorrect tool definition
   - Ensured compatibility with installed CrewAI version

4. Crew.kickoff() Errors  
   - Fixed incorrect argument passing
   - Updated execution logic based on crewai==0.130.0

5. Indentation & Runtime Errors  
   - Corrected Python indentation
   - Improved exception handling

6. Prompt Improvements  
   - Removed hallucination-prone instructions
   - Enforced structured financial analysis
   - Ensured document-grounded responses

---

## Project Structure

financial-document-analyzer-debug/

- main.py  
- agents.py  
- task.py  
- tools.py  
- requirements.txt  
- README.md  
- .env.example  

---

## Setup Instructions

Step 1: Clone the Repository

git clone <your-github-link>
cd financial-document-analyzer-debug

---

Step 2: Create Virtual Environment

Windows:

python -m venv venv
venv\Scripts\activate

Mac/Linux:

python3 -m venv venv
source venv/bin/activate

---

Step 3: Install Dependencies

pip install -r requirements.txt

---

Step 4: Create Environment File

Create a file named `.env` in the root folder.

Add:

OPENAI_API_KEY=your_openai_api_key_here

Note:
A valid OpenAI API key with billing enabled is required.

---

Step 5: Run the Server

uvicorn main:app --reload

Server runs at:

http://127.0.0.1:8000

API Docs available at:

http://127.0.0.1:8000/docs

---

## API Endpoints

GET /

Returns:

{
  "status": "API is running successfully"
}

---

POST /analyze

Upload:
- PDF file
- Optional query (form field)

Returns:
- Document summary
- Financial metrics
- Risk assessment
- Investment recommendation

---

## Tech Stack

- FastAPI
- CrewAI
- LangChain
- OpenAI API
- Python

---

## Current Status

- All deterministic bugs fixed
- Dependency conflicts resolved
- Tool integration corrected
- CrewAI execution working
- FastAPI server operational
- Structured AI response output

---

## Notes

- OpenAI billing errors are external API configuration issues.
- Deployment was not required as per assignment instructions.
- The system has been verified locally and works successfully.

---

Author:
Samiksha Abdar
