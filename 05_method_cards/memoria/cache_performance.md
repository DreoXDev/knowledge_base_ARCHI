# Method card - Prestazioni cache

Fonte: `Esercitazione10-Cache.pdf`.

## Probabilita

```text
P(miss) = 1 - P(hit)
```

## Media pesata secondo esercitazione

```text
cicli_medi = P(hit)*costo_hit + P(miss)*costo_miss
```

## Velocita istruzioni/sec

```text
istruzioni/sec = frequenza_clock / CPI_medio
```

## Nota

Controllare la convenzione della traccia:

- se `miss penalty` e' costo totale del miss, usare media pesata come nelle slide;
- se `miss penalty` e' costo aggiuntivo, usare `hit_time + miss_rate * miss_penalty`.
