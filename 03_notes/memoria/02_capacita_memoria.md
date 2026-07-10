# Capacita di memoria e conversioni

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizio 2. Affidabilita: alta.

## Formula

Se una memoria ha:

```text
n bit di indirizzo
w bit per parola
```

allora la capacita totale e':

```text
2^n * w bit
```

## Conversione bit -> byte

```text
1 byte = 8 bit = 2^3 bit
```

## Conversione byte -> MB

Nel corso si usa:

```text
1 MB = 2^20 byte
```

Quindi:

```text
1 MB = 2^20 * 2^3 bit = 2^23 bit
```

## Esempio esercitazione 2

Indirizzi di parola:

```text
30 bit
```

Parola:

```text
64 bit = 2^6 bit
```

Capacita:

```text
2^30 * 2^6 = 2^36 bit
```

In MB:

```text
2^36 bit / 2^23 bit per MB = 2^13 MB = 8192 MB = 8*1024 MB
```
