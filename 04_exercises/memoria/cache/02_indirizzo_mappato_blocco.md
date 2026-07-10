# Esercizio - Verificare se un indirizzo appartiene a un blocco cache

Fonte: `Esercitazione10-Cache.pdf`.

## Traccia

L'indirizzo di parola `301` e' mappato nel blocco `13` di una cache direct-mapped da 32 blocchi e da 64 blocchi?

## Soluzione

Rappresentazione binaria:

```text
301 = (100101101)_2
```

## Cache da 32 blocchi

```text
32 = 2^5
```

Gli ultimi 5 bit sono:

```text
01101
```

quindi:

```text
301 % 32 = 13
```

Risposta:

```text
si'
```

## Cache da 64 blocchi

```text
64 = 2^6
```

Gli ultimi 6 bit non sono `001101`.

Infatti:

```text
301 % 64 = 45
```

Risposta:

```text
no
```
