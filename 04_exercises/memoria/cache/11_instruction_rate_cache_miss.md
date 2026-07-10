# Esercizio - Velocita media istruzioni/sec con cache miss

Fonte: `Esercitazione10-Cache.pdf`.

## Traccia

Macchina con:

```text
frequenza clock = 600 MHz
CPI hit = 2
miss penalty = 22 cicli
hit probability = 0,95
```

Trovare la velocita media in istruzioni/sec.

## Soluzione secondo slide

```text
P(hit) = 0,95
P(miss) = 0,05
```

CPI medio:

```text
0,95 * 2 + 0,05 * 22 = 1,9 + 1,1 = 3
```

Velocita:

```text
600 milioni cicli/sec / 3 cicli/istr = 200 milioni istr/sec
```

## Risultato

```text
200 milioni istr/sec
```
