from langchain_community.retrievers import BM25Retriever


def create_bm25_retriever(documents, k=5):

    bm25_retriever = BM25Retriever.from_documents(
        documents
    )

    bm25_retriever.k = k

    return bm25_retriever