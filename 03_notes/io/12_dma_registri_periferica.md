# DMA: registri della periferica

Fonte: `IO_DMA.pdf`.

## Registri base

Prima del DMA, una periferica dispone gia' di registri come:

- registro controllo / stato;
- registro dati.

## Registri aggiuntivi per DMA

Per usare DMA e' necessario aggiungere due registri mappati in memoria:

1. registro indirizzo di memoria;
2. registro quantita di dati da trasferire.

## Registro indirizzo di memoria

Contiene la locazione corrente in memoria dalla quale o verso la quale trasferire i dati.

A seconda del tipo di periferica:

- periferica di output: la memoria e' il punto da cui leggere;
- periferica di input: la memoria e' il punto in cui scrivere.

## Registro quantita dati

Contiene il numero di dati ancora da trasferire.

La periferica aggiorna questo contatore durante il trasferimento.

## Registri complessivi

Una periferica con DMA puo' essere descritta con:

| Registro | Funzione |
|---|---|
| Registro controllo/stato | stato, ready, interrupt enable, avvio DMA |
| Registro dati | dato elementare trasferito |
| Registro indirizzo memoria | posizione corrente nel buffer |
| Registro quantita dati | numero di dati da trasferire / contatore |

## Memory-mapped

Tutti questi registri sono mappati in memoria.

