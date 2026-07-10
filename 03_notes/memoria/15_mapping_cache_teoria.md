# Tecniche di mapping della cache

Fonte: `GerarchieDiMemorieCache_1.pdf`, A.A. 2025-2026.

## Problema

Bisogna decidere dove collocare un blocco di memoria nella cache.

Le principali tecniche sono:

- direct mapped;
- fully associative;
- set associative.

## Direct mapped

A ciascun blocco della memoria corrisponde una specifica locazione nella cache.

Vantaggi:

- semplice;
- veloce;
- richiede un solo comparatore.

Svantaggio:

- piu' conflict miss, perche' piu' blocchi di memoria competono per la stessa linea.

## Fully associative

Ogni blocco puo' essere collocato in qualsiasi locazione della cache.

Per ricercare un blocco bisogna cercarlo in tutte le linee della cache.

La ricerca sequenziale e' troppo lenta, quindi serve ricerca in parallelo, ma questa soluzione e' costosa.

## Set associative

Soluzione intermedia tra direct mapped e fully associative.

Ogni blocco di memoria ha a disposizione un numero fisso di locazioni in cache.

Esempio:

```text
2-way set associative -> ogni blocco puo' stare in una delle 2 linee del suo set
```

## Svantaggi set associative

Rispetto a direct mapped:

- servono `N` comparatori in una cache `N-way`;
- serve un multiplexer;
- il blocco e' disponibile dopo la decisione hit/miss e la selezione del set.

In una cache direct mapped, invece, il blocco e' disponibile prima della decisione hit/miss.
