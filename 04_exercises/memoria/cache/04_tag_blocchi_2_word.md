# Esercizio - TAG con blocchi da 2 word

Fonte: `Esercitazione10-Cache.pdf`.

## Traccia

Cache direct-mapped:

```text
16 blocchi
2 word per blocco
indirizzo alla word
indirizzo = 301
```

Trovare il tag.

## Metodo

Ogni blocco contiene 2 word:

```text
offset_bits = log2(2) = 1
```

La cache ha 16 blocchi:

```text
index_bits = log2(16) = 4
```

Convertiamo 301:

```text
301 = (100101101)_2
```

Separazione:

```text
1001 | 0110 | 1
TAG    INDEX  OFFSET
```

## Risultato

```text
TAG = 1001
INDEX = 0110
OFFSET = 1
```
