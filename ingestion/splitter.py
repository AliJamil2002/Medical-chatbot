from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import settings
from ingestion.deduplicated import remove_duplicate_chunks


def splitter(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
    )

    chunks = text_splitter.split_documents(documents)
    return remove_duplicate_chunks(chunks)