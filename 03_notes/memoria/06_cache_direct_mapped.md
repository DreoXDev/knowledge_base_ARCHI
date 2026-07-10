# Cache direct-mapped

Fonte: `Esercitazione10-Cache.pdf`.

## Definizione

In una cache direct-mapped, ogni blocco di memoria puo' essere mappato in una sola posizione della cache.

## Caso blocchi da 1 word e indirizzo alla word

Se la cache ha `#blk` blocchi da una word, l'indice della cache e':

```text
indice = indirizzo_RAM % #blk_cache
```

Esempio:

```text
#blk_cache = 8
indirizzi 2, 10, 18, 26 -> indice 2
```

perche':

```text
2 % 8 = 2
10 % 8 = 2
18 % 8 = 2
26 % 8 = 2
```

## Interpretazione binaria

Se la cache ha `2^n` blocchi, l'indice e' formato dagli ultimi `n` bit dell'indirizzo, nel caso di:

- blocchi da 1 word;
- indirizzi alla word.

Esempio:

```text
8 blocchi -> 3 bit di indice
indice 2 -> 010
```

Tutti gli indirizzi che terminano con `010` sono mappati nel blocco indice 2.

## Conflitti

Due indirizzi diversi che hanno lo stesso indice competono per la stessa riga di cache.

In direct-mapped, un nuovo blocco sostituisce quello precedente nella riga indicizzata.
