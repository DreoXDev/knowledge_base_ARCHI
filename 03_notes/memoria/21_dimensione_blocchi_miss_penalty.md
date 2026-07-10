# Dimensione del blocco e miss penalty

Fonte: `GerarchieDiMemorieCache_1.pdf` e `GerarchieDiMemorieCache_2.pdf`, A.A. 2025-2026.

## Blocco piu' grande

Aumentare la dimensione del blocco puo' sfruttare meglio la localita spaziale.

Infatti, quando si carica un dato, vengono caricati anche dati vicini.

## Limite

Blocchi troppo grandi possono aumentare il costo di una miss.

Inoltre, se la dimensione del blocco e' troppo grande rispetto alla dimensione della cache, il numero di blocchi disponibili diminuisce e il miss rate puo' tornare a crescere.

## Miss penalty

La penalita di una miss e' determinata dal tempo necessario a:

1. prelevare un blocco dal livello sottostante;
2. scriverlo nella cache.

Il tempo per prelevare un blocco e' dato da:

```text
latenza per ottenere la prima parola
+
tempo di trasferimento del resto del blocco
```

## Punto da esame

Blocchi piu' grandi possono ridurre il numero di miss per localita spaziale, ma aumentano il costo di ogni miss.
