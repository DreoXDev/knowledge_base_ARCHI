# Esercizio - Registri necessari per DMA

Fonte: `IO_DMA.pdf`.

## Domanda tipo

Quali registri servono per usare DMA?

## Risposta

Oltre ai registri base della periferica:

- registro controllo/stato;
- registro dati;

servono due registri aggiuntivi:

- registro indirizzo di memoria;
- registro quantita di dati da trasferire.

## Funzione

Il registro indirizzo indica la posizione corrente in memoria.

Il registro quantita indica quanti dati restano da trasferire.

## Nota

Questi registri sono mappati in memoria, come i registri di stato e dati.

