# Glossario degli strumenti

Per ogni strumento: cos'è, perché lo usiamo in questo progetto, paragone col mondo JS.

## Ambiente

**Python + venv** — `venv` crea un ambiente isolato con le sue librerie, come una cartella
`node_modules` per progetto. `requirements.txt` è l'equivalente di `package.json` (solo le dipendenze).
- Creazione: `python -m venv .venv` · Attivazione (PowerShell): `.venv\Scripts\Activate.ps1`
- Installazione: `pip install -r requirements.txt` (≈ `npm install`)
- Se PowerShell blocca lo script di attivazione: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

**`.env` / pydantic-settings** — i parametri (URL del DB, nomi dei modelli, chiavi API) stanno
fuori dal codice, in `.env` (non versionato). `config.py` li legge e li valida. Come `process.env` + dotenv,
ma tipizzato. `.env.example` è il modello da copiare.

**Docker / docker-compose** — esegue PostgreSQL in un container, così non va installato a mano
e tutti hanno la stessa versione. `docker compose up -d` avvia il DB in background;
`docker compose down` lo ferma (i dati restano nel volume `rag-data`).

## Backend

**FastAPI** — framework per creare API HTTP in Python (≈ Express/NestJS). Genera da solo
la documentazione interattiva su `/docs` (Swagger).

**uvicorn** — il server che esegue l'app FastAPI (≈ `node server.js`).
`uvicorn app.main:app --reload` → `--reload` riavvia a ogni modifica, come nodemon.

**Pydantic** — classi che descrivono la forma dei dati in ingresso/uscita (≈ interface TypeScript),
ma i dati vengono **validati a runtime**: se manca un campo, FastAPI risponde 422 da solo.

**pytest** — framework di test (≈ Jest). Trova i file `test_*.py` e le funzioni `test_*`.
`TestClient` chiama l'API senza avviare il server.

**httpx** — client HTTP (≈ fetch/axios). Lo usiamo per chiamare Ollama.

**numpy** — calcolo numerico su vettori. Serve per similarità coseno e operazioni sugli embedding.

**PyMuPDF (`import fitz`)** — legge i PDF ed estrae il testo pagina per pagina.
La pagina ci serve per le citazioni.

**python-multipart** — necessario a FastAPI per ricevere file caricati (upload dei PDF).

## AI / RAG

**RAG (Retrieval-Augmented Generation)** — invece di chiedere all'LLM di "ricordare",
prima *recuperiamo* i pezzi rilevanti dei documenti, poi li diamo all'LLM come contesto.
Riduce le invenzioni e permette di citare le fonti.

**Ollama** — esegue modelli AI in locale sul tuo PC, con un'API HTTP su `localhost:11434`.
Gratis e offline: ideale in sviluppo. `ollama pull <modello>` scarica un modello.

**Embedding (`nomic-embed-text`)** — trasforma un testo in un vettore di numeri (768 dimensioni).
Testi con significato simile → vettori vicini, anche con parole diverse.

**Similarità coseno** — misura l'angolo tra due vettori: ~1 = stesso significato, ~0 = scollegati.
La "distanza coseno" è `1 - similarità`.

**Chunking** — dividere i documenti in pezzi. Troppo grandi: contesto rumoroso e meno preciso.
Troppo piccoli: si perde il senso. L'**overlap** evita di spezzare un concetto a metà.

**PostgreSQL + pgvector** — database relazionale con un'estensione che aggiunge il tipo `vector`
e l'operatore di distanza (`<=>` per il coseno). Permette di cercare "i k chunk più simili" in SQL.

**psycopg** — driver per collegarsi a PostgreSQL da Python (≈ `pg` in Node).

**LLM (`llama3.2` in locale, Groq/Gemini in produzione)** — il modello che scrive la risposta
leggendo domanda + chunk recuperati.

**Prompt / grounding** — le istruzioni all'LLM: rispondi solo dal contesto, cita [documento, pagina],
di' "non lo so" se il contesto non basta.

**Top-k** — quanti chunk recuperiamo per ogni domanda. Parametro da sperimentare.

**Ricerca ibrida** — combinare ricerca per parole chiave (full-text) e semantica (vettori):
la prima è brava con nomi e codici esatti, la seconda con i sinonimi.

**Valutazione (`eval/`)** — un set di domande con risposta e fonte attese, per misurare
se una modifica migliora o peggiora il sistema invece di "andare a sensazione".

## Frontend

**Angular** — già noto all'utente. Qui va spiegato solo il collegamento col backend:
chiamate HTTP a FastAPI, CORS, upload multipart, visualizzazione delle fonti.
