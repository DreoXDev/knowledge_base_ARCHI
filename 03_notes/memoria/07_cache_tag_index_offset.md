# Cache - TAG, INDEX, OFFSET

Fonte: `Esercitazione10-Cache.pdf`.

## Struttura dell'indirizzo

Un indirizzo viene diviso in tre campi:

```text
TAG | INDEX | OFFSET
```

## INDEX

Serve a selezionare una riga o un blocco della cache.

Numero di bit:

```text
index_bits = log2(numero_blocchi_cache)
```

## OFFSET

Serve a selezionare l'elemento dentro un blocco.

Se gli indirizzi sono alla word e il blocco contiene `W` word:

```text
word_offset_bits = log2(W)
```

Se gli indirizzi sono al byte e ogni word contiene 4 byte:

```text
byte_offset_bits = 2
```

Quindi per blocchi da `W` word con indirizzi al byte:

```text
offset_bits = log2(W) + 2
```

## TAG

Il tag e' la parte alta dell'indirizzo non usata per indice e offset.

```text
tag_bits = address_bits - index_bits - offset_bits
```

## Nota fondamentale

Se il blocco contiene piu' di una word o l'indirizzamento e' al byte, i bit di indice non sono piu' gli ultimi bit dell'indirizzo.

Sono seguiti dai bit di offset.
