# Esercizio - MIPS cache 64 KiB, bit di TAG

Fonte: `Esercitazione10-Cache.pdf`.

## Traccia

Sistema MIPS:

```text
indirizzi di memoria a 32 bit
indirizzi al byte
cache direct-mapped
dimensione cache = 64 KiB
blocco = 4 word
```

Trovare il numero di bit per il TAG.

## Soluzione

Ogni word MIPS:

```text
4 byte
```

Blocco da 4 word:

```text
4 * 4 byte = 16 byte = 2^4 byte
```

Dimensione cache:

```text
64 KiB = 64 * 2^10 byte = 2^16 byte
```

Numero blocchi:

```text
2^16 / 2^4 = 2^12
```

Bit indice:

```text
12
```

Offset:

```text
4 bit
```

perche':

```text
2 bit per scegliere una delle 4 word
2 bit per scegliere un byte dentro la word
```

Bit tag:

```text
32 - 12 - 4 = 16
```

## Risultato

```text
TAG = 16 bit
INDEX = 12 bit
OFFSET = 4 bit
```
