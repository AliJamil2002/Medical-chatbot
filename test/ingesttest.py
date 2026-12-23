import time

from ingestion.loader import load_multiple_pdfs
from ingestion.splitter import splitter
from ingestion.embed import load_embeddings

from ragess.vectorsearch import get_vector_store
from test.chunkdup import check_duplicate_chunks

def test_ingestion():

    total_start = time.perf_counter()

    # 1. PDF Loader
    start = time.perf_counter()

    documents = load_multiple_pdfs("data")

    loader_time = time.perf_counter() - start

    print("\n========== PDF LOADER ==========")
    print("Total documents:", len(documents))
    print(f"Execution time: {loader_time:.2f} seconds")

    # 2. Text Splitter
    start = time.perf_counter()

    chunks = splitter(documents)
 
    splitter_time = time.perf_counter() - start

    print("\n========== TEXT SPLITTER ==========")
    print("Total chunks:", len(chunks))
    print(f"Execution time: {splitter_time:.2f} seconds")


# 2.1 Duplicate Detection

    check_duplicate_chunks(chunks)
    # 3. Embeddings
    start = time.perf_counter()

    embeddings = load_embeddings()

    model_load_time = time.perf_counter() - start

    print("\n========== EMBEDDINGS ==========")

    start = time.perf_counter()

    vector = embeddings.embed_query(chunks[0].page_content)

    embedding_time = time.perf_counter() - start

    print("Embedding dimensions:", len(vector))
    print(f"Model loading time: {model_load_time:.2f} seconds")
    print(f"Single query embedding time: {embedding_time:.2f} seconds")

    # 4. Qdrant Vector Store
    start = time.perf_counter()

    vector_store = get_vector_store(embeddings)

    qdrant_connection_time = time.perf_counter() - start

    print("\n========== QDRANT VECTOR STORE ==========")
    print("Qdrant connected successfully!")
    print(f"Connection time: {qdrant_connection_time:.2f} seconds")

    # 5. Store Documents
    start = time.perf_counter()

    vector_store.add_documents(chunks)

    storage_time = time.perf_counter() - start

    print("\n========== VECTOR STORAGE ==========")
    print("Documents successfully stored!")
    print(f"Storage + embedding time: {storage_time:.2f} seconds")

    # 6. Similarity Search
    start = time.perf_counter()

    query = "What are the symptoms and treatment of diabetes?"

    results = vector_store.similarity_search(
        query=query,
        k=5
    )

    search_time = time.perf_counter() - start

    print("\n========== SIMILARITY SEARCH ==========")
    print(f"Search time: {search_time:.2f} seconds")

    for index, doc in enumerate(results, start=1):
        print(f"\nResult {index}:")
        print("Content:", doc.page_content[:300])
        print("Metadata:", doc.metadata)

    # Total execution time
    total_time = time.perf_counter() - total_start

    print("\n========== PERFORMANCE SUMMARY ==========")
    print(f"PDF Loading:       {loader_time:.2f}s")
    print(f"Text Splitting:    {splitter_time:.2f}s")
    print(f"Model Loading:     {model_load_time:.2f}s")
    print(f"Query Embedding:   {embedding_time:.2f}s")
    print(f"Qdrant Connection: {qdrant_connection_time:.2f}s")
    print(f"Storage + Embed:   {storage_time:.2f}s")
    print(f"Similarity Search: {search_time:.2f}s")
    print("-----------------------------------------")
    print(f"TOTAL TIME:        {total_time:.2f}s")


if __name__ == "__main__":
    test_ingestion()