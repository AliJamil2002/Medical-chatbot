from functools import lru_cache

from langchain_huggingface import HuggingFaceEmbeddings
from config import settings


@lru_cache(maxsize=1)
def load_embeddings():

    embeddings = HuggingFaceEmbeddings(
        model=settings.embedding_model, 
        model_kwargs={"device": "cpu"},

    encode_kwargs={

        "batch_size": 16,

        "normalize_embeddings": True

    }
        
       
    )

    return embeddings