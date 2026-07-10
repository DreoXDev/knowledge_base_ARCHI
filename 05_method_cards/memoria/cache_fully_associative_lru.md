# Method card - Fully-associative LRU

Fonte: `Esercitazione10-Cache.pdf`.

## Fully-associative

Un blocco puo' stare in qualunque riga della cache.

## LRU

Sostituisci il blocco usato meno recentemente.

## Metodo rapido

Mantieni una lista ordinata per uso recente.

- hit: sposta il blocco tra i piu' recenti;
- miss con spazio libero: inserisci il blocco;
- miss con cache piena: rimuovi il meno recente e inserisci il nuovo.
