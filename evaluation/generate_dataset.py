from json import load

import pandas as pd

from ragess.hybrid import create_hybrid_retriever
from ingestion.loader import load_multiple_pdfs
from retriev.chain import medical_rag_chain


# Load golden dataset
df = pd.read_csv(
    "evaluation/dataset/golden_dataset.csv"
)

# Load documents once
documents = load_multiple_pdfs("data")

# Create Hybrid Retriever
retriever = create_hybrid_retriever(
    documents=documents,
    k=5
)

evaluation_data = []

for _, row in df.iterrows():

    question = row["question"]
    reference = row["reference"]

    print(f"Processing: {question}")

    # Run complete RAG pipeline
    response = medical_rag_chain(
        question,
        retriever
    )

    evaluation_data.append({

    "user_input": question,

    # Contexts are already strings

    "retrieved_contexts": response["contexts"],

    "response": response["answer"],

    "reference": reference

})


# Convert into DataFrame
result_df = pd.DataFrame(evaluation_data)

# Save dataset
result_df.to_json(
    "evaluation/dataset/ragas_dataset.json",
    orient="records",
    indent=4
)

print("\nRAGAS evaluation dataset generated!")