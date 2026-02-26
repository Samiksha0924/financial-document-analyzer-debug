# tools.py

from langchain.tools import Tool
from langchain_community.document_loaders import PyPDFLoader


def read_pdf(file_path: str) -> str:
    """
    Reads and extracts text from PDF file.
    """
    loader = PyPDFLoader(file_path)
    docs = loader.load()

    full_report = ""
    for doc in docs:
        full_report += doc.page_content + "\n"

    return full_report


# Proper LangChain Tool object
read_financial_document = Tool(
    name="Financial Document Reader",
    func=read_pdf,
    description="Reads and extracts text from a financial PDF document given a file path."
)