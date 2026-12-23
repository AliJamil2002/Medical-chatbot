from ragess.reranker import rerank_documents
from langchain_core.documents import Document


def test_reranker():

    query = "What are the symptoms of diabetes?"

    documents = [

        Document(
            page_content="Diabetes symptoms include increased thirst, frequent urination and fatigue."
        ),

        Document(
            page_content="Hypertension is a condition characterized by elevated blood pressure."
        ),

        Document(
            page_content="Common symptoms of diabetes include blurred vision and increased hunger."
        ),

        Document(
            page_content="Cardiovascular disease affects the heart and blood vessels."
        ),

        Document(
            page_content="Diabetes is a metabolic disorder associated with elevated blood glucose."
        )

    ]

    results = rerank_documents(
        query=query,
        documents=documents,
        top_n=3
    )

    print("\n========== RERANKING RESULTS ==========")

    for i, doc in enumerate(results, 1):

        print(f"\nResult {i}")

        print(
            "Score:",
            doc.metadata["rerank_score"]
        )

        print(
            "Content:",
            doc.page_content
        )


if __name__ == "__main__":
    test_reranker()