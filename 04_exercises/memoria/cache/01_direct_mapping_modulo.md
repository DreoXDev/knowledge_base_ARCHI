# Esercizio - Direct-mapped con modulo

Fonte: `Esercitazione10-Cache.pdf`.

## Traccia

In una cache direct-mapped con 32 blocchi da 1 word, quali indirizzi di parola sono mappati nel blocco 13?

## Soluzione

La cache ha:

```text
32 blocchi = 2^5
```

Quindi servono 5 bit di indice.

Il blocco 13 in binario su 5 bit e':

```text
01101
```

Sono mappati nel blocco 13 tutti gli indirizzi che terminano con `01101`.

In decimale:

```text
indirizzo % 32 = 13
```

Esempi:

```text
13, 45, 77, 109, ...
```
