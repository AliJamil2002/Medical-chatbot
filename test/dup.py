from collections import Counter

from ragess.vectorsearch import get_vector_store
from ingestion.embed import load_embeddings

vector_store = get_vector_store(load_embeddings())

client = vector_store.client

collection = vector_store.collection_name

points, next_offset = client.scroll(
    collection_name=collection,
    limit=2000,
    with_payload=True,
    with_vectors=False
)

print("Total Qdrant records:", len(points))

contents = []

for point in points:
    payload = point.payload or {}

    content = payload.get("page_content", "")

    contents.append(content.strip())

counts = Counter(contents)

duplicates = {
    content: count
    for content, count in counts.items()
    if content and count > 1
}

print("Duplicate content groups:", len(duplicates))

for content, count in duplicates.items():

    print("\nOccurrences:", count)
    print("Content:", content[:150])