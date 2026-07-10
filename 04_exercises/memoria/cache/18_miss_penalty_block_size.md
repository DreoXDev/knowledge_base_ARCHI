# Esercizio - Dimensione del blocco e miss penalty

Fonte: `GerarchieDiMemorieCache_1.pdf` e `GerarchieDiMemorieCache_2.pdf`.

## Domanda tipo

Perche' blocchi piu' grandi possono migliorare o peggiorare le prestazioni?

## Risposta

Blocchi piu' grandi sfruttano la localita spaziale:

```text
carico un dato -> carico anche dati vicini
```

Questo puo' ridurre il miss rate.

Pero' blocchi troppo grandi:

- aumentano il tempo di trasferimento in caso di miss;
- riducono il numero di blocchi contenibili in cache;
- possono far crescere di nuovo il miss rate.

## Miss penalty

```text
miss_penalty =
latenza per ottenere la prima parola
+
tempo di trasferimento del resto del blocco
```
