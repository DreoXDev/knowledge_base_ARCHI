# Esercizio - Traccia LRU

Fonte: `GerarchieDiMemorieCache_2.pdf`.

## Metodo

Mantenere una lista ordinata per uso recente.

Per ogni accesso:

- hit: il blocco diventa il piu' recente;
- miss con spazio libero: inserisci il blocco come piu' recente;
- miss con cache piena: rimuovi il blocco meno recente e inserisci il nuovo.

## Con timestamp

Alternativa:

```text
contatore_globale += 1
timestamp_blocco = contatore_globale
```

Quando bisogna sostituire:

```text
sostituisci blocco con timestamp piu' vecchio
```

## Set associative

In una cache set associative, LRU si applica solo dentro il set selezionato.
