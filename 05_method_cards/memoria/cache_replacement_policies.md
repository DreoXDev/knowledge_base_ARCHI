# Method card - Politiche di sostituzione cache

Fonte: `GerarchieDiMemorieCache_2.pdf`.

## Direct mapped

Nessuna scelta:

```text
stesso index -> rimpiazzo della linea
```

## Fully associative

Ogni linea e' candidata.

## Set associative

Si sceglie solo dentro il set selezionato.

## Politiche

| Politica | Ricorda |
|---|---|
| Random | casuale |
| LRU | meno recentemente usato |
| FIFO | entrato per primo |
| LFU | meno frequentemente usato |
| MRU | piu' recentemente usato |
