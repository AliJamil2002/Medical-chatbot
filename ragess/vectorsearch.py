from langchain_qdrant import QdrantVectorStore
from qdrant_client.models import VectorParams, Distance


from ragess.vector import get_qdrant_client
from config import settings


def get_vector_store(embeddings):

    client = get_qdrant_client()

    # Check whether collection exists
    if not client.collection_exists(
        collection_name=settings.qdrant_collection_name
    ):

        # Determine embedding dimensions
        vector = embeddings.embed_query("test")
        vector_size = len(vector)

        # Create collection
        client.create_collection(
            collection_name=settings.qdrant_collection_name,
            vectors_config=VectorParams(
                size=vector_size,
                distance=Distance.COSINE
            )
        )

        print("Qdrant collection created successfully!")

    # Initialize LangChain Vector Store
    vector_store = QdrantVectorStore(
        client=client,
        collection_name=settings.qdrant_collection_name,
        embedding=embeddings
    )
    
    return vector_store