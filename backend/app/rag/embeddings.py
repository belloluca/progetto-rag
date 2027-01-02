"""Trasformazione del testo in vettori (embedding).

Settimana 1 — parti da exercises/02_embeddings.py, poi sposta qui
la funzione embed(text) -> list[float] che chiama Ollama.
"""

import httpx
import numpy as np
from app.config import settings

def embed(text: str) -> list[float]:
    """TODO 1: chiama Ollama e restituisci il vettore del testo.

    Endpoint: POST {OLLAMA_URL}/api/embed
    Body JSON: {"model": MODEL, "input": text}
    La risposta ha la forma {"embeddings": [[...numeri...]]}
    Suggerimento: httpx.post(url, json=..., timeout=30).json()
    """
    url = f"{settings.ollama_url}/api/embed"
    data = httpx.post(url, json={"model":settings.embedding_model, "input":text} , timeout=30).json()

    return data["embeddings"][0]


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """TODO 2: similarità coseno tra due vettori.

    Formula: (a · b) / (|a| * |b|)
    Con numpy: np.dot(a, b) e np.linalg.norm(a)
    Risultato vicino a 1 = significato simile, vicino a 0 = non correlati.
    """
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
