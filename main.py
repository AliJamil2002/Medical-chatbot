from contextlib import asynccontextmanager
from fastapi import FastAPI

from api.router import router
from ingestion.loader import load_multiple_pdfs
from ragess.hybrid import create_hybrid_retriever
from observability.langfuse_client import langfuse

@asynccontextmanager
async def lifespan(app: FastAPI):

    print("Initializing Medical RAG...")

    # Load documents once
    documents = load_multiple_pdfs("data")

    # Initialize hybrid retriever once
    retriever = create_hybrid_retriever(documents)

    # Store retriever
    app.state.retriever = retriever

    print("Medical RAG initialized successfully")

    yield

    print("Shutting down Medical RAG...")
    langfuse.flush()

    print("Langfuse traces flushed successfully")

app = FastAPI(
    title="Medical RAG API",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def home():
    return {"message": "Medical RAG API is running"}


app.include_router(router, prefix="/api", tags=["Medical RAG API"])