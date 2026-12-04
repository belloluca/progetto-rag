# CLAUDE.md

Progetto di studio e portfolio: assistente RAG che risponde solo dai documenti caricati e cita le fonti (file + pagina).
La pipeline è scritta **a mano**, senza LangChain/LlamaIndex, per capire ogni passaggio.

## Modalità di lavoro

- **Usa sempre la skill `tutor-rag`** (`.claude/skills/tutor-rag/`): guida passo passo, spiega gli strumenti,
  non scrivere le soluzioni dei TODO in `exercises/` e `backend/app/rag/` se non richiesto esplicitamente.
- Rispondi in **italiano**. L'utente è uno sviluppatore JS/Angular che sta imparando Python: usa paragoni con JS.
- Ambiente: **Windows + PowerShell**. Dai i comandi in sintassi PowerShell.
- Diario del progetto su Notion: "Progetto RAG — Diario"
  (https://app.notion.com/p/42c35045eb87817bb4d0c6f7b4921149). A fine di ogni passo completato,
  proponi di aggiungere una voce breve (cosa / perché / imparato) nella settimana corrispondente.
- Gli esperimenti con numeri e risultati vanno in `docs/esperimenti.md`; la roadmap è `docs/roadmap.md`.

## Stack

- Backend: Python 3.11+, FastAPI, uvicorn, pydantic-settings (config da `backend/.env`, modello in `.env.example`)
- DB vettoriale: PostgreSQL 16 + pgvector via `docker-compose.yml` (utente/password/db: `rag`)
- Embedding: Ollama `nomic-embed-text` (768 dimensioni) · LLM: Ollama `llama3.2` in sviluppo, Groq/Gemini in produzione
- PDF: PyMuPDF (`import fitz`) · DB driver: psycopg 3 + pgvector
- Frontend: Angular (da generare in `frontend/` nella settimana 4)

## Comandi (da `backend/`)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload   # API su http://localhost:8000, docs su /docs
pytest                          # test
```

Database (dalla radice): `docker compose up -d`. Modelli: `ollama pull nomic-embed-text` e `ollama pull llama3.2`.

## Struttura della pipeline

`backend/app/rag/`: `loader.py` (PDF → pagine) → `chunking.py` (chunk con overlap) → `embeddings.py` (testo → vettore)
→ `store.py` (pgvector, ricerca top-k per distanza coseno) → `generator.py` (prompt con contesto e citazioni).
Endpoint previsti in `app/main.py`: `POST /documents`, `GET /documents`, `POST /ask`.
