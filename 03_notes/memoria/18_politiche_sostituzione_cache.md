# Politiche di sostituzione della cache

Fonte: `GerarchieDiMemorieCache_2.pdf`, A.A. 2025-2026.

## Quando servono

Le politiche di sostituzione servono quando bisogna inserire un nuovo blocco e non e' libera una posizione valida.

## Direct mapped

Nella cache direct mapped non c'e' scelta.

Se il blocco di memoria e' mappato in una linea gia' occupata, si elimina il contenuto precedente della linea.

## Fully associative

Ogni blocco della cache e' potenziale candidato alla sostituzione.

Serve scegliere quale blocco eliminare.

## Set associative

La sostituzione avviene solo all'interno del set in cui il nuovo blocco deve essere inserito.

In una cache `N-way` si sceglie tra gli `N` blocchi del set.

## Politiche principali

| Politica | Cosa sostituisce | Nota |
|---|---|---|
| Random | blocco scelto casualmente | semplice |
| LRU | blocco usato meno recentemente | sfrutta localita temporale |
| FIFO | blocco caricato per primo | approssima LRU, ma non guarda l'uso reale |
| LFU | blocco meno frequentemente usato | richiede contatori |
| MRU | blocco usato piu' recentemente | raro nelle cache CPU tradizionali |
