# DMA e arbitraggio del bus

Fonte: `IO_DMA.pdf`.

## Problema

Durante un trasferimento DMA, la periferica accede direttamente alla memoria.

Puo' pero' accadere che anche la CPU voglia accedere alla memoria nello stesso momento.

Esempi di accesso CPU alla memoria:

- fetch di una istruzione;
- esecuzione di una `lw`;
- esecuzione di una `sw`.

## Conflitto

CPU e periferica possono contendersi l'accesso al bus e alla memoria.

Serve quindi un meccanismo di arbitraggio.

## Nel corso

Il materiale specifica che nel corso non vengono trattati i dettagli di come sono gestiti questi problemi di arbitraggio nell'accesso al bus.

E' pero' importante sapere che richiedono:

- altri fili di controllo;
- maggiore complessita nell'interfaccia;
- coordinamento tra gli attori sul bus.

## Frase da esame

Il DMA rende la periferica autonoma nell'accesso alla memoria, ma richiede arbitraggio del bus perche' CPU e periferica possono voler accedere alla memoria contemporaneamente.

