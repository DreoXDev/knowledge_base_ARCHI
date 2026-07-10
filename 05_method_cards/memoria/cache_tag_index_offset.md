# Method card - TAG / INDEX / OFFSET

Fonte: `Esercitazione10-Cache.pdf`.

## Bit di indice

```text
index_bits = log2(numero_blocchi_cache)
```

## Bit di offset

Con indirizzo alla word:

```text
offset_bits = log2(word_per_blocco)
```

Con indirizzo al byte:

```text
offset_bits = log2(word_per_blocco) + 2
```

## Bit di TAG

```text
tag_bits = address_bits - index_bits - offset_bits
```

## Ordine

```text
TAG | INDEX | OFFSET
```
