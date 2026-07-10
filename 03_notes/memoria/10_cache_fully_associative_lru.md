# Cache fully-associative e LRU

Fonte: `Esercitazione10-Cache.pdf`.

## Fully-associative

In una cache fully-associative un blocco di memoria puo' essere caricato in qualunque riga della cache.

Non esiste un indice fisso come nella direct-mapped.

## Hit

Si ha hit se il blocco richiesto e' presente in una qualunque riga valida.

## Miss

Si ha miss se il blocco non e' presente.

Se la cache ha ancora righe libere, il blocco viene caricato in una riga libera.

Se la cache e' piena, bisogna scegliere quale blocco sostituire.

## LRU

LRU significa Least Recently Used.

In caso di miss con cache piena, si sostituisce il blocco usato meno recentemente.

## Metodo operativo

Mantenere una lista di uso recente:

- quando un blocco viene letto, diventa il piu' recente;
- quando c'e' miss e cache piena, si rimuove il meno recente.
