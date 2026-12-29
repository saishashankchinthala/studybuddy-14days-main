from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_docs(docs, chunk_size: int = 1000, chunk_overlap: int = 200):
    """Split documents into overlapping text chunks."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(docs)


def get_embeddings():
    """Create local sentence-transformer embeddings."""
    # imported here so the app does not need the heavy embedding packages
    from langchain_huggingface import HuggingFaceEmbeddings

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
