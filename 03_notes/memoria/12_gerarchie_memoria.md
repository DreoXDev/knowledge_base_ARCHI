# Gerarchie di memoria

Fonte: `GerarchieDiMemorieCache_1.pdf`, A.A. 2025-2026.

## Problema

Idealmente si vorrebbe una memoria:

- illimitata;
- velocissima;
- economica.

Questo non e' possibile.

A parita di capacita, le memorie piu' veloci hanno costo maggiore per bit rispetto a quelle piu' lente.

## Soluzione

Si usa una gerarchia di memoria.

Una gerarchia di memoria e' un insieme di livelli, ciascuno caratterizzato da:

- velocita diversa;
- dimensione diversa;
- costo diverso.

## Struttura

Avvicinandosi alla CPU:

- aumenta la velocita;
- diminuisce la capacita;
- aumenta il costo per bit.

Allontanandosi dalla CPU:

- diminuisce la velocita;
- aumenta la capacita;
- diminuisce il costo per bit.

## Livelli tipici

- registri interni alla CPU;
- cache;
- memoria centrale;
- memoria secondaria.

## Proprieta importante

La gerarchia puo' avere piu' livelli, ma in ogni istante i dati sono copiati solo tra livelli adiacenti.

Per questo spesso si ragiona su due livelli alla volta:

```text
livello superiore
livello inferiore
```
