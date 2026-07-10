# Method card - Passi DMA

Fonte: `IO_DMA.pdf`.

## 1. Predisposizione

La CPU imposta:

- indirizzo di memoria;
- quantita dati;
- registri di controllo.

## 2. Attivazione

La CPU avvia il trasferimento con un bit di attivazione nel registro controllo/stato.

Dopo l'attivazione puo' fare altro.

## 3. Trasferimento elementare

La periferica:

- accede alla memoria;
- trasferisce dato;
- aggiorna puntatore;
- aggiorna contatore;
- controlla se `Cont = 0`.

## 4. Interrupt finale

Quando il trasferimento termina, la periferica genera interrupt.

