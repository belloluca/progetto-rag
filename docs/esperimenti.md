# Diario degli esperimenti

Annota qui ogni prova: cosa hai cambiato, cosa ti aspettavi, cosa è successo.
Ai colloqui questa è la parte più interessante da raccontare.

| Data | Esperimento | Risultato | Conclusione |
|---|---|---|---|
| 2026-12-31 | Similarità coseno tra "Come posso restituire un prodotto difettoso?" e 4 frasi (`nomic-embed-text`) | Reso 0.630 · garanzia 0.620 · negozio 0.605 · pizza 0.580 | La frase sul reso è prima anche senza la parola "restituire". I punteggi sono molto vicini: conta più l'ordine del valore in sé |

**Perché la frase sul reso è la più simile?** L'embedding rappresenta il significato di un'intera frase con un vettore di 768 numeri. I vettori di domanda e frase vengono confrontati per ricavarne la similarità (un punteggio). Il modello ha imparato in addestramento che espressioni come "reso" e "restituire" compaiono in contesti simili.
