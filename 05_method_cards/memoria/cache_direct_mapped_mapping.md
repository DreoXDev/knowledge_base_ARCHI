# Method card - Cache direct-mapped mapping

Fonte: `Esercitazione10-Cache.pdf`.

## Caso base

Con blocchi da 1 word e indirizzi alla word:

```text
index = indirizzo % numero_blocchi_cache
```

Se `numero_blocchi_cache = 2^n`, allora:

```text
index = ultimi n bit dell'indirizzo
```

## Con blocchi da piu' word

Prima considera l'indirizzo di blocco:

```text
indirizzo_blocco = floor(indirizzo_word / word_per_blocco)
```

Poi:

```text
index = indirizzo_blocco % numero_blocchi_cache
tag = floor(indirizzo_blocco / numero_blocchi_cache)
```
