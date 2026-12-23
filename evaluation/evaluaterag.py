import json

from datasets import Dataset

from ragas.metrics import (
    LLMContextPrecisionWithoutReference,
    LLMContextRecall,
    Faithfulness,
    AnswerRelevancy
)

from ragas import evaluate, RunConfig
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from config import settings


# Load evaluation dataset
with open("evaluation/dataset/ragas_dataset.json", "r") as file:
    data = json.load(file)

dataset = Dataset.from_list(data)


# LLM for evaluation
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    groq_api_key=settings.groq_api_key,
    temperature=0,
    max_tokens=1024,
    n=1
)


# Embedding model
embeddings = HuggingFaceEmbeddings(
    model=settings.embedding_model,
    model_kwargs={"device": "cpu"},
    encode_kwargs={
        "batch_size": 16,
        "normalize_embeddings": True
    }
)


# Evaluation metrics
metrics = [
    LLMContextPrecisionWithoutReference(),
    LLMContextRecall(),
    Faithfulness(),
    AnswerRelevancy(strictness=1)
]


# Run evaluation
results = evaluate(
    dataset=dataset,
    metrics=metrics,
    llm=llm,
    embeddings=embeddings,
    run_config=RunConfig(
        max_workers=1,
        timeout=180,
        max_retries=5
    )
)


# Convert results to DataFrame
results_df = results.to_pandas()


# Display complete results
print("\n========== RAGAS EVALUATION RESULTS ==========\n")
print(results_df.to_string(index=False))


# Display average scores
print("\n========== AVERAGE METRICS ==========\n")
print(results_df.mean(numeric_only=True).to_string())


# Save results
results_df.to_csv(
    "evaluation/ragas_results.csv",
    index=False
)

print("\nResults saved to evaluation/ragas_results.csv")