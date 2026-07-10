# Esercizio - Capacita da bit di indirizzo e dimensione parola

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizio 2.

## Traccia

Memoria con:

```text
indirizzi di parola da 30 bit
parole da 64 bit
```

Trovare capacita in MB.

## Soluzione

Numero indirizzi:

```text
2^30
```

Dimensione parola:

```text
64 bit = 2^6 bit
```

Capacita:

```text
2^30 * 2^6 = 2^36 bit
```

In MB:

```text
1 MB = 2^23 bit
```

Quindi:

```text
2^36 / 2^23 = 2^13 MB = 8192 MB
```

Risultato:

```text
8192 MB = 8 * 1024 MB
```
