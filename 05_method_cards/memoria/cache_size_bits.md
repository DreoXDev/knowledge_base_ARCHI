# Method card - Dimensione cache in bit

Fonte: `Esercitazione10-Cache.pdf`.

## Formula

```text
dimensione_totale =
numero_blocchi * (bit_dati_per_blocco + tag_bits + valid_bits)
```

## Dati per blocco

```text
bit_dati_per_blocco = word_per_blocco * byte_per_word * 8
```

## Valid bit

Di solito:

```text
valid_bits = 1
```

## Attenzione

Se la traccia chiede la dimensione della cache, controllare se richiede:

- solo dati;
- dati + tag + valid bit.
