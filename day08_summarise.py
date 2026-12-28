import os
from pathlib import Path
from time import perf_counter

os.environ.setdefault("USER_AGENT", "StudyBuddy/0.1")

from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader

from studybuddy.chains import summarise_chain, summarise_docs

DATA_FOLDER = Path("data")

pdf_path = sorted(DATA_FOLDER.glob("*.pdf"))[0]
text_path = sorted(DATA_FOLDER.glob("*.txt"))[0]

pdf_docs = PyPDFLoader(str(pdf_path)).load()
web_docs = WebBaseLoader("https://en.wikipedia.org/wiki/Machine_learning").load()
text_docs = TextLoader(str(text_path), encoding="utf-8").load()

for label, docs in (
    ("PDF", pdf_docs),
    ("Web page", web_docs),
    ("Text file", text_docs),
):
    print(f"{label}: {len(docs)} Documents")
    print(f"{label} first-document metadata: {docs[0].metadata}")

web_characters_used = min(8000, len(web_docs[0].page_content))
web_started = perf_counter()
web_summary = summarise_chain.invoke(
    {"text": web_docs[0].page_content[:8000]}
)
web_seconds = perf_counter() - web_started

print("\n--- Web page STUFF summary ---")
print(web_summary)
print(f"Time: {web_seconds:.2f} seconds")
print(f"Characters used: {web_characters_used}")

pdf_pages_used = min(20, len(pdf_docs))
pdf_started = perf_counter()
pdf_summary = summarise_docs(pdf_docs)
pdf_seconds = perf_counter() - pdf_started

print("\n--- PDF MAP-REDUCE summary ---")
print(pdf_summary)
print(f"Time: {pdf_seconds:.2f} seconds")
print(f"Pages used: {pdf_pages_used}")
