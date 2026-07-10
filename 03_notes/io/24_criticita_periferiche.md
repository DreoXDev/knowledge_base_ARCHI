# Criticita delle periferiche

Fonte: `IOmemContrPr.pdf`.

## Periferiche diverse

Le periferiche possono essere molto diverse.

Esempi:

- stampante;
- hard disk;
- tastiera;
- scanner;
- sensore di temperatura;
- controller luci.

## Problema

I dati di alcune periferiche hanno piu' urgenza di essere trasferiti rispetto ad altri.

## Esempio stampante

Se si sta stampando un carattere con una stampante, normalmente non c'e' fretta di comunicare il carattere successivo.

Se la CPU manda il carattere successivo troppo presto, la stampante potrebbe non essere pronta.

## Esempio hard disk

Se si leggono dati da un disco, il rischio e' che i dati arrivino continuamente e vadano gestiti prima che vengano sovrascritti o persi.

## Perche' serve altro

Il controllo di programma e' semplice ma non sempre adeguato.

Per periferiche critiche o trasferimenti urgenti servono tecniche piu' avanzate, come:

- interrupt;
- DMA.

