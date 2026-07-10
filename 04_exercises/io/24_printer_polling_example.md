# Esercizio - Esempio stampante con registro stato/dati

Fonte: `IOmemContrPr.pdf`.

## Domanda tipo

Descrivi come la CPU stampa caratteri usando registro di stato e registro dati.

## Risposta

1. La stampante mette `1` nel registro di stato quando e' pronta.
2. La CPU legge il registro di stato.
3. Se trova `1`, scrive nel registro dati il carattere da stampare.
4. Dopo la scrittura, il registro di stato diventa `0`.
5. La stampante stampa il carattere.
6. Quando ha finito, rimette il registro di stato a `1`.
7. La CPU puo' inviare il prossimo carattere.

## Collegamento

Questo e' un esempio di controllo di programma con polling sul registro di stato.

