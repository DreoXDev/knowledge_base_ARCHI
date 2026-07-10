# Esercizio - Confronto tecniche I/O

Fonte: `dispensaIO.pdf`.

## Programmed I/O

- CPU controlla stato e trasferisce dati;
- periferica passiva;
- polling / busy waiting;
- latenza minima;
- CPU sprecata.

## Interrupt I/O

- periferica invia interrupt;
- CPU non fa polling continuo;
- serve salvataggio contesto e handler;
- latenza maggiore rispetto al polling;
- uso CPU piu' efficiente.

## DMA

- CPU configura il trasferimento;
- hardware DMA o periferica trasferisce direttamente;
- CPU libera durante il trasferimento;
- al termine viene inviato un interrupt;
- richiede hardware dedicato;
- banda massima.

## Tabella

| Tecnica | Chi controlla | Pro | Contro |
|---|---|---|---|
| Programmed I/O | CPU | latenza minima | busy waiting |
| Interrupt I/O | periferica segnala, CPU gestisce | CPU non resta in attesa | overhead interrupt |
| DMA | controller/periferica | banda massima | hardware dedicato |

