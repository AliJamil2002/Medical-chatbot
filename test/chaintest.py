from retriev.chain import medical_rag_chain
from ingestion.loader import load_multiple_pdfs


def test_medical_rag():

    # Step 1: Load documents
    documents = load_multiple_pdfs("data")

    print(f"Loaded documents: {len(documents)}")

    # Step 2: User question

    question = input("Ask question:")

    # Step 3: Execute complete RAG chain
    response = medical_rag_chain(question, documents)

    # Step 4: Display final answer
    print("\n========== FINAL ANSWER ==========")
    print(response)


if __name__ == "__main__":
    test_medical_rag()