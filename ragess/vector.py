from qdrant_client import QdrantClient
from config import settings


def get_qdrant_client():

    client = QdrantClient(
        url=settings.qdrant_url
    )

    return client