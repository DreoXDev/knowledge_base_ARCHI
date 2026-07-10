# Esercizio - Hit/miss con blocchi da 4 word

Fonte: `Esercitazione10-Cache.pdf`.

## Traccia

Cache direct-mapped:

```text
blocchi da 4 word
dimensione totale = 32 word
cache inizialmente vuota
```

Sequenza di indirizzi di parola:

```text
1, 4, 8, 5, 33, 66, 32, 56, 9, 11, 4, 43, 88, 6, 32
```

## Metodo

Numero blocchi cache:

```text
32 word / 4 word = 8 blocchi
```

Convertire indirizzo di parola in indirizzo di blocco:

```text
indirizzo_blocco = floor(indirizzo_word / 4)
```

Poi:

```text
index = indirizzo_blocco % 8
tag = floor(indirizzo_blocco / 8)
```

## Sequenza indirizzi di blocco

```text
0, 1, 2, 1, 8, 16, 8, 14, 2, 2, 1, 10, 22, 1, 8
```

## Sequenza hit/miss

| Word | Blocco | Index | Tag | H/M |
|---:|---:|---:|---:|---|
| 1 | 0 | 0 | 0 | M |
| 4 | 1 | 1 | 0 | M |
| 8 | 2 | 2 | 0 | M |
| 5 | 1 | 1 | 0 | H |
| 33 | 8 | 0 | 1 | M |
| 66 | 16 | 0 | 2 | M |
| 32 | 8 | 0 | 1 | M |
| 56 | 14 | 6 | 1 | M |
| 9 | 2 | 2 | 0 | H |
| 11 | 2 | 2 | 0 | H |
| 4 | 1 | 1 | 0 | H |
| 43 | 10 | 2 | 1 | M |
| 88 | 22 | 6 | 2 | M |
| 6 | 1 | 1 | 0 | H |
| 32 | 8 | 0 | 1 | H |

## Risultato

```text
Miss = 9
Hit = 6
```
