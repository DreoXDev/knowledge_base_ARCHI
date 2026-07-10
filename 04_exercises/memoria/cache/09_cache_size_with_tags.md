# Esercizio - Dimensione cache includendo tag e valid bit

Fonte: `Esercitazione10-Cache.pdf`.

## Traccia

Sistema MIPS:

```text
indirizzi al byte da 32 bit
cache direct-mapped
16 KiB di dati
blocchi da 4 word
```

Quanti bit sono necessari per realizzare la cache?

## Soluzione

Ogni blocco:

```text
4 word * 4 byte = 16 byte = 128 bit
```

Numero blocchi:

```text
16 KiB / 16 byte = 2^14 / 2^4 = 2^10 blocchi
```

Bit indice:

```text
10
```

Offset:

```text
4 bit
```

Bit tag:

```text
32 - 10 - 4 = 18
```

Ogni blocco richiede:

```text
128 bit dati + 18 bit tag + 1 bit validita = 147 bit
```

Totale:

```text
2^10 * 147 bit = 147 Kibit
```

In byte:

```text
147 Kibit / 8 = 18,375 KiB circa
```

## Risultato ufficiale

```text
147 Kibit
circa 18 KiByte
```
