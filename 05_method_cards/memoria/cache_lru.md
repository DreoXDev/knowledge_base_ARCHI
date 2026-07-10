# Method card - LRU

Fonte: `GerarchieDiMemorieCache_2.pdf`.

## Significato

```text
LRU = Least Recently Used
```

Sostituisce il blocco usato meno recentemente.

## Metodo lista

- hit: sposta il blocco tra i piu' recenti;
- miss con spazio: inserisci come piu' recente;
- miss piena: rimuovi il meno recente.

## Metodo timestamp

```text
accesso -> contatore_globale += 1
timestamp_blocco = contatore_globale
rimpiazzo -> scegli timestamp piu' vecchio
```

## Attenzione

LRU non sostituisce il blocco caricato per primo: quella e' FIFO.
