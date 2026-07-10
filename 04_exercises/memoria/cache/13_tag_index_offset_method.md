# Esercizio - Metodo TAG/INDEX/OFFSET

Fonte: `GerarchieDiMemorieCache_1.pdf`.

## Metodo

1. Determina se l'indirizzo e' al byte o alla word.
2. Calcola la dimensione del blocco.
3. Calcola `offset_bits`.
4. Calcola il numero di blocchi o set della cache.
5. Calcola `index_bits`.
6. Calcola `tag_bits`.

## Formule

```text
numero_blocchi = dimensione_cache / dimensione_blocco
index_bits = log2(numero_blocchi)
offset_bits = log2(dimensione_blocco_in_unita_indirizzabili)
tag_bits = bit_indirizzo - index_bits - offset_bits
```

## Caso MIPS

MIPS usa indirizzi al byte.

Se un blocco contiene 4 word:

```text
offset = 2 bit word + 2 bit byte = 4 bit
```
