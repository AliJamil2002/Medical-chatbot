from ragess.matadatafilter import build_metadata_filter
from ragess.vectorsearch import get_vector_store
from ingestion.embed import load_embeddings
embed=load_embeddings()
vector_store = get_vector_store(embed)

query = "What are the medical recommendations?"

# Test 1: Without filter
normal_results = vector_store.similarity_search(
    query,
    k=5
)

print("\n========== WITHOUT FILTER ==========")

for doc in normal_results:
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))


# Test 2: With source filter
selected_source = normal_results[0].metadata.get("source")

metadata_filter = build_metadata_filter(
    source=selected_source
)

filtered_results = vector_store.similarity_search(
    query,
    k=5,
    filter=metadata_filter
)

print("\n========== WITH METADATA FILTER ==========")

for doc in filtered_results:
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))


# Test 3: Validate
print("\n========== VALIDATION ==========")

for doc in filtered_results:

    assert doc.metadata.get("source") == selected_source

print("SUCCESS: All results belong to the selected PDF.")