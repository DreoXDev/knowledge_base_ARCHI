# Cache - prestazioni

Fonte: `Esercitazione10-Cache.pdf`.

## Hit probability

Probabilita che un accesso sia hit.

```text
P(hit)
```

## Miss probability

```text
P(miss) = 1 - P(hit)
```

## Miss penalty

Numero di cicli aggiuntivi o costo associato a un miss.

## Numero medio di cicli

Se la traccia fornisce costo hit e costo miss penalty come alternativa diretta, usare:

```text
cicli_medi = P(hit) * cicli_hit + P(miss) * miss_penalty
```

Seguire la convenzione della traccia e dell'esercizio.

## CPI medio

Se la traccia fornisce CPI in caso di hit e miss penalty, il CPI medio puo' essere calcolato come:

```text
CPI_medio = P(hit) * CPI_hit + P(miss) * miss_penalty
```

## Velocita media

```text
istruzioni/sec = frequenza_clock / CPI_medio
```

## Nota sulla convenzione

In altri corsi o formulazioni, il miss penalty puo' essere aggiunto al costo hit:

```text
AMAT = hit_time + miss_rate * miss_penalty
```

In questa esercitazione il docente usa una media pesata esplicita, per esempio:

```text
0,75 * 5 + 0,25 * 15 = 7,5
```

Seguire lo stile del materiale ufficiale quando si risolvono questi esercizi.
