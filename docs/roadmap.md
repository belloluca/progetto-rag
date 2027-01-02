# Roadmap — 6 settimane

Ritmo: ~1 ora dal lunedì al venerdì + 3-4 ore nel weekend.

Le righe 🤖 indicano gli strumenti di Claude previsti per ogni settimana. Sempre attivi: tutor (`tutor-rag`),
pytest automatico dopo ogni modifica in `backend/`, diario su Notion a fine di ogni passo.

## Settimana 1 — Basi
Obiettivo: capire cos'è un embedding e saper creare un'API in Python.

- [x] Installare Python, Docker Desktop e Ollama
- [x] `exercises/01_python_per_js.py` — Python visto da uno sviluppatore JS
- [x] `exercises/02_embeddings.py` — primi embedding e similarità coseno
- [x] `exercises/03_fastapi.md` — avviare il backend e aggiungere un endpoint
- [x] Annotare in `docs/esperimenti.md` cosa hai osservato

✅ Fine settimana: sai spiegare a voce cos'è un embedding e perché due frasi diverse possono essere "vicine".

🤖 Pagina interattiva sugli embedding · `/code-review` sugli esercizi · browser su `/docs` di FastAPI

## Settimana 2 — Indicizzazione
- [ ] `loader.py`: testo dai PDF con numero di pagina
- [ ] `chunking.py`: chunk con overlap, scritto a mano
- [ ] `store.py`: tabella su pgvector, salvataggio e ricerca
- [ ] Endpoint `POST /documents`

🤖 PDF di prova con la skill `pdf` · plan mode per `store.py` · pagina interattiva su chunk e overlap · `/code-review`

## Settimana 3 — Domande e risposte (MVP)
- [ ] `generator.py`: prompt con contesto e citazioni
- [ ] Endpoint `POST /ask`
- [ ] Prime 10 domande di test in `eval/questions.json`

🤖 Browser per provare `POST /ask` · `/code-review` e `/simplify`

## Settimana 4 — Frontend Angular
- [ ] Upload dei documenti
- [ ] Chat
- [ ] Pannello con le fonti citate

🤖 Plan mode per l'architettura del frontend · browser per testare l'app Angular

## Settimana 5 — Qualità
- [ ] Ricerca ibrida (parole chiave + semantica)
- [ ] Script di valutazione su `eval/`
- [ ] Confronto tra dimensioni di chunk diverse

🤖 `deep-research` per le scelte tecniche · grafici dei risultati con `dataviz`

## Settimana 6 — Rilascio
- [ ] Provider cloud (Groq/Gemini) al posto di Ollama
- [ ] Deploy
- [ ] README finale con risultati e video demo

🤖 `/security-review` prima del deploy · `/ship` per commit, push e PR
