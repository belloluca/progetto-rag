---
name: punti-da-ricontrollare
description: Cosa controllare per primo nel codice Python dello studente (osservazioni dagli esercizi 2 e 3, 2026-12-31 e 2027-01-02)
metadata:
  type: user
---

- Esercizio 2: TODO 1 e 2 corretti; per il TODO 3 ha chiesto di vedere la soluzione.
- Da ripassare: tuple dentro list comprehension e unpacking nel `for` (ha chiesto chiarimenti).
- Non ancora considerati: errori HTTP nelle chiamate a Ollama, casi limite (vettore nullo), spaziatura PEP 8.
- Esercizio 3, primo tentativo: ha confuso "spostare il codice" con "importarlo", e usato il nome file con `.py` nell'import. Ricontrollare import/moduli Python e che il file venga davvero eseguito (pytest non lo importava).
- Esercizio 3, secondo tentativo: codice spostato bene; ancora incerto su percorso di import dal package `app` e differenza classe/istanza (`Settings` vs `settings`).
- Esercizio 3, endpoint (2026-01/2027-01): usa un nome senza importarlo (NameError) e confonde nome funzione / parametro / tipo nella firma. Controllare per primo che l'app si importi; suggerirgli di lanciare pytest prima di chiedere il controllo. Apprezza gli indizi visivi.
- Esercizio 3, primo test pytest: non invia il body nella richiesta (manca l'equivalente di `.send()`) e si aspetta chiavi inventate nella risposta di errore. Controllare nei test: dati inviati, forma reale della risposta.
