# Gestione di cache hit e cache miss

Fonte: `GerarchieDiMemorieCache_1.pdf` e `GerarchieDiMemorieCache_2.pdf`, A.A. 2025-2026.

## Cache hit

Se il dato richiesto e' presente in cache:

```text
hit
```

Il dato viene fornito direttamente dalla cache.

## Cache miss

Se il dato richiesto non e' presente:

```text
miss
```

Bisogna accedere al livello inferiore della memoria.

## Miss in direct mapped

Se il blocco richiesto e' mappato in una linea gia' occupata da un altro blocco, si ha un conflict miss.

La linea viene rimpiazzata con il nuovo blocco.

## Miss in lettura

In caso di miss in lettura:

1. si mette in stallo la CPU;
2. si invia l'indirizzo alla memoria;
3. si legge il blocco dal livello inferiore;
4. si scrive in cache:
   - dato;
   - tag;
   - bit di validita;
5. si riavvia l'esecuzione dell'istruzione che ha causato il miss.

Nel caso di cache delle istruzioni, l'indirizzo inviato alla memoria e' il PC.
