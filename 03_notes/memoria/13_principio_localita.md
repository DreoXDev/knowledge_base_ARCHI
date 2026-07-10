# Principio di localita

Fonte: `GerarchieDiMemorieCache_1.pdf`, A.A. 2025-2026.

## Idea

Un programma, in un certo istante di tempo, accede solo a una piccola porzione del suo spazio di indirizzamento.

Il principio di localita e' la base del comportamento dei programmi e rende utile la cache.

## Localita temporale

Quando si fa riferimento a un elemento, c'e' tendenza a fare riferimento allo stesso elemento dopo poco tempo.

Esempio:

```text
uso una variabile ora -> probabilmente la riuso tra poco
```

## Localita spaziale

Quando si fa riferimento a un elemento, c'e' tendenza a fare riferimento poco dopo ad altri elementi con indirizzi vicini.

Esempio:

```text
accedo ad A[i] -> probabilmente accedo ad A[i+1]
```

## Collegamento con cache

La cache sfrutta:

- localita temporale: mantiene vicino alla CPU dati richiesti recentemente;
- localita spaziale: porta in cache blocchi contigui che contengono anche dati vicini.

## Nota da esame

I programmi non vedono la gerarchia di memoria.

Referenziano i dati come se fossero sempre in memoria centrale.
