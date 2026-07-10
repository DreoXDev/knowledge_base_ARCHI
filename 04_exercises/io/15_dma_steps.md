# Esercizio - Spiegare i passi del DMA

Fonte: `IO_DMA.pdf`.

## Traccia tipo

Spiega come avviene un trasferimento DMA.

## Risposta

Un trasferimento DMA avviene in quattro fasi:

1. predisposizione;
2. attivazione;
3. trasferimenti elementari;
4. interruzione finale.

## Predisposizione

La CPU imposta:

- indirizzo di memoria;
- quantita di dati;
- registri di controllo.

## Attivazione

La CPU avvia il trasferimento ponendo a 1 un bit di attivazione nel registro di controllo/stato della periferica.

Da questo momento la CPU puo' fare altro.

## Trasferimento elementare

La periferica, quando e' pronta:

- accede alla memoria;
- trasferisce un dato;
- aggiorna puntatore;
- aggiorna contatore;
- verifica se il contatore e' arrivato a zero.

## Interruzione finale

Quando il contatore arriva a zero, la periferica genera un interrupt per notificare alla CPU la fine del trasferimento.

