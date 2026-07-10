# Esercizio - Bit tag/index/parola

Fonte: `Esercitazione10-Cache.pdf`.

## Traccia

Cache direct-mapped:

```text
blocchi da 4 word
dimensione totale = 32 word
indirizzi di parola = 16 bit
```

Determinare bit per:

- tag;
- indice di blocco;
- parola.

## Soluzione

Numero blocchi:

```text
32 word / 4 word = 8 blocchi
```

Bit di indice:

```text
log2(8) = 3
```

Bit per parola dentro il blocco:

```text
log2(4) = 2
```

Bit tag:

```text
16 - 3 - 2 = 11
```

## Risultato

```text
TAG = 11 bit
INDEX = 3 bit
WORD OFFSET = 2 bit
```
