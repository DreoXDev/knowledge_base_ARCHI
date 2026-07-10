# Esercizio - Sequenza DMA

Fonte: `dispensaIO.pdf`.

## Sequenza

1. La CPU prepara i dati o l'area di memoria.
2. La CPU scrive indirizzo e quantita nei registri DMA.
3. La CPU avvia il trasferimento.
4. Il DMA trasferisce direttamente da o verso memoria.
5. La CPU puo' fare altro.
6. Al termine, la periferica invia interrupt.

## Da ricordare

Il trasferimento effettivo non viene fatto dalla CPU istruzione per istruzione.

Serve hardware dedicato.

QTSPIM non supporta DMA.

