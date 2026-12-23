from functools import lru_cache
from pathlib import Path

from langchain_classic.retrievers import EnsembleRetriever
from langfuse import observe

from ragess.vectorsearch import get_vector_store
from ragess.bm25 import create_bm25_retriever
from ragess.matadatafilter import build_metadata_filter
from ingestion.embed import load_embeddings


@lru_cache(maxsize=1)
def _vector_store():
    return get_vector_store(load_embeddings())


@observe(name="hybrid-retrieval")
def create_hybrid_retriever(documents, source=None, page=None, k=5):

    if source is not None:
        source = Path(source).name

    metadata_filter = build_metadata_filter(source=source, page=page)

    dense_retriever = _vector_store().as_retriever(
        search_kwargs={"k": k, "filter": metadata_filter}
    )

    filtered_documents = [
        doc for doc in documents
        if (source is None or Path(doc.metadata.get("source", "")).name == source)
        and (page is None or doc.metadata.get("page") == page)
    ]

    if not filtered_documents:
        print(f"WARNING: no BM25 docs for source={source}, page={page}. Dense only.")
        return dense_retriever

    bm25_retriever = create_bm25_retriever(filtered_documents, k=k)

    return EnsembleRetriever(
        retrievers=[dense_retriever, bm25_retriever],
        weights=[0.5, 0.5],
    )