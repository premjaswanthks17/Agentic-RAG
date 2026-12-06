"""from app.core.config import get_settings

sett = get_settings()

print(sett.app_name)"""


"""from app.services.ingestion import load_file,chunk_documents
from pathlib import Path
from app.rag.vectorstore import add_documents
docs=load_file(Path("data/sample_kb/company_it_handbook.md"))
chu=chunk_documents(docs)
print(len(chu))

add_documents(chu)"""

import uvicorn

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)