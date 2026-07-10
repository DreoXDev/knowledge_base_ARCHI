# Esercizio - Politiche di scrittura cache

Fonte: `GerarchieDiMemorieCache_2.pdf`.

## Domanda tipo

Confronta write-through, write-back, write allocate e no-write allocate.

## Write-through

- scrive in cache e nel livello inferiore;
- semplice;
- mantiene coerenza;
- aumenta traffico e puo' ridurre prestazioni.

## Write-back

- scrive solo in cache;
- aggiorna il livello inferiore quando il blocco dirty viene sostituito;
- richiede dirty bit;
- riduce traffico, ma e' piu' complesso.

## Write allocate

In caso di write miss:

```text
carica blocco in cache -> scrive
```

Tipico con:

```text
write-back + write allocate
```

## No-write allocate

In caso di write miss:

```text
scrive nel livello inferiore senza portare il blocco in cache
```

Tipico con:

```text
write-through + no-write allocate
```
