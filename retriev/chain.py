from ragess.reranker import rerank_documents
from retriev.response import generate_response
from langfuse import observe

@observe(name="medical-rag-chain")
def medical_rag_chain(question, retriever):

    # Hybrid Retrieval
    retrieved_docs = retriever.invoke(question)

    print(f"Retrieved Documents: {len(retrieved_docs)}")

    # Reranking
    reranked_docs = rerank_documents(
        question,
        retrieved_docs
    )

    print(f"Reranked Documents: {len(reranked_docs)}")

    # Generate Answer
    answer = generate_response(
        question,
        reranked_docs
    )

    # Extract Sources
    sources = []

    for doc in reranked_docs:

        sources.append({
            "source": doc.metadata.get("source", "Unknown"),
            "page": doc.metadata.get("page", "Unknown")
        })

    contexts = [

        doc.page_content

        for doc in reranked_docs

    ]

    return {

        "answer": answer,

        "sources": sources,

        "contexts": contexts

    }