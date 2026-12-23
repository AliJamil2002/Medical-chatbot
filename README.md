# 🏥 Medical PDF RAG Chatbot

An AI-powered Medical PDF Question Answering System built using **Retrieval-Augmented Generation (RAG)**. The application allows users to ask questions about medical guidelines and healthcare documents and receive context-aware answers grounded in retrieved PDF content.

The system combines **Hybrid Search, Semantic Retrieval, Reranking, and Large Language Models (LLMs)** to improve retrieval quality and answer reliability.

## 🚀 Project Overview

Medical documents often contain large amounts of information, making it difficult to find specific medical guidelines quickly.

This project addresses that problem by building a RAG-based chatbot that:

- Processes multiple medical PDF documents.
- Extracts and splits documents into manageable chunks.
- Generates vector embeddings for semantic search.
- Combines BM25 keyword search with dense vector retrieval.
- Uses reranking to improve retrieved document relevance.
- Generates context-aware answers using Groq LLM.
- Tracks LLM interactions using Langfuse.
- Evaluates retrieval and answer quality using RAGAS.

## 🏗️ System Architecture

```text
             Medical PDF Documents
                      |
                      v
               PDF Extraction
                      |
                      v
                Text Chunking
                      |
                      v
             Embedding Generation
                      |
                      v
               Qdrant Vector DB
                      |
              ------------------
              |                |
              v                v
          BM25 Search      Dense Search
              |                |
              ------------------
                      |
                      v
               Hybrid Retrieval
                      |
                      v
                   Reranker
                      |
                      v
               Relevant Context
                      |
                      v
                  Groq LLM
                      |
                      v
                Final Answer
                      |
                      v
                FastAPI API
```

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| LLM | Groq |
| LLM Framework | LangChain |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | Qdrant |
| Retrieval | BM25 + Dense Retrieval |
| Retrieval Strategy | Ensemble / Hybrid Retrieval |
| Reranking | Document Reranking |
| Evaluation | RAGAS |
| Monitoring | Langfuse |
| Caching | Redis |
| Dashboard | Streamlit |

## ✨ Key Features

### 1. Multiple PDF Ingestion
- Load multiple medical PDF documents.
- Extract text from documents.
- Split text into chunks.
- Preserve metadata such as document source and page number.

### 2. Semantic Search
Uses the `sentence-transformers/all-MiniLM-L6-v2` embedding model to convert text into 384-dimensional vectors.

Stores embeddings in Qdrant for efficient similarity search.

### 3. Hybrid Retrieval

Combines two retrieval approaches:

- **BM25:** Finds relevant documents through keyword matching.
- **Dense Retrieval:** Finds semantically similar content using vector embeddings.

Uses an ensemble retriever with a 0.5 / 0.5 weighting strategy.

### 4. Document Reranking

Reranks retrieved documents to prioritize the most relevant context before passing it to the LLM.

### 5. Context-Aware Answer Generation

Uses Groq-powered LLM inference to generate answers based on retrieved medical document context.

### 6. RAGAS Evaluation

Evaluates the quality of the RAG pipeline using:

- Faithfulness
- Context Recall
- Context Precision
- Answer Relevancy

### 7. Langfuse Monitoring

Tracks LLM interactions and provides observability into the application.

### 8. Redis Integration

Includes Redis integration for caching support.

## 📊 RAGAS Evaluation Results

The RAG pipeline was evaluated using a custom medical question-answer dataset.

| Evaluation Metric | Score |
|---|---:|
| Faithfulness | 100% |
| Context Recall | 85.42% |
| Context Precision | 98.33% |
| Answer Relevancy | 87.03% |

**Evaluation Highlights:**

- 100% Faithfulness indicates that evaluated answers were grounded in the retrieved context.
- 85.42% Context Recall measures how well relevant information was retrieved.
- 98.33% Context Precision indicates strong relevance among retrieved contexts.
- 87.03% Answer Relevancy measures how closely generated answers addressed the questions.

*Note: These scores represent results on the project's evaluation dataset, not clinical accuracy or medical validation.*

## 📂 Project Structure

```text
medical-rag/
│
├── api/
│   └── router.py
│
├── data/
│   └── medical_pdfs/
│
├── ingestion/
│   └── loader.py
│
├── ragess/
│   └── hybrid.py
│
├── evaluation/
│   ├── dataset/
│   │   └── golden_dataset.csv
│   ├── ragas_dataset.json
│   └── ragas_results.csv
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

*The structure above represents the main project components; adjust filenames if your repository differs.*

## ⚙️ Installation and Setup

### 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd medical-rag
```

### 2. Create Virtual Environment

```bash
uv venv
```

Activate environment:

**Mac/Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
LANGFUSE_SECRET_KEY=your_secret_key
LANGFUSE_PUBLIC_KEY=your_public_key
LANGFUSE_HOST=your_langfuse_host
```

Never commit your actual API keys to GitHub.

### 5. Start Qdrant and Redis

Make sure your Qdrant and Redis services are running.

Default local endpoints:

```text
Qdrant: http://localhost:6333
Redis:  localhost:6379
```

### 6. Run FastAPI

```bash
uvicorn main:app --reload
```

Open API documentation:

```text
http://127.0.0.1:8000/docs
```

## 🔌 API Endpoint

### Ask Medical Question

```http
POST /api/ask
```

Example request:

```json
{
  "question": "What is blood pressure?"
}
```

The API returns a generated answer with relevant source information.

## 🧪 Evaluation

The project includes a custom golden dataset containing medical questions covering topics such as:

- Hypertension
- Diabetes
- Hypoglycemia

RAGAS is used to evaluate retrieval quality and generated responses.

## 🔮 Future Improvements

- Add authentication and user management.
- Improve retrieval using advanced reranking models.
- Implement conversation history.
- Add response streaming.
- Improve evaluation with a larger medical benchmark.
- Deploy the application using Docker and cloud infrastructure.

## ⚠️ Disclaimer

This project is an educational AI application and is not a substitute for professional medical advice, diagnosis, or treatment.

Generated responses should always be verified against authoritative medical guidelines and reviewed by qualified healthcare professionals.

Interested in building practical AI applications using LLMs, RAG, AI Agents, and Machine Learning.

---
⭐ If you find this project interesting, consider giving the repository a star!
