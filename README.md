# Agentic-RAG

## Local models

Embeddings use `sentence-transformers/all-MiniLM-L6-v2` (384 dimensions), and chat uses `Qwen/Qwen2.5-0.5B-Instruct`. Both models are downloaded from Hugging Face on first use and then run locally. Install dependencies with `pip install -r requirements.txt`.

Set `EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2`, `CHAT_MODEL=Qwen/Qwen2.5-0.5B-Instruct`, and a valid `PINECONE_INDEX_NAME` in `.env`. Use a new Pinecone index name when switching from a different embedding dimension; the app will not delete an existing index with a dimension mismatch. Pinecone and Tavily remain hosted services.