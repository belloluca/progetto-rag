from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.config import settings
from app.rag.embeddings import embed, cosine_similarity
app = FastAPI(title="Progetto RAG", version="0.1.0")


@app.get("/health")
def health():
    """Verifica che l'API sia attiva."""
    return {"status": "ok", "embedding_model": settings.embedding_model}

class SimilarityRequest(BaseModel):
    text_a: str = Field(min_length=10)
    text_b: str = Field(min_length=10)

@app.post("/similarity")
def similarity_request(request: SimilarityRequest):
    embedding_a = embed(request.text_a)
    embedding_b = embed(request.text_b)
    result_similarity = cosine_similarity(embedding_a, embedding_b)
    return { "status": "ok", "result": result_similarity}

# Prossimi endpoint (settimane 2-3):
# POST /documents  -> carica un PDF e lo indicizza
# GET  /documents  -> elenco dei documenti caricati
# POST /ask        -> fa una domanda e riceve risposta + fonti
