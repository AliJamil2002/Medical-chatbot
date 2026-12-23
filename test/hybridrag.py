from time import perf_counter

from ragess.vectorsearch import get_vector_store
from ragess.bm25 import create_bm25_retriever
from ragess.hybrid import create_hybrid_retriever
from ingestion.embed import load_embeddings
from ingestion.loader import load_multiple_pdfs


def print_results(title, results):
    print(f"\n========== {title} ==========")

    for i, doc in enumerate(results, 1):
        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Content:", doc.page_content[:200])


def test_hybrid_rag():

    # 1. Load PDFs
    documents = load_multiple_pdfs("data")

    print("Total document chunks:", len(documents))

    sources = {
        doc.metadata.get("source")
        for doc in documents
    }

    print("Total PDF sources:", len(sources))

    assert len(sources) == 7, (
        f"Expected 7 PDFs, found {len(sources)}"
    )

    query = "What are the different types of insulin?"

    # 2. Initialize Qdrant
    embed = load_embeddings()
    vector_store = get_vector_store(embed)

    # 3. Dense Retrieval
    dense_retriever = vector_store.as_retriever(
        search_kwargs={"k": 5}
    )

    start = perf_counter()
    dense_results = dense_retriever.invoke(query)
    dense_time = perf_counter() - start

    print_results("DENSE RETRIEVAL", dense_results)

    # 4. BM25 Retrieval
    bm25_retriever = create_bm25_retriever(
        documents,
        k=5
    )

    start = perf_counter()
    bm25_results = bm25_retriever.invoke(query)
    bm25_time = perf_counter() - start

    print_results("BM25 RETRIEVAL", bm25_results)

    # 5. Hybrid Retrieval
    hybrid_retriever = create_hybrid_retriever(
        documents=documents
    )

    start = perf_counter()
    hybrid_results = hybrid_retriever.invoke(query)
    hybrid_time = perf_counter() - start

    print_results("HYBRID RETRIEVAL", hybrid_results)

    # 6. Source Filtering
    selected_source = documents[0].metadata.get("source")

    filtered_retriever = create_hybrid_retriever(
        documents=documents,
        source=selected_source
    )

    start = perf_counter()
    filtered_results = filtered_retriever.invoke(query)
    filter_time = perf_counter() - start

    print_results(
        "HYBRID + SOURCE FILTERING",
        filtered_results
    )

    assert all(
        doc.metadata.get("source") == selected_source
        for doc in filtered_results
    ), "Source filtering failed!"

    # 7. Source + Page Filtering
    selected_doc = next(
        doc for doc in documents
        if doc.metadata.get("source") == selected_source
    )

    selected_page = selected_doc.metadata.get("page")

    page_retriever = create_hybrid_retriever(
        documents=documents,
        source=selected_source,
        page=selected_page
    )

    start = perf_counter()
    page_results = page_retriever.invoke(query)
    page_time = perf_counter() - start

    print_results(
        "HYBRID + SOURCE + PAGE FILTERING",
        page_results
    )

    assert all(
        doc.metadata.get("source") == selected_source
        and doc.metadata.get("page") == selected_page
        for doc in page_results
    ), "Source + page filtering failed!"

    # 8. Execution Summary
    print("\n========== EXECUTION SUMMARY ==========")

    print("Dense time:", round(dense_time, 3), "seconds")
    print("BM25 time:", round(bm25_time, 3), "seconds")
    print("Hybrid time:", round(hybrid_time, 3), "seconds")
    print("Source filter time:", round(filter_time, 3), "seconds")
    print("Page filter time:", round(page_time, 3), "seconds")

    print("\nResult counts:")
    print("Dense:", len(dense_results))
    print("BM25:", len(bm25_results))
    print("Hybrid:", len(hybrid_results))
    print("Source filtered:", len(filtered_results))
    print("Page filtered:", len(page_results))

    print("\nALL TESTS COMPLETED!")


if __name__ == "__main__":
    test_hybrid_rag()