# Esercizio - Selezione della periferica

Fonte: `IOmemContrPr.pdf`.

## Domanda tipo

Come viene selezionata una periferica durante un trasferimento?

## Risposta

La CPU pone sul bus indirizzi l'indirizzo della periferica.

Il circuito di selezione della periferica si attiva solo se la combinazione di bit presente sul bus indirizzi corrisponde al suo indirizzo.

```text
indirizzo bus = indirizzo periferica -> selezione = 1
indirizzo bus != indirizzo periferica -> selezione = 0
```

Solo la periferica selezionata partecipa al trasferimento.

