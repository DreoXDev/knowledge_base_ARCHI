# Esercizio - Altezza RAM e bit di indirizzo

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizio 1.

## Traccia

RAM da:

```text
4096 Kbit
```

Parola:

```text
4 byte
```

Trovare:

- altezza;
- bit per indirizzo di parola.

## Soluzione

```text
4096 Kbit = 4096 * 1024 bit = 2^12 * 2^10 bit = 2^22 bit
```

```text
4 byte = 32 bit = 2^5 bit
```

```text
numero parole = 2^22 / 2^5 = 2^17
```

Quindi l'altezza e':

```text
2^17 parole
```

e servono:

```text
17 bit di indirizzo
```
