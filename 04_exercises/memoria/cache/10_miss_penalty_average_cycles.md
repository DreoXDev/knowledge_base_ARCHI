# Esercizio - Cicli medi con hit probability e miss penalty

Fonte: `Esercitazione10-Cache.pdf`.

## Traccia

Macchina con:

```text
5 cicli per accessi solo in cache
15 cicli di miss penalty
hit probability = 0,75
```

Trovare il numero medio di cicli per accesso alla memoria.

## Soluzione secondo slide

```text
P(hit) = 0,75
P(miss) = 0,25
```

Media pesata:

```text
0,75 * 5 + 0,25 * 15 = 3,75 + 3,75 = 7,5
```

## Risultato

```text
7,5 cicli
```

## Nota

Seguire la convenzione della slide. In altre formulazioni l'AMAT puo' essere scritto come:

```text
hit_time + miss_rate * miss_penalty
```

ma qui la soluzione ufficiale usa la media pesata `hit_prob*costo_hit + miss_prob*costo_miss`.
