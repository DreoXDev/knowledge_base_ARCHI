# Method card - DMA e arbitraggio bus

Fonte: `IO_DMA.pdf`.

## Problema

CPU e periferica DMA possono voler accedere alla memoria nello stesso momento.

Esempi CPU:

- fetch istruzione;
- `lw`;
- `sw`.

## Soluzione generale

Serve arbitraggio nell'accesso al bus.

## Nel corso

I dettagli non sono trattati.

Da ricordare:

- richiede fili di controllo aggiuntivi;
- aumenta la complessita dell'interfaccia;
- la latenza residua del DMA e' legata all'accesso al bus.

