# Diario degli esperimenti

Annota qui ogni prova: cosa hai cambiato, cosa ti aspettavi, cosa è successo.
Ai colloqui questa è la parte più interessante da raccontare.

| Data | Esperimento | Risultato | Conclusione |
|---|---|---|---|
| 2026-12-31 | Similarità coseno tra "Come posso restituire un prodotto difettoso?" e 4 frasi (`nomic-embed-text`) | Reso 0.630 · garanzia 0.620 · negozio 0.605 · pizza 0.580 | La frase sul reso è prima anche senza la parola "restituire". I punteggi sono molto vicini: conta più l'ordine del valore in sé |
| 2027-01-02 | Coppie di frasi simili e non collegate con `POST /similarity`, in italiano e in inglese (`nomic-embed-text`) | Inglese: "The cat sleeps" / "A kitten is resting" 0.752 · / "Milan stock exchange closes lower" 0.328. Italiano: "Il gatto dorme" / "Un micio riposa" 0.489 · / "La borsa di Milano chiude in calo" 0.503 | In inglese il modello separa bene le due coppie, in italiano no: la frase non collegata supera quella simile. Per un RAG su documenti italiani la ricerca rischia di recuperare i pezzi sbagliati. Sono poche frasi corte: da ricontrollare con più esempi e con un modello multilingue |

**Perché la frase sul reso è la più simile?** L'embedding rappresenta il significato di un'intera frase con un vettore di 768 numeri. I vettori di domanda e frase vengono confrontati per ricavarne la similarità (un punteggio). Il modello ha imparato in addestramento che espressioni come "reso" e "restituire" compaiono in contesti simili.
