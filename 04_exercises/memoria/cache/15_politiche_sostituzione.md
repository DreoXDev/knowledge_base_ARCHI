# Esercizio - Politiche di sostituzione

Fonte: `GerarchieDiMemorieCache_2.pdf`.

## Domanda tipo

Confronta Random, LRU, FIFO, LFU e MRU.

## Risposta

| Politica | Sostituisce | Idea |
|---|---|---|
| Random | blocco casuale | semplice, poca logica |
| LRU | meno recentemente usato | sfrutta localita temporale |
| FIFO | caricato per primo | approssima LRU con coda |
| LFU | meno frequentemente usato | richiede contatori |
| MRU | piu' recentemente usato | utile solo in pattern specifici |

## Attenzione

LRU non e' FIFO:

```text
LRU -> meno recentemente usato
FIFO -> caricato per primo
```
