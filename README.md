# Agentic RAG

An IT support copilot built with FastAPI and LangGraph. It answers from a private
knowledge base first, uses Tavily for current public information when appropriate,
and returns the answer with source citations and a workflow trace.

## Features

- Ingest PDF, TXT, Markdown, and DOCX documents.
- Split documents into chunks and store their embeddings in Pinecone.
- Use local Hugging Face models for embeddings and chat:
  - Embeddings: [`sentence-transformers/all-MiniLM-L6-v2`](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) (384 dimensions).
  - Chat: [`Qwen/Qwen2.5-0.5B-Instruct`](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct).
<<<<<<< HEAD
- Route time-sensitive questions (for example, latest news or service outages) to
  Tavily web search.
=======
- Route time-sensitive and public vendor/product questions to Tavily web search.
>>>>>>> 7b18247 (finally ready)
- Store chat audit records in SQLite.

Model inference runs locally after the models are downloaded. Pinecone vector
storage and Tavily web search are hosted services and require API keys.

## Requirements

- Python 3.13
- A Pinecone account and API key
- A Tavily account and API key
- At least 1.5 GB of free disk space for the Hugging Face models on first run

## Setup

Create and activate a Conda environment, then install the dependencies:

```bash
conda create -n agentic-rag python=3.13 -y
conda activate agentic-rag
python -m pip install -r requirements.txt
```

Create a `.env` file in the project root:

```dotenv
TAVILY_API_KEY=your-tavily-api-key
PINECONE_API_KEY=your-pinecone-api-key
PINECONE_INDEX_NAME=agentic-rag-index
PINECONE_NAMESPACE=company-it-kb
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
CHAT_MODEL=Qwen/Qwen2.5-0.5B-Instruct
ADMIN_API_KEY=replace-with-a-private-value
```

Keep `.env` private; do not commit API keys. The Pinecone index name must use
lowercase letters, digits, and hyphens. The app creates the index when needed.
If an existing index has a different embedding dimension, choose a new index
name; the app will not delete the existing index.

## Run

From the project root with the Conda environment active:

```bash
python run.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). The first run downloads
the Hugging Face models, so it needs internet access and sufficient disk space.

## Add documents

Use the **Add Company Document** button in the UI, or upload a file with the API:

```bash
curl -X POST http://127.0.0.1:8000/api/ingest \
  -H "X-Admin-Key: your-admin-api-key" \
  -F "file=@data/sample_kb/company_it_handbook.md"
```

Supported formats: PDF, TXT, Markdown, and DOCX.

## API

### `GET /api/health`

Returns the service health and application name.

### `POST /api/chat`

Request:

```json
{
  "question": "What is the latest Microsoft Teams outage guidance?"
}
```

The response includes the answer, source used, citations, rewritten query, and
the LangGraph execution trace.

### `POST /api/ingest`

Accepts a multipart file upload and requires the `X-Admin-Key` header.

## Workflow

<<<<<<< HEAD
1. Route greetings directly and time-sensitive questions to web search.
=======
1. Route greetings directly and time-sensitive or public vendor/product questions
   to web search.
>>>>>>> 7b18247 (finally ready)
2. For other questions, retrieve relevant private knowledge-base chunks.
3. Grade the retrieved evidence; search the web if it is insufficient.
4. Generate a response and return its source, citations, and trace.

## Tests

Run the unit tests from the project root:

```bash
python -m unittest discover -s tests -v
```
