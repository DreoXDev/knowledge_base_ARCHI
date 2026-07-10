# Esercizio - Traccia hit/miss direct mapped

Fonte: `GerarchieDiMemorieCache_1.pdf` e `Esercitazione10-Cache.pdf`.

## Metodo

Per ogni indirizzo:

1. calcola indice;
2. calcola tag;
3. controlla valid bit della linea;
4. se `valid = 0` -> miss;
5. se `valid = 1` ma tag diverso -> miss e rimpiazzo;
6. se `valid = 1` e tag uguale -> hit.

## Aggiornamento in caso di miss

In caso di miss:

```text
valid = 1
tag = nuovo tag
data = blocco richiesto
```

## Collegamento

Questo metodo e' quello usato nelle simulazioni di `Esercitazione10-Cache.pdf`.
