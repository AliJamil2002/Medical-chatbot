from sentence_transformers import CrossEncoder
from langchain_core.documents import Document


class Reranker:

    def __init__(
        self,
        model_name="cross-encoder/ms-marco-MiniLM-L-6-v2"
    ):

        self.model = CrossEncoder(
            model_name,
            device="cpu"
        )

    def rerank(
        self,
        query: str,
        documents: list[Document],
        top_n: int = 5
    ) -> list[Document]:

        if not documents:
            return []

        # Create query-document pairs
        pairs = [
            (query, doc.page_content)
            for doc in documents
        ]

        # Calculate relevance scores
        scores = self.model.predict(
            pairs,
            batch_size=16,
            show_progress_bar=False
        )

        # Attach scores to documents
        scored_documents = []

        for doc, score in zip(documents, scores):

            new_doc = Document(
                page_content=doc.page_content,
                metadata={
                    **doc.metadata,
                    "rerank_score": float(score)
                }
            )

            scored_documents.append(new_doc)

        # Sort by relevance score
        scored_documents.sort(
            key=lambda x: x.metadata["rerank_score"],
            reverse=True
        )

        # Return top N documents
        return scored_documents[:top_n]


# Initialize reranker
reranker = Reranker()


def rerank_documents(
    query: str,
    documents: list[Document],
    top_n: int = 5
):

    return reranker.rerank(
        query=query,
        documents=documents,
        top_n=top_n
    )