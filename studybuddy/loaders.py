from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document


def load_all(folder: str = "data") -> list[Document]:
    """Load PDF pages and UTF-8 text files from a folder, ordered by filename."""
    documents = []
    for path in sorted(Path(folder).iterdir(), key=lambda item: item.name):
        if not path.is_file():
            continue
        if path.suffix.lower() == ".pdf":
            documents.extend(PyPDFLoader(str(path)).load())
        elif path.suffix.lower() == ".txt":
            documents.extend(TextLoader(str(path), encoding="utf-8").load())
    return documents
